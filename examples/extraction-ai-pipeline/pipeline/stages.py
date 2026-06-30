from bs4 import BeautifulSoup

from pipeline.schemas import AnalysisResult, ExtractedDocument, PipelineResult, RawDocument


def fetch_from_file(path: str) -> RawDocument:
    with open(path, "r", encoding="utf-8") as handle:
        body = handle.read()
    content_type = "html" if "<html" in body.lower() else "text"
    return RawDocument(source_id=path, content_type=content_type, body=body)


def parse_document(raw: RawDocument) -> ExtractedDocument:
    if raw.content_type == "text":
        return ExtractedDocument(source_id=raw.source_id, title="", text=normalize_text(raw.body))

    soup = BeautifulSoup(raw.body, "html.parser")
    title = normalize_text(soup.title.get_text(" ")) if soup.title else ""
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    text = normalize_text(soup.get_text(" "))
    links = [
        href.strip()
        for href in (anchor.get("href") for anchor in soup.find_all("a"))
        if href and not href.startswith("#")
    ]
    return ExtractedDocument(source_id=raw.source_id, title=title, text=text, links=links)


def normalize_text(text: str) -> str:
    return " ".join(text.split())


def add_quality_flags(document: ExtractedDocument) -> ExtractedDocument:
    flags = list(document.quality_flags)
    if not document.title:
        flags.append("missing_title")
    if len(document.text) < 120:
        flags.append("short_text")
    if len(document.links) > 50:
        flags.append("link_heavy_page")
    return document.model_copy(update={"quality_flags": sorted(set(flags))})


def analyze_document(document: ExtractedDocument) -> AnalysisResult:
    text = f"{document.title} {document.text}".lower()
    themes: list[str] = []
    evidence: list[str] = []

    signals = {
        "pricing": ["price", "cost", "discount"],
        "availability": ["stock", "available", "inventory"],
        "fulfillment": ["delivery", "warehouse", "shipping"],
        "support": ["error", "failed", "contact support"],
    }
    for theme, terms in signals.items():
        matched = [term for term in terms if term in text]
        if matched:
            themes.append(theme)
            evidence.append(f"{theme}:{','.join(matched)}")

    document_type = "product_page" if {"pricing", "availability"} & set(themes) else "unknown"
    confidence = min(0.95, 0.45 + (0.12 * len(themes)))

    return AnalysisResult(
        source_id=document.source_id,
        document_type=document_type,
        themes=themes or ["general"],
        confidence=round(confidence, 2),
        evidence=evidence,
        quality_flags=document.quality_flags,
    )


def run_pipeline(path: str) -> PipelineResult:
    raw = fetch_from_file(path)
    extracted = add_quality_flags(parse_document(raw))
    analysis = analyze_document(extracted)
    return PipelineResult(extracted=extracted, analysis=analysis)

