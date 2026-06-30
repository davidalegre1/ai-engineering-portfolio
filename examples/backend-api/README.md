# Backend API Example

An anonymized FastAPI mini-service that demonstrates how I structure backend code for AI-adjacent workflows.

## What It Shows

- FastAPI route layer.
- Pydantic request/response models.
- Service layer separated from HTTP.
- Async operational client with retry behavior.
- Environment-driven settings.
- Tests with dependency overrides.

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8088
```

## Test

```bash
pytest
```

## Example Request

```bash
curl -X POST http://127.0.0.1:8088/analysis/brief \
  -H 'Content-Type: application/json' \
  -d '{"text":"API export failed for a demo record", "source":"support_note"}'
```

