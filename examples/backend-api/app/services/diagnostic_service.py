from app.clients.operational_client import OperationalClient
from app.models import DiagnosticResponse


class DiagnosticService:
    def __init__(self, client: OperationalClient):
        self.client = client

    async def inspect_record(self, record_id: str) -> DiagnosticResponse:
        data = await self.client.get_record_status(record_id)
        return DiagnosticResponse.model_validate(data)

