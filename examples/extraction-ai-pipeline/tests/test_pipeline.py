from pathlib import Path

from pipeline.stages import run_pipeline


FIXTURE = Path(__file__).parents[1] / "fixtures" / "product_page.html"


def test_pipeline_extracts_title_and_links() -> None:
    result = run_pipeline(str(FIXTURE))
    assert result.extracted.title == "Demo Product Availability"
    assert result.extracted.links == ["/demo/details"]


def test_pipeline_classifies_themes() -> None:
    result = run_pipeline(str(FIXTURE))
    assert result.analysis.document_type == "product_page"
    assert {"pricing", "availability", "fulfillment"}.issubset(set(result.analysis.themes))
    assert result.analysis.confidence > 0.7


def test_pipeline_result_is_schema_serializable() -> None:
    result = run_pipeline(str(FIXTURE))
    payload = result.model_dump()
    assert payload["analysis"]["quality_flags"] == []

