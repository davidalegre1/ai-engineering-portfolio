import asyncio
from dataclasses import dataclass
from typing import Protocol


class OperationalClient(Protocol):
    async def get_record_status(self, record_id: str) -> dict:
        """Return read-only diagnostic evidence for a record."""


@dataclass
class MockOperationalClient:
    max_retries: int = 2

    async def get_record_status(self, record_id: str) -> dict:
        for attempt in range(self.max_retries + 1):
            try:
                return await self._fetch(record_id)
            except TimeoutError:
                if attempt >= self.max_retries:
                    raise
                await asyncio.sleep(0.05 * (attempt + 1))
        raise RuntimeError("unreachable")

    async def _fetch(self, record_id: str) -> dict:
        await asyncio.sleep(0)
        if record_id.startswith("TIMEOUT"):
            raise TimeoutError("mock timeout")
        if record_id.startswith("FAIL"):
            return {
                "record_id": record_id,
                "export_status": "failed",
                "checks": ["record_found", "export_worker_error"],
                "next_action": "inspect_worker_trace",
            }
        return {
            "record_id": record_id,
            "export_status": "pending",
            "checks": ["record_found", "customer_visible", "export_flag_pending"],
            "next_action": "retry_or_monitor_export_worker",
        }

