export type OperationalRecord = {
  id: string;
  status: "pending" | "resolved" | "failed";
  risk: "low" | "medium" | "high";
  summary: string;
  updatedAt: string;
};

export const records: OperationalRecord[] = [
  {
    id: "REC-001",
    status: "pending",
    risk: "medium",
    summary: "Demo export still waiting for downstream processing.",
    updatedAt: "2026-01-10T09:30:00Z"
  },
  {
    id: "REC-002",
    status: "failed",
    risk: "high",
    summary: "Demo integration failed and requires operational review.",
    updatedAt: "2026-01-10T10:15:00Z"
  },
  {
    id: "REC-003",
    status: "resolved",
    risk: "low",
    summary: "Demo record was processed successfully.",
    updatedAt: "2026-01-09T16:45:00Z"
  }
];

