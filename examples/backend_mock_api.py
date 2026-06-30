#!/usr/bin/env python3
"""Tiny mock backend API for an anonymized AI workflow.

No external dependencies. Run with:
    python3 examples/backend_mock_api.py
"""

from __future__ import annotations

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import parse_qs, urlparse


def json_response(handler: BaseHTTPRequestHandler, status: int, payload: dict) -> None:
    body = json.dumps(payload, indent=2).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)


def build_brief(text: str) -> dict:
    lowered = text.lower()
    signals = []
    if any(term in lowered for term in ["error", "failed", "blocked"]):
        signals.append("contains_support_terms")
    if any(term in lowered for term in ["api", "integration", "endpoint"]):
        signals.append("contains_integration_terms")

    risk_level = "medium" if signals else "low"
    return {
        "summary": text[:140].strip() or "No content provided.",
        "risk_level": risk_level,
        "signals": signals,
    }


class MockAIBackend(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)

        if parsed.path == "/health":
            json_response(self, 200, {"status": "ok", "service": "mock-ai-backend"})
            return

        if parsed.path == "/diagnostics/order":
            order_id = query.get("order_id", ["DEMO-ORDER"])[0]
            json_response(
                self,
                200,
                {
                    "order_id": order_id,
                    "export_status": "pending",
                    "checks": ["order_found", "customer_visible", "export_flag_pending"],
                    "next_action": "inspect_export_worker_logs",
                },
            )
            return

        json_response(self, 404, {"error": "not_found"})

    def do_POST(self) -> None:
        if self.path != "/analysis/brief":
            json_response(self, 404, {"error": "not_found"})
            return

        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length).decode("utf-8")
        try:
            payload = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            json_response(self, 400, {"error": "invalid_json"})
            return

        text = str(payload.get("text", ""))
        json_response(self, 200, build_brief(text))


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8088), MockAIBackend)
    print("Mock API running on http://127.0.0.1:8088")
    print("Try: curl http://127.0.0.1:8088/health")
    server.serve_forever()
