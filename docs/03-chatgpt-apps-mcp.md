# Case Study: ChatGPT Apps and MCP Development

## Problem

Traditional chatbots are often too unstructured for operational workflows. The challenge was to create ChatGPT Apps where the assistant can call well-defined tools, return structured data, and display interactive UI for inspection and action.

## Constraints

- Tool calls must be explicit, bounded, and easy for the model to choose.
- Widget data should not overload the model context.
- App metadata, CSP, and resource URIs need to be deliberate.
- Local prototypes must be adaptable to enterprise connector deployment.
- No private tool names, endpoints, or business data can be shown publicly.

## ChatGPT App Architecture

```mermaid
flowchart TD
    User["User"] --> ChatGPT["ChatGPT Conversation"]
    ChatGPT --> Tool["MCP Tool Call"]
    Tool --> Server["MCP Server / Backend"]
    Server --> Structured["Structured Content"]
    Server --> Metadata["Widget Metadata"]
    Structured --> ChatGPT
    Metadata --> Widget["Interactive Widget"]
    Widget --> User
```

## Technical Decisions

| Product Question | Technical Decision |
|---|---|
| What should the assistant do? | Define one job per tool |
| What should the user see? | Use widgets for inspection and interaction |
| What should the model know? | Keep `structuredContent` concise and relevant |
| What should remain private to the UI? | Put large or sensitive UI-only payloads in metadata |
| How do we ship safely? | Validate local loop, metadata, config, and deployment path |

## Minimal Evidence

- [ChatGPT MCP app mini-project](../examples/chatgpt-mcp-app/)
- [MCP server and handlers](../examples/chatgpt-mcp-app/src/server.ts)
- [Tool schemas and logic](../examples/chatgpt-mcp-app/src/tools.ts)
- [Widget resource](../examples/chatgpt-mcp-app/widget/analysis-summary.html)

Example tool input schema:

```json
{
  "type": "object",
  "required": ["query", "time_window"],
  "properties": {
    "query": { "type": "string" },
    "time_window": { "type": "string", "enum": ["today", "7d", "30d"] }
  }
}
```

Example response split:

| Response Part | Purpose |
|---|---|
| `structuredContent` | Concise facts the model can reason over |
| `content` | Human-readable assistant narration |
| `_meta` | Widget-only detail, larger payloads, UI state |

## Trade-Offs

| Trade-Off | Choice |
|---|---|
| One powerful tool vs multiple focused tools | Prefer focused tools so the model selects accurately |
| Rich UI payloads vs model context size | Keep heavy UI state in metadata |
| Fast prototype vs deployable app | Validate schemas, metadata, and endpoint behavior early |

## Result

- Helped turn backend and data workflows into user-facing AI experiences.
- Improved usability by combining conversation with structured UI.
- Reduced ambiguity through explicit tool schemas and controlled outputs.
- Supported the move from local prototypes to deployable AI apps.

## Why This Matters

ChatGPT Apps sit at the intersection of backend engineering, AI orchestration, and product design. They require more than prompting: they require APIs, tools, state, UI, security, metadata, and deployment discipline.
