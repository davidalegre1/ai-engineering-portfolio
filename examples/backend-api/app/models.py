from typing import Literal

from pydantic import BaseModel, Field


RiskLevel = Literal["low", "medium", "high"]


class DiagnosticResponse(BaseModel):
    record_id: str
    export_status: Literal["pending", "exported", "failed", "unknown"]
    checks: list[str]
    next_action: str


class AnalysisBriefRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4000)
    source: Literal["support_note", "web_extract", "api_payload", "manual"] = "manual"


class AnalysisBriefResponse(BaseModel):
    summary: str
    risk_level: RiskLevel
    signals: list[str]
    recommended_action: str


class HealthResponse(BaseModel):
    status: Literal["ok"]
    service: str

