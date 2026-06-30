type SearchInput = {
  query: string;
  time_window: "today" | "7d" | "30d";
};

type ToolResult = {
  structuredContent: Record<string, unknown>;
  content: Array<{ type: "text"; text: string }>;
  _meta?: Record<string, unknown>;
};

const demoRecords = [
  { id: "REC-001", status: "pending", risk: "medium" },
  { id: "REC-002", status: "resolved", risk: "low" },
];

export async function searchOperationalRecords(input: SearchInput): Promise<ToolResult> {
  const records = demoRecords.filter((record) => {
    return input.query.trim() ? true : record.status === "pending";
  });

  return {
    structuredContent: {
      query: input.query,
      timeWindow: input.time_window,
      count: records.length,
      records: records.map(({ id, status, risk }) => ({ id, status, risk })),
    },
    content: [
      {
        type: "text",
        text: `Found ${records.length} matching records for the selected time window.`,
      },
    ],
    _meta: {
      widgetState: {
        selectedRecordId: records[0]?.id ?? null,
        tableRows: records,
      },
    },
  };
}

