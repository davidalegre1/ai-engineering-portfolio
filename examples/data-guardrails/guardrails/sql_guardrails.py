from __future__ import annotations

from dataclasses import dataclass
import re
import sys


MUTATION_KEYWORDS = {
    "alter",
    "create",
    "delete",
    "drop",
    "export",
    "insert",
    "load",
    "merge",
    "replace",
    "truncate",
    "update",
}


@dataclass(frozen=True)
class QueryAssessment:
    classification: str
    allowed: bool
    reasons: list[str]
    estimated_bytes: int | None = None


def normalize_sql(sql: str) -> str:
    sql = re.sub(r"--.*?$", "", sql, flags=re.MULTILINE)
    sql = re.sub(r"/\*.*?\*/", "", sql, flags=re.DOTALL)
    return " ".join(sql.strip().split())


def first_keyword(sql: str) -> str:
    normalized = normalize_sql(sql).lower()
    match = re.match(r"^([a-z]+)", normalized)
    return match.group(1) if match else ""


def classify_sql(sql: str) -> str:
    keyword = first_keyword(sql)
    if keyword in {"select", "with", "explain"}:
        return "SAFE_READ"
    if keyword in MUTATION_KEYWORDS:
        return "WRITE_OR_MUTATION"
    if re.search(r"\b(" + "|".join(sorted(MUTATION_KEYWORDS)) + r")\b", normalize_sql(sql).lower()):
        return "WRITE_OR_MUTATION"
    return "UNKNOWN"


def has_partition_filter(sql: str, partition_columns: set[str] | None = None) -> bool:
    columns = partition_columns or {"event_date", "_partitiondate", "_partitiontime", "created_date"}
    lowered = normalize_sql(sql).lower()
    operator = r"(?:=|>=|>|between\b|in\b)"
    return any(re.search(rf"\b{re.escape(column.lower())}\b\s*{operator}", lowered) for column in columns)


def estimate_bytes(sql: str) -> int:
    normalized = normalize_sql(sql).lower()
    base = 25_000_000
    if "select *" in normalized:
        base *= 8
    if " join " in normalized:
        base *= 3
    if has_partition_filter(sql):
        base //= 5
    return base


def assess_query(sql: str, require_partition_filter: bool = True) -> QueryAssessment:
    classification = classify_sql(sql)
    reasons: list[str] = []

    if classification != "SAFE_READ":
        reasons.append(f"classification:{classification}")
        return QueryAssessment(classification=classification, allowed=False, reasons=reasons)

    if require_partition_filter and not has_partition_filter(sql):
        reasons.append("missing_partition_filter")

    if "select *" in normalize_sql(sql).lower():
        reasons.append("select_star")

    estimated = estimate_bytes(sql)
    if estimated > 100_000_000:
        reasons.append("high_estimated_scan")

    allowed = not any(reason in reasons for reason in ["missing_partition_filter", "high_estimated_scan"])
    return QueryAssessment(
        classification=classification,
        allowed=allowed,
        reasons=reasons or ["safe_read_with_bounds"],
        estimated_bytes=estimated,
    )


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python -m guardrails.sql_guardrails '<SQL>'")
        return 2
    assessment = assess_query(argv[1])
    print(assessment)
    return 0 if assessment.allowed else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
