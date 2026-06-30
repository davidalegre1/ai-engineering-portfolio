from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_returns_service_status() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_record_diagnostic_returns_structured_evidence() -> None:
    response = client.get("/diagnostics/records/DEMO-001")
    assert response.status_code == 200
    payload = response.json()
    assert payload["record_id"] == "DEMO-001"
    assert "record_found" in payload["checks"]


def test_analysis_brief_flags_integration_risk() -> None:
    response = client.post(
        "/analysis/brief",
        json={"text": "API export failed for demo record", "source": "support_note"},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["risk_level"] == "medium"
    assert "integration_risk" in payload["signals"]

