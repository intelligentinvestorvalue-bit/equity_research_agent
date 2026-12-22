"""Local NLP engine via Ollama / Google Gemini, with rule-based fallback."""



from __future__ import annotations



import logging

import re

from typing import Any



from src.llm_providers import (

    current_llm_provider,

    generate,

    model_label,

    ollama_available,

    provider_available,

)
from src.sec_clean import clean_sec_text



logger = logging.getLogger(__name__)



ANALYSIS_PROMPT = """You are an institutional equity research analyst. Analyze the filing excerpt below.

Use ONLY evidence in the text. Do not invent financial figures.



Return Markdown with EXACTLY three high-density analytical bullet points (no more, no less)

under the section label provided. Each bullet should be 2–4 sentences of publication-grade prose.



Excerpt:

{chunk}

"""



BUSINESS_PROMPT = """You are an institutional equity research analyst summarizing 10-K Item 1 (Business).

Use ONLY the excerpt. Do not invent products, segments, store counts, or dollar figures not in the text.



Return Markdown with EXACTLY three high-density analytical bullets covering:

1) Store network / omnichannel footprint and geographic or channel mix when stated

2) Own Brands / private-label penetration and associated economics when stated (cite any $ figures in text)

3) Supply-chain scale, logistics, or sourcing advantages when stated



Write fluent prose bullets (not key=value dumps). If a theme is not covered, say so in one short clause within that bullet.



Excerpt:

{chunk}

"""



RISK_PROMPT = """You are an institutional equity research analyst summarizing 10-K Item 1A (Risk Factors).

Use ONLY the excerpt. Do not invent risks.



Return Markdown with EXACTLY three high-density analytical bullets covering:

1) Regulatory / legal / compliance environment

2) Margin, cost inflation, competitive, or commodity pressures

3) Union labor / human capital / wage / workforce dynamics (or workforce risk generally if unions not mentioned)



Fluent publication-grade prose. No keyword-hit lists.



Excerpt:

{chunk}

"""



MDA_PROMPT = """You are an institutional equity research analyst summarizing 10-K/10-Q Item 7 (MD&A).

Use ONLY the excerpt. Do not invent guidance or initiatives.



Return Markdown with EXACTLY three high-density analytical bullets covering:

1) Operational productivity / efficiency initiatives (name programs only if stated, e.g. retail ops tools)

2) Digital, media, advertising, or membership/collective growth vectors when stated

3) Margin guidance, profitability outlook, or explicit forward cost/margin commentary



Fluent publication-grade prose. No raw dictionaries or key=value dumps.



Excerpt:

{chunk}

"""





def chunk_text(text: str, max_chars: int = 6000, overlap: int = 400) -> list[str]:

    if not text:

        return []

    if len(text) <= max_chars:

        return [text]

    chunks: list[str] = []

    start = 0

    while start < len(text):

        end = min(len(text), start + max_chars)

        chunks.append(text[start:end])

        if end >= len(text):

            break

        start = max(0, end - overlap)

    return chunks


def _prepare_filing_text(text: str, provider: str | None) -> list[str]:
    """Clean SEC artifacts; Gemini gets one truncated chunk (no reduce pass)."""
    cleaned = clean_sec_text(text)
    active = provider or current_llm_provider()
    if active == "google":
        return [cleaned[:28_000]] if cleaned else []
    return chunk_text(cleaned, max_chars=6000)





def sanitize_public_markdown(md: str) -> str:

    """Strip internal fallback tags and keyword-hit headers from publication text."""

    if not md:

        return md

    out = md

    out = re.sub(r"\s*\(rule-based fallback[^)]*\)", "", out, flags=re.I)

    out = re.sub(r"\*\*Keyword hits:\*\*[^\n]*\n*", "", out, flags=re.I)

    out = re.sub(r"(?im)^Keyword hits:\s*.*\n?", "", out)

    out = re.sub(r"(?im)^Mode:\s*(rule_based|ollama|google)\s*$", "", out)

    # key=value dumps → leave for LLM re-write paths; light scrub of obvious raw dumps in one line

    out = re.sub(

        r"(?im)^(?:sector|industry|revenue|ticker)=[^\n]+$",

        "",

        out,

    )

    return out.strip() + ("\n" if md.endswith("\n") else "")





def rule_based_summary(text: str, label: str, *, max_sentences: int = 8) -> str:

    """Fallback when LLM is unreachable: excerpt bullets without internal tags."""

    if not text:

        return f"### {label}\nNo text available.\n"

    keywords = [

        "risk",

        "uncertainty",

        "litigation",

        "regulation",

        "competition",

        "guidance",

        "capex",

        "revenue",

        "margin",

        "supply chain",

        "cyber",

        "interest rate",

        "customer",

        "segment",

        "product",

        "service",

        "market",

        "operations",

        "network",

        "subsidiary",

        "union",

        "labor",

        "lease",

        "digital",

        "brand",

        "store",

    ]

    lower = text.lower()

    hits = [kw for kw in keywords if kw in lower]

    sentences = re.split(r"(?<=[.!?])\s+", text.replace("\n", " "))

    sentences = [s.strip() for s in sentences if len(s.strip()) > 40]

    interesting = [s for s in sentences if any(kw in s.lower() for kw in hits)]

    picked = interesting[:max_sentences] or sentences[:max_sentences]

    # Prefer exactly 3 publication bullets when possible

    three = picked[:3] if len(picked) >= 3 else picked

    while len(three) < 3 and sentences:

        cand = sentences[len(three) % len(sentences)]

        if cand not in three:

            three.append(cand)

        else:

            break

    bullets = "\n".join(f"- {s}" for s in three[:3]) or "- Filing excerpt did not yield usable analytical bullets."

    return sanitize_public_markdown(f"### {label}\n{bullets}\n")





