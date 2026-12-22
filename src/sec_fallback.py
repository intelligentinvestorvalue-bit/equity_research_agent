"""SEC Item 1 / 1A / 7 web fallback when local 10-K extraction fails."""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)

SEC_FALLBACK_PROMPT = """You are an equity research assistant synthesizing a qualitative SEC overview
from public web snippets about {company} ({ticker}).

Tag every claim as coming from web sources — not a verified EDGAR extract.
Write Markdown with heading: ### {label} [Web SEC Fallback]

Focus only on:
1) Business / products / segments (for Item 1)
2) Material risk factors (for Item 1A)
3) Operating commentary / MD&A themes (for Item 7)

Do not invent financial figures. If evidence is thin, say what is missing.
Use short bullets and name source titles when possible.

Material:
{chunk}
"""

TOPIC_BY_ITEM = {
    "item_1": ("Item 1 — Business", "10-K Item 1 Business Overview OR company overview products segments"),
    "item_1a": ("Item 1A — Risk Factors", "10-K Item 1A Risk Factors OR material risks regulatory litigation"),
    "item_7": ("Item 7 — MD&A", "10-K Item 7 MD&A OR management discussion outlook margins"),
}


def section_is_empty(sections: dict[str, Any] | None, key: str) -> bool:
    if not sections:
        return True
    text = (sections.get(key) or "").strip()
    chars = sections.get(f"{key}_chars")
    if chars is not None:
        try:
            if int(chars) <= 0 and not text:
                return True
        except (TypeError, ValueError):
            pass
    return len(text) < 80


def synthesize_sec_web_fallback(
    *,
    ticker: str,
    company_name: str | None,
    item_key: str,
    provider: str | None = None,
) -> dict[str, Any]:
    """Primary web fetch for missing Item 1 / 1A / 7; tag as [Web SEC Fallback]."""
    from src.nlp_engine import summarize_text
    from src.web_engine import corpus_from_web, disambiguate_queries, search_and_read

    label, topic = TOPIC_BY_ITEM.get(item_key, ("SEC section", "10-K filing overview"))
    company = (company_name or ticker).strip()
    queries = disambiguate_queries(
        [
            topic,
            f"SEC EDGAR {topic}",
            "investor relations business description",
        ],
        ticker,
        company,
        limit=3,
    )
    try:
        web = search_and_read(
            queries,
            max_results_per_query=4,
            max_pages_to_fetch=3,
            ticker=ticker,
            company_name=company,
        )
    except Exception as exc:  # noqa: BLE001
        logger.warning("SEC web fallback search failed for %s %s: %s", ticker, item_key, exc)
        return {
            "label": label,
            "mode": "web_sec_fallback_empty",
            "markdown": (
                f"### {label} [Web SEC Fallback]\n\n"
                f"Local 10-K extraction produced no usable text, and the web backup search failed "
                f"({exc}). Manual EDGAR review required.\n"
            ),
            "provider": provider,
            "fallback": True,
            "queries": queries,
        }

    corpus = corpus_from_web(web, max_chars=12000)
    if not corpus.strip():
        return {
            "label": label,
            "mode": "web_sec_fallback_empty",
            "markdown": (
                f"### {label} [Web SEC Fallback]\n\n"
                "Local 10-K extraction produced no usable text, and web search returned no "
                "usable snippets. Manual EDGAR review required.\n"
            ),
            "provider": provider,
            "fallback": True,
            "queries": queries,
            "web": web,
        }

    prompt = SEC_FALLBACK_PROMPT.replace("{company}", company).replace("{ticker}", ticker).replace(
        "{label}", label
    )
    result = summarize_text(
        corpus,
        f"{label} [Web SEC Fallback]",
        prompt_template=prompt,
        provider=provider,
    )
    md = (result.get("markdown") or "").strip()
    if "[Web SEC Fallback]" not in md:
        md = f"### {label} [Web SEC Fallback]\n\n{md}\n"
    if not md.endswith("\n"):
        md += "\n"
    md += (
        "\n_Source tag: **[Web SEC Fallback]** — synthesized from public web results after "
        "local Item extraction failed; verify against EDGAR before relying on wording._\n"
    )
    return {
        "label": label,
        "mode": "web_sec_fallback",
        "markdown": md,
        "model": result.get("model"),
        "provider": result.get("provider") or provider,
        "fallback": True,
        "queries": queries,
        "web": {
            "hit_count": web.get("hit_count"),
            "fetched_ok": web.get("fetched_ok"),
            "queries": web.get("queries"),
        },
    }
