#!/usr/bin/env python3
"""Minimal extraction + AI-style analysis pipeline.

This uses mock HTML and deterministic rules so the example is safe to publish.
"""

from __future__ import annotations

from html.parser import HTMLParser
import json
from typing import Any


ANALYSIS_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": ["document_type", "themes", "confidence", "quality_flags"],
    "properties": {
        "document_type": {"type": "string"},
        "themes": {"type": "array", "items": {"type": "string"}},
        "confidence": {"type": "number", "minimum": 0, "maximum": 1},
        "quality_flags": {"type": "array", "items": {"type": "string"}},
    },
}


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.in_title = False
        self.title_parts: list[str] = []
        self.body_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "title":
            self.in_title = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        clean = " ".join(data.split())
        if not clean:
            return
        if self.in_title:
            self.title_parts.append(clean)
        else:
            self.body_parts.append(clean)


def extract_html(html: str) -> dict[str, str]:
    parser = TextExtractor()
    parser.feed(html)
    return {
        "title": " ".join(parser.title_parts),
        "text": " ".join(parser.body_parts),
    }


def analyze_content(document: dict[str, str]) -> dict[str, Any]:
    text = f"{document['title']} {document['text']}".lower()
    themes = []
    if "price" in text or "cost" in text:
        themes.append("pricing")
    if "stock" in text or "available" in text:
        themes.append("availability")
    if "delivery" in text or "warehouse" in text:
        themes.append("fulfillment")

    quality_flags = []
    if len(document["text"]) < 120:
        quality_flags.append("short_text")
    if not document["title"]:
        quality_flags.append("missing_title")

    return {
        "document_type": "product_or_operational_page",
        "themes": themes or ["general"],
        "confidence": 0.74 if themes else 0.52,
        "quality_flags": quality_flags,
    }


if __name__ == "__main__":
    sample_html = """
    <html>
      <head><title>Demo Product Availability</title></head>
      <body>
        <h1>Demo Product</h1>
        <p>Current stock is limited. Delivery may depend on warehouse status.</p>
        <p>Price changes should be reviewed before publishing.</p>
      </body>
    </html>
    """
    extracted = extract_html(sample_html)
    analysis = analyze_content(extracted)
    print(json.dumps({"extracted": extracted, "analysis": analysis}, indent=2))
