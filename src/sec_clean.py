"""Preprocess SEC extracts before LLM prompt injection."""

from __future__ import annotations

import re

_DISCLAIMER = re.compile(
    r"(?is)"
    r"(?:safe\s+harbor|cautionary\s+(?:note|statement)|forward[-\s]looking\s+statements?)"
    r".{0,120}?(?:include|caution|section\s+21e|private\s+securities\s+litigation|undue\s+reliance)"
    r".{0,8000}?(?=item\s+\d|note\s+\d|\n\n[A-Z]|\Z)"
)

_PAGE_BREAK_HYPHEN = re.compile(r"(\w+)\s*[-\u2013\u2014]{2,}\s*(\w+)")
_NEWLINE_HYPHEN = re.compile(r"(\w+)-\s*\n\s*(\w+)")
_TOC = re.compile(r"(?im)^\s*table of contents\s*$")
_PAGE_NUM = re.compile(r"(?im)^\s*(?:page\s+)?\d+\s+of\s+\d+\s*$")


def clean_sec_text(raw_text: str) -> str:
    """
    Strip Safe Harbor legal disclaimers, repeated headers,
    and broken table / page-break artifacts from SEC text.
    """
    if not raw_text:
        return ""

    def _drop_if_bounded(match: re.Match[str]) -> str:
        # Refuse to delete a huge span — that is almost always real MD&A.
        return "" if len(match.group(0)) <= 12_000 else match.group(0)

    cleaned = _DISCLAIMER.sub(_drop_if_bounded, raw_text)
    # User-specified FLS span (narrower "include …" form)
    cleaned = re.sub(
        r"(?is)forward-looking statements include.*?(?=item\s+\d|note\s+\d|\n\n[A-Z]|\Z)",
        _drop_if_bounded,
        cleaned,
    )
    # Fix broken hyphenated page breaks (e.g. 'top te --- e centers' / 'top-\nline')
    cleaned = _NEWLINE_HYPHEN.sub(r"\1\2", cleaned)
    cleaned = _PAGE_BREAK_HYPHEN.sub(r"\1\2", cleaned)
    cleaned = _TOC.sub("", cleaned)
    cleaned = _PAGE_NUM.sub("", cleaned)
    cleaned = re.sub(r"[ \t]+", " ", cleaned)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)

    lines = cleaned.splitlines()
    deduped: list[str] = []
    for ln in lines:
        key = ln.strip().lower()
        if key and deduped and key == deduped[-1].strip().lower():
            continue
        deduped.append(ln.rstrip())
    return "\n".join(deduped).strip()
