"""Lead-associate forensic extraction from SEC + earnings transcripts."""

from __future__ import annotations

import logging
import re
from typing import Any

from src.llm_providers import current_llm_provider, provider_available
from src.nlp_engine import sanitize_public_markdown, summarize_text
from src.sec_clean import clean_sec_text

logger = logging.getLogger(__name__)

ASSOCIATE_PROMPT = """You are a Senior Equity Research Associate.
Using ONLY the payload below, extract actionable, company-specific, quantified facts.
STRIP all Safe Harbor / legal boilerplate / generic macro warnings.

Write markdown with these EXACT headings:

## Segment breakdown & revenue mix
- Reporting segments, brands/products, and revenue mix if stated.
- Segment operating income / EBITDA margins over the last 2 years if stated (table if possible).
- End-market mix (B2B vs B2C, recurring vs project, domestic vs international) only if quantified.

## Recent operational dynamics
- Quantified raw-material, freight, labor, or FX headwinds/tailwinds.
- Price vs volume vs mix contribution to YoY growth if stated.
- Cost-reduction / restructuring / synergy targets with $ or % figures.

## Balance sheet forensics & refinancing
- Senior notes, term loans, revolver drawn, ASC 842 leases if stated.
- Maturity profile (1–5 years) and fixed vs floating if stated.
- Leverage covenants and current headroom if stated. Do not invent covenants.

## Guidance evolution & sentiment
- Guidance across the last 1–3 periods (revenue, adj. EBITDA, EPS, capex, FCF) if present.
- Divergence between management tone and reported metrics.

If a fact is not in the payload, write "Not disclosed in extracts" — never invent.

Payload:
{chunk}
"""


def strip_boilerplate(text: str) -> str:
    return clean_sec_text(text or "")