def _label_prompt(label: str) -> str:

    low = (label or "").lower()

    if "item 1a" in low or "risk" in low:

        return RISK_PROMPT

    if "item 7" in low or "md&a" in low or "mda" in low:

        return MDA_PROMPT

    if "item 1" in low or "business" in low:

        return BUSINESS_PROMPT

    return ANALYSIS_PROMPT





def summarize_business(

    text: str | None,

    use_llm: bool = True,

    provider: str | None = None,

) -> dict[str, Any]:

    """Item 1 Business — three high-density analytical bullets."""

    label = "Item 1 — Business"

    if not text:

        return {

            "label": label,

            "mode": "empty",

            "markdown": f"### {label}\nNo Item 1 Business text extracted.\n",

        }

    text = clean_sec_text(text)



    active = provider or current_llm_provider()

    if not use_llm or not provider_available(active):

        return {

            "label": label,

            "mode": "rule_based",

            "markdown": rule_based_summary(text, label, max_sentences=12),

            "provider": active,

        }



    parts: list[str] = []

    try:

        chunk_size = 12000 if active == "google" else 6000

        for i, chunk in enumerate(_prepare_filing_text(text, active), start=1):

            prompt = BUSINESS_PROMPT.format(chunk=chunk)

            parts.append(generate(prompt, active) or f"(empty model response for chunk {i})")

        if len(parts) == 1:

            md = f"### {label}\n{parts[0]}\n"

        else:

            combined = "\n\n".join(f"#### Chunk {i}\n{p}" for i, p in enumerate(parts, start=1))

            reduce_prompt = (

                "Combine these chunk summaries into EXACTLY three high-density analytical "

                "Markdown bullets on (1) store/omnichannel footprint, (2) Own Brands / private label "

                "economics, (3) supply-chain scale. Deduplicate. Do not invent facts.\n\n" + combined

            )

            md = f"### {label}\n{generate(reduce_prompt, active) or combined}\n"

        return {

            "label": label,

            "mode": active,

            "markdown": sanitize_public_markdown(md),

            "model": model_label(active),

            "provider": active,

        }

    except Exception as exc:  # noqa: BLE001

        logger.warning("%s business summarize failed: %s", active, exc)

        return {

            "label": label,

            "mode": "rule_based",

            "error": str(exc),

            "provider": active,

            "markdown": rule_based_summary(text, label, max_sentences=12),

        }





def summarize_section(

    text: str | None,

    label: str,

    use_llm: bool = True,

    provider: str | None = None,

) -> dict[str, Any]:

    return summarize_text(

        text,

        label,

        prompt_template=_label_prompt(label),

        use_llm=use_llm,

        provider=provider,

    )





def summarize_text(

    text: str | None,

    label: str,

    prompt_template: str = ANALYSIS_PROMPT,

    use_llm: bool = True,

    provider: str | None = None,

) -> dict[str, Any]:

    if not text:

        return {"label": label, "mode": "empty", "markdown": f"### {label}\nNo text extracted.\n"}

    text = clean_sec_text(text)



    active = provider or current_llm_provider()

    if not use_llm or not provider_available(active):

        return {

            "label": label,

            "mode": "rule_based",

            "markdown": rule_based_summary(text, label),

            "provider": active,

        }



    chunk_size = 12000 if active == "google" else 6000

    parts: list[str] = []

    try:

        for i, chunk in enumerate(_prepare_filing_text(text, active), start=1):

            prompt = prompt_template.format(chunk=chunk)

            parts.append(generate(prompt, active) or f"(empty model response for chunk {i})")

        if len(parts) == 1:

            md = f"### {label}\n{parts[0]}\n"

        else:

            combined = "\n\n".join(f"#### Chunk {i}\n{p}" for i, p in enumerate(parts, start=1))

            reduce_prompt = (

                "Combine these chunk summaries into EXACTLY three high-density analytical "

                "Markdown bullets. Deduplicate and keep only evidence-backed points. "

                "Do not invent figures.\n\n" + combined

            )

            md = f"### {label}\n{generate(reduce_prompt, active)}\n"

        return {

            "label": label,

            "mode": active,

            "markdown": sanitize_public_markdown(md),

            "model": model_label(active),

            "provider": active,

        }

    except Exception as exc:  # noqa: BLE001

        logger.warning("%s summarize failed: %s", active, exc)

        return {

            "label": label,

            "mode": "rule_based",

            "error": str(exc),

            "provider": active,

            "markdown": rule_based_summary(text, label),

        }





def run_nlp(sections: dict[str, Any], provider: str | None = None) -> dict[str, Any]:

    active = provider or current_llm_provider()

    business = summarize_business(sections.get("item_1"), provider=active)

    item_1a = summarize_section(

        sections.get("item_1a"), "Item 1A — Risk Factors", provider=active

    )

    item_7 = summarize_section(sections.get("item_7"), "Item 7 — MD&A", provider=active)

    report = "\n".join([business["markdown"], item_1a["markdown"], item_7["markdown"]])

    return {

        "ticker": sections.get("ticker"),

        "ollama_up": ollama_available(),

        "provider": active,

        "business": business,

        "item_1a": item_1a,

        "item_7": item_7,

        "markdown": sanitize_public_markdown(report),

    }





__all__ = [

    "ANALYSIS_PROMPT",

    "BUSINESS_PROMPT",

    "RISK_PROMPT",

    "MDA_PROMPT",

    "chunk_text",

    "ollama_available",

    "rule_based_summary",

    "run_nlp",

    "sanitize_public_markdown",

    "summarize_business",

    "summarize_section",

    "summarize_text",

]


