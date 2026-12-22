"""Curated sub-industry peer directory for comps and memo baskets."""

from __future__ import annotations

import re

INDUSTRY_PEER_MAP: dict[str, list[str]] = {
    # Automotive, Mobility & Smart Hardware
    "Auto Parts": ["MGA", "BWA", "LEA", "VC", "MBLY", "ALV"],
    "Auto Components": ["MGA", "BWA", "LEA", "VC", "MBLY", "ALV"],
    "Automotive": ["MGA", "BWA", "LEA", "VC", "MBLY", "ALV"],
    # Technology / AI / Digital Infrastructure
    "Data Center / Digital Infrastructure": ["CORZ", "IREN", "WULF", "APLD", "HUT", "DLR"],
    "Information Technology Services": ["ACN", "INFY", "WIT", "CTSH", "EPAM"],
    "Semiconductors": ["NVDA", "AMD", "AVGO", "QCOM", "TXN", "MU"],
    "Software - Infrastructure": ["MSFT", "ORCL", "NOW", "PANW", "CRWD", "DDOG"],
    "Software - Application": ["CRM", "ADBE", "INTU", "WDAY", "NOW"],
    # Healthcare & Devices
    "Medical Devices": ["MDT", "SYK", "EW", "ABT", "ISRG", "BDX"],
    "Biotechnology": ["VRTX", "REGN", "GILD", "BIIB", "AMGN"],
    "Pharmaceuticals": ["PFE", "JNJ", "MRK", "LLY", "ABBV", "BMY"],
    # Industrials & Building Products
    "Building Products & Equipment": ["MAS", "AOS", "ALLE", "LII", "SPB", "FBIN"],
    "Aerospace & Defense": ["RTX", "LMT", "BA", "NOC", "GD"],
    "Industrial Machinery": ["CAT", "DE", "ETN", "ITW", "EMR"],
}

# Common yfinance industry labels that should hit a curated basket
_INDUSTRY_ALIASES: dict[str, str] = {
    "building products": "Building Products & Equipment",
    "furnishings fixtures and appliances": "Building Products & Equipment",
    "drug manufacturers general": "Pharmaceuticals",
    "drug manufacturers specialty and generic": "Pharmaceuticals",
    "medical instruments and supplies": "Medical Devices",
    "medical devices": "Medical Devices",
    "biotechnology": "Biotechnology",
    "semiconductor equipment and materials": "Semiconductors",
    "software application": "Software - Application",
    "software infrastructure": "Software - Infrastructure",
    "information technology services": "Information Technology Services",
    "auto parts": "Auto Parts",
    "auto components": "Auto Components",
    "auto manufacturers": "Automotive",
    "auto and truck dealerships": "Automotive",
    "reit specialty": "Data Center / Digital Infrastructure",
    "farm and heavy construction machinery": "Industrial Machinery",
    "specialty industrial machinery": "Industrial Machinery",
}


def _norm(text: str) -> str:
    s = (text or "").lower().replace("—", "-").replace("–", "-").replace("&", "and")
    s = re.sub(r"\s*-\s*", "-", s)
    s = re.sub(r"[^a-z0-9 /+-]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def resolve_peer_basket(
    sector_str: str,
    industry_str: str,
    default_peers: list[str] | None = None,
) -> list[str]:
    """Return the curated basket for sector/industry, else default_peers."""
    defaults = list(default_peers or [])
    lookup_key = f"{sector_str or ''} / {industry_str or ''}"
    lookup_n = _norm(lookup_key)
    industry_n = _norm(industry_str or "")

    alias = _INDUSTRY_ALIASES.get(industry_n)
    if alias and alias in INDUSTRY_PEER_MAP:
        return list(INDUSTRY_PEER_MAP[alias])

    for key, peers in sorted(INDUSTRY_PEER_MAP.items(), key=lambda kv: -len(kv[0])):
        kn = _norm(key)
        if kn in lookup_n or kn in industry_n or (industry_n and industry_n in kn):
            return list(peers)
    return defaults
