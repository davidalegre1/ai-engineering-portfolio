import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";

import { RenderSummaryInput, SearchRecordsInput, searchRecords, summarizeRecords } from "./tools.js";

const __dirname = dirname(fileURLToPath(import.meta.url));

const server = new McpServer({
  name: "portfolio-chatgpt-mcp-app",
  version: "0.1.0"
});

server.resource(
  "analysis-summary-widget",
  "ui://widget/analysis-summary.html",
  {
    mimeType: "text/html;profile=mcp-app",
    description: "Interactive summary widget for anonymized operational records",
    _meta: {
      "openai/widgetDescription": "Displays a compact operational analysis summary.",
      "openai/widgetPrefersBorder": true
    }
  },
  async () => ({
    contents: [
      {
        uri: "ui://widget/analysis-summary.html",
        mimeType: "text/html;profile=mcp-app",
        text: readFileSync(join(__dirname, "../widget/analysis-summary.html"), "utf8")
      }
    ]
  })
);

server.tool(
  "search_operational_records",
  "Use this when the user needs read-only evidence from operational records.",
  SearchRecordsInput.shape,
  async (input) => {
    const records = searchRecords(SearchRecordsInput.parse(input));
    return {
      structuredContent: {
        count: records.length,
        records: records.map(({ id, status, risk, summary }) => ({ id, status, risk, summary }))
      },
      content: [
        {
          type: "text",
          text: `Found ${records.length} matching anonymized records.`
        }
      ],
      _meta: {
        rawRows: records
      }
    };
  }
);

server.tool(
  "render_analysis_summary",
  "Use this after records have been searched to render a visual summary.",
  RenderSummaryInput.shape,
  async (input) => {
    const { selected, riskCounts } = summarizeRecords(RenderSummaryInput.parse(input).recordIds);
    return {
      structuredContent: {
        selectedCount: selected.length,
        riskCounts
      },
      content: [
        {
          type: "text",
          text: `Prepared a visual summary for ${selected.length} records.`
        }
      ],
      _meta: {
        "openai/outputTemplate": "ui://widget/analysis-summary.html",
        widgetState: {
          rows: selected,
          riskCounts
        }
      }
    };
  }
);

const transport = new StdioServerTransport();
await server.connect(transport);

