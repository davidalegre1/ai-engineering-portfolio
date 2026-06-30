# Data Guardrails Example

An anonymized Python example for AI-assisted analytics guardrails.

## What It Shows

- SQL classification before execution.
- Read-only vs mutation detection.
- Partition-filter checks.
- Mock dry-run cost estimation.
- Tests with Python stdlib `unittest`.

## Run

```bash
python3 -m guardrails.sql_guardrails "SELECT * FROM demo.table WHERE event_date >= '2026-01-01'"
```

## Test

```bash
python3 -m unittest discover -s tests
```

