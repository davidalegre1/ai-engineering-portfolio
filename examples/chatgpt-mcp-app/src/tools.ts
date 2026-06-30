import { z } from "zod";
import { records } from "./data.js";

export const SearchRecordsInput = z.object({
  query: z.string().min(1).max(120),
  status: z.enum(["any", "pending", "resolved", "failed"]).default("any"),
  maxResults: z.number().int().min(1).max(20).default(10)
});

export const RenderSummaryInput = z.object({
  recordIds: z.array(z.string().min(1)).min(1).max(20)
});

export type SearchRecordsInput = z.infer<typeof SearchRecordsInput>;
export type RenderSummaryInput = z.infer<typeof RenderSummaryInput>;

export function searchRecords(input: SearchRecordsInput) {
  const query = input.query.toLowerCase();
  return records
    .filter((record) => input.status === "any" || record.status === input.status)
    .filter((record) => {
      return `${record.id} ${record.status} ${record.risk} ${record.summary}`
        .toLowerCase()
        .includes(query);
    })
    .slice(0, input.maxResults);
}

export function summarizeRecords(recordIds: string[]) {
  const selected = records.filter((record) => recordIds.includes(record.id));
  const riskCounts = selected.reduce<Record<string, number>>((acc, record) => {
    acc[record.risk] = (acc[record.risk] ?? 0) + 1;
    return acc;
  }, {});
  return { selected, riskCounts };
}

