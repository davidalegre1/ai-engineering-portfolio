from fastapi import Depends, FastAPI, HTTPException

from app.clients.operational_client import MockOperationalClient, OperationalClient
from app.config import Settings, get_settings
from app.models import AnalysisBriefRequest, AnalysisBriefResponse, DiagnosticResponse, HealthResponse
from app.services.analysis_service import AnalysisService
from app.services.diagnostic_service import DiagnosticService


app = FastAPI(
    title="AI Portfolio Backend API",
    version="0.1.0",
    description="Anonymized backend API example for AI workflow support.",
)


def get_operational_client(settings: Settings = Depends(get_settings)) -> OperationalClient:
    return MockOperationalClient(max_retries=settings.max_retries)


def get_diagnostic_service(
    client: OperationalClient = Depends(get_operational_client),
) -> DiagnosticService:
    return DiagnosticService(client)


def get_analysis_service() -> AnalysisService:
    return AnalysisService()


@app.get("/health", response_model=HealthResponse)
async def health(settings: Settings = Depends(get_settings)) -> HealthResponse:
    return HealthResponse(status="ok", service=settings.service_name)


@app.get("/diagnostics/records/{record_id}", response_model=DiagnosticResponse)
async def inspect_record(
    record_id: str,
    service: DiagnosticService = Depends(get_diagnostic_service),
) -> DiagnosticResponse:
    try:
        return await service.inspect_record(record_id)
    except TimeoutError as exc:
        raise HTTPException(status_code=504, detail="upstream_timeout") from exc


@app.post("/analysis/brief", response_model=AnalysisBriefResponse)
async def build_analysis_brief(
    request: AnalysisBriefRequest,
    service: AnalysisService = Depends(get_analysis_service),
) -> AnalysisBriefResponse:
    return service.build_brief(request.text)

