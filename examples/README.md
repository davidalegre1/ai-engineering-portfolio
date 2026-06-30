# Minimal Technical Examples

These examples are intentionally small and anonymized. They are not production code, but they show implementation style: typed contracts, explicit JSON responses, read-only defaults, and separation between model-facing data and UI-only metadata.

## Examples

| File | Purpose |
|---|---|
| `backend_mock_api.py` | Mock backend API with health, diagnostics, and AI brief endpoints |
| `extraction_ai_pipeline.py` | Minimal HTML extraction and deterministic AI-style analysis |
| `mock-openapi.yaml` | Mock endpoint contract for backend examples |
| `mcp_tool_schema.json` | Example MCP-style tool descriptors |
| `tool_handler_example.ts` | Example handler response split for ChatGPT Apps |

Run:

```bash
python3 examples/backend_mock_api.py
python3 examples/extraction_ai_pipeline.py
```

