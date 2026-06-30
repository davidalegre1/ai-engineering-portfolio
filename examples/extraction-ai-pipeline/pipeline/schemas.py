from typing import Literal

from pydantic import BaseModel, Field


class RawDocument(BaseModel):
    source_id: str
    content_type: Literal["html", "text"]
    body: str = Field(min_length=1)


class ExtractedDocument(BaseModel):
    source_id: str
    title: str
    text: str
    links: list[str] = Field(default_factory=list)
    quality_flags: list[str] = Field(default_factory=list)


class AnalysisResult(BaseModel):
    source_id: str
    document_type: Literal["product_page", "support_article", "unknown"]
    themes: list[str]
    confidence: float = Field(ge=0, le=1)
    evidence: list[str]
    quality_flags: list[str]


class PipelineResult(BaseModel):
    extracted: ExtractedDocument
    analysis: AnalysisResult

