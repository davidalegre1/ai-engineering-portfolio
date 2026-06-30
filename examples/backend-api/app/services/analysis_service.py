from app.models import AnalysisBriefResponse


class AnalysisService:
    def build_brief(self, text: str) -> AnalysisBriefResponse:
        lowered = text.lower()
        signals: list[str] = []

        if any(term in lowered for term in ["failed", "error", "blocked", "timeout"]):
            signals.append("support_risk")
        if any(term in lowered for term in ["api", "endpoint", "integration", "export"]):
            signals.append("integration_risk")
        if any(term in lowered for term in ["customer", "personal", "email"]):
            signals.append("privacy_review")

        if "privacy_review" in signals:
            risk_level = "high"
        elif signals:
            risk_level = "medium"
        else:
            risk_level = "low"

        recommended_action = {
            "high": "review_sensitive_fields_before_sharing",
            "medium": "collect_diagnostic_evidence",
            "low": "continue_standard_monitoring",
        }[risk_level]

        return AnalysisBriefResponse(
            summary=text[:180].strip(),
            risk_level=risk_level,
            signals=signals,
            recommended_action=recommended_action,
        )