def _windows(text: str, needles: tuple[str, ...], *, window: int = 700, limit: int = 12) -> str:
    if not text:
        return ""
    low = text.lower()
    hits: list[str] = []
    seen: set[int] = set()
    for n in needles:
        start = 0
        while len(hits) < limit:
            i = low.find(n, start)
            if i < 0:
                break
            bucket = i // 400
            if bucket not in seen:
                seen.add(bucket)
                chunk = text[max(0, i - window // 4) : i + window]
                hits.append(strip_boilerplate(chunk))
            start = i + len(n)
    return "\n---\n".join(hits)


def forensic_snippets(sections: dict[str, Any] | None) -> str:
    sec = sections or {}
    parts: list[str] = []
    item1 = strip_boilerplate(sec.get("item_1") or "")
    item7 = strip_boilerplate(sec.get("item_7") or "")
    item1a = strip_boilerplate(sec.get("item_1a") or "")
    if item1:
        parts.append(
            "ITEM 1 WINDOWS:\n"
            + _windows(
                item1,
                ("segment", "brand", "store", "revenue", "omnichannel", "private label", "own brand"),
            )
        )
    if item7:
        parts.append(
            "ITEM 7 WINDOWS:\n"
            + _windows(
                item7,
                (
                    "guidance",
                    "outlook",
                    "comparable",
                    "identical",
                    "price",
                    "volume",
                    "mix",
                    "gross margin",
                    "operating income",
                    "segment",
                    "synerg",
                    "restructur",
                    "freight",
                    "labor",
                    "inflation",
                ),
            )
        )
    if item1a:
        parts.append(
            "ITEM 1A WINDOWS:\n"
            + _windows(item1a, ("covenant", "union", "wage", "regulation", "leverage", "refinanc"))
        )
    notes = sec.get("debt_notes") or ""
    if notes:
        parts.append("DEBT / NOTES WINDOWS:\n" + strip_boilerplate(notes)[:8000])
    return "\n\n".join(p for p in parts if p.strip())


def transcripts_corpus(web: dict[str, Any] | None, max_chars: int = 12000) -> str:
    parts: list[str] = []
    for h in (web or {}).get("hits") or []:
        title = (h.get("title") or "").lower()
        blob = f"{h.get('title') or ''} {h.get('snippet') or ''}"
        if any(k in title or k in blob.lower() for k in ("transcript", "earnings call", "guidance", "outlook")):
            parts.append(strip_boilerplate(blob)[:600])
    for p in (web or {}).get("pages") or []:
        if not p.get("ok"):
            continue
        txt = strip_boilerplate(p.get("text") or "")
        if any(k in txt.lower() for k in ("operator", "earnings call", "question-and-answer", "guidance")):
            parts.append(f"{p.get('title')}: {txt[:3500]}")
    return "\n\n".join(parts)[:max_chars]


def analyze_associate(
    ticker: str,
    *,
    fund: dict[str, Any] | None = None,
    sections: dict[str, Any] | None = None,
    web: dict[str, Any] | None = None,
    nlp_1: dict[str, Any] | None = None,
    nlp_7: dict[str, Any] | None = None,
    llm_provider: str | None = None,
    use_llm: bool = True,
) -> dict[str, Any]:
    fund = fund or {}
    snap = fund.get("snapshot") or {}
    name = fund.get("company_name") or ticker
    sector = f"{snap.get('sector') or '—'} / {snap.get('industry') or '—'}"
    payload = "\n".join(
        [
            f"Company: {name} ({ticker}) | Industry: {sector}",
            forensic_snippets(sections),
            "NLP Item 1:\n" + ((nlp_1 or {}).get("markdown") or "")[:2500],
            "NLP Item 7:\n" + ((nlp_7 or {}).get("markdown") or "")[:2500],
            "TRANSCRIPTS / GUIDANCE WEB:\n" + transcripts_corpus(web),
        ]
    )
    payload = payload[:24000]
    provider = llm_provider or current_llm_provider()
    md = ""
    mode = "rules"
    if use_llm and provider_available(provider) and payload.strip():
        try:
            result = summarize_text(
                payload, "Associate forensics", prompt_template=ASSOCIATE_PROMPT, provider=provider
            )
            md = sanitize_public_markdown((result.get("markdown") or "").strip())
            mode = result.get("mode") or provider
            if "## Segment breakdown" not in md:
                md = ""
        except Exception as exc:  # noqa: BLE001
            logger.warning("associate %s failed: %s", provider, exc)
            md = ""
    if not md:
        md = _rule_associate(payload)
        mode = "rules"
    return {
        "ticker": ticker.upper(),
        "ok": True,
        "mode": mode,
        "markdown": sanitize_public_markdown(md),
    }


def _rule_associate(payload: str) -> str:
    text = strip_boilerplate(payload)
    sentences = re.split(r"(?<=[.!?])\s+", text.replace("\n", " "))
    interesting = [
        s.strip()
        for s in sentences
        if len(s.strip()) > 50
        and re.search(
            r"(\$[\d,.]+|\d+(\.\d+)?\s*%|basis points|segment|guidance|covenant|lease|volume|mix)",
            s,
            re.I,
        )
    ]
    picked = interesting[:12]
    bullets = "\n".join(f"- {s}" for s in picked[:4]) or "- Not disclosed in extracts."
    rest = "\n".join(f"- {s}" for s in picked[4:8]) or "- Not disclosed in extracts."
    debt = "\n".join(f"- {s}" for s in picked[8:12]) or "- Not disclosed in extracts."
    return (
        "## Segment breakdown & revenue mix\n\n"
        f"{bullets}\n\n"
        "## Recent operational dynamics\n\n"
        f"{rest}\n\n"
        "## Balance sheet forensics & refinancing\n\n"
        f"{debt}\n\n"
        "## Guidance evolution & sentiment\n\n"
        "- Not disclosed in extracts at a period-by-period level; use earnings calendar and MD&A.\n"
    )


def format_associate_markdown(result: dict[str, Any]) -> str:
    body = (result.get("markdown") or "").strip()
    if not body:
        return ""
    return "## Associate forensics (segments, ops, credit, guidance)\n\n" + body + "\n"
