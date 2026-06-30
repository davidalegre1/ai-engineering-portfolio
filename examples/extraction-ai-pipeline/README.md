# Extraction + AI Analysis Pipeline

An anonymized pipeline that demonstrates the structure I use for extracting messy content and turning it into validated AI-ready records.

## What It Shows

- Stage-based pipeline: fetch, parse, normalize, analyze, validate.
- Pydantic schemas for extracted documents and analysis results.
- Quality flags for incomplete or suspicious extraction.
- Deterministic analyzer standing in for an LLM call.
- Tests around parsing, quality gates, and schema-compatible output.

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pipeline.run fixtures/product_page.html
```

## Test

```bash
pytest
```

