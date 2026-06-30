# ChatGPT MCP App Example

An anonymized TypeScript MCP server and widget example for a ChatGPT App-style workflow.

## What It Shows

- Tool-first design with Zod input schemas.
- Separate tools for search and render.
- `structuredContent` for model-visible facts.
- `_meta` for widget-only state.
- HTML widget resource served through MCP.

## Run

```bash
npm install
npm run typecheck
npm run start
```

This example is intentionally generic. It does not call private APIs or include real business data.

