"""Peer comps via yfinance (free local data)."""

from __future__ import annotations

import logging
import math
import re
from typing import Any

import numpy as np
import pandas as pd
import yfinance as yf

from src.peer_lookup import INDUSTRY_PEER_MAP, resolve_peer_basket

logger = logging.getLogger(__name__)

# Backward-compatible alias for the extended directory in peer_lookup.py
SUB_INDUSTRY_PEERS = INDUSTRY_PEER_MAP

# Broader industry / sector keyword → peer tickers (best-effort defaults)
_PEER_MAP: list[tuple[tuple[str, ...], list[str]]] = [
    (("building", "plumbing", "hvac", "furnishings", "home improvement", "building products"), ["MAS", "AOS", "ALLE", "LII", "SPB", "FBIN"]),
    (("grocery", "supermarket", "food retail"), ["KR", "ACI", "WMT", "COST", "SFM"]),
    (("telecom", "telephone", "communication services"), ["T", "VZ", "TMUS", "EQIX", "CCI"]),
    (("software", "internet"), ["MSFT", "ORCL", "NOW", "PANW", "CRWD", "DDOG"]),
    (("semiconductor",), ["NVDA", "AMD", "AVGO", "QCOM", "TXN", "MU"]),
    (("medical device", "medical instruments", "surgical"), ["MDT", "SYK", "EW", "ABT", "ISRG", "BDX"]),
    (("aerospace", "defense"), ["RTX", "LMT", "BA", "NOC", "GD"]),
    (("biotech", "biotechnology"), ["VRTX", "REGN", "GILD", "BIIB", "AMGN"]),
    (("pharma", "pharmaceutical", "drug manufacturer"), ["PFE", "JNJ", "MRK", "LLY", "ABBV", "BMY"]),
    (("machinery", "industrial machinery"), ["CAT", "DE", "ETN", "ITW", "EMR"]),
    (("data center", "digital infrastructure"), ["CORZ", "IREN", "WULF", "APLD", "HUT", "DLR"]),
    (("auto parts", "auto components", "automotive", "auto manufacturer"), ["MGA", "BWA", "LEA", "VC", "MBLY", "ALV"]),
    (("information technology services", "it services"), ["ACN", "INFY", "WIT", "CTSH", "EPAM"]),
    (("bank", "financial"), ["JPM", "BAC", "WFC", "C", "GS"]),
    (("oil", "gas", "energy"), ["XOM", "CVX", "COP", "SLB", "EOG"]),
    (("retail", "consumer cyclical", "consumer defensive"), ["AMZN", "WMT", "TGT", "COST", "HD"]),
    (("healthcare",), ["PFE", "JNJ", "MRK", "LLY", "ABBV", "BMY"]),
    (("mining", "uranium", "metal"), ["CCJ", "UEC", "NXE", "UUUU", "FCX"]),
    (("utility", "electric"), ["NEE", "DUK", "SO", "D", "AEP"]),
]


def _norm_industry(text: str) -> str:
    s = (text or "").lower().replace("—", "-").replace("–", "-").replace("&", "and")
    s = re.sub(r"\s*-\s*", "-", s)
    return re.sub(r"\s+", " ", s).strip()


def get_curated_peers(industry_str: str, default_peers: list[str] | None = None) -> list[str]:
    """Return a precise sub-industry peer basket, else the supplied default list."""
    return resolve_peer_basket("", industry_str or "", default_peers)


def _median(vals: list[Any]) -> float | None:
    nums = []
    for v in vals:
        n = _to_float(v)
        if n is not None:
            nums.append(n)
    if not nums:
        return None
    nums.sort()
    mid = len(nums) // 2
    if len(nums) % 2:
        return nums[mid]
    return (nums[mid - 1] + nums[mid]) / 2.0


def _to_float(val: Any) -> float | None:
    if val is None:
        return None
    try:
        if isinstance(val, float) and math.isnan(val):
            return None
        return float(val)
    except (TypeError, ValueError):
        return None


def suggest_peers(ticker: str, sector: str | None = None, industry: str | None = None) -> list[str]:
    peers = resolve_peer_basket(sector or "", industry or "", [])
    if not peers:
        low = f"{sector or ''} {industry or ''}".lower()
        for keys, tickers in _PEER_MAP:
            if any(k in low for k in keys):
                peers = list(tickers)
                break
    t = ticker.upper()
    return [p for p in peers if p.upper() != t][:7]


def _price_return(hist: pd.DataFrame, years: float) -> float | None:
    if hist is None or hist.empty or "Close" not in hist.columns:
        return None
    try:
        closes = hist["Close"].dropna()
        if closes.empty:
            return None
        end = float(closes.iloc[-1])
        # approx trading days
        n = int(years * 252)
        if len(closes) <= n:
            start = float(closes.iloc[0])
        else:
            start = float(closes.iloc[-n])
        if start == 0:
            return None
        return (end / start) - 1.0
    except Exception:  # noqa: BLE001
        return None


def _ann_vol(hist: pd.DataFrame) -> float | None:
    if hist is None or hist.empty or "Close" not in hist.columns:
        return None
    try:
        rets = hist["Close"].pct_change().dropna()
        if len(rets) < 20:
            return None
        return float(rets.std() * math.sqrt(252))
    except Exception:  # noqa: BLE001
        return None


def _snapshot_ticker(sym: str) -> dict[str, Any]:
    t = yf.Ticker(sym)
    info = t.info or {}
    try:
        hist = t.history(period="5y")
    except Exception:  # noqa: BLE001
        hist = pd.DataFrame()
    mcap = _to_float(info.get("marketCap"))
    ebitda = _to_float(info.get("ebitda"))
    ev = _to_float(info.get("enterpriseValue"))
    total_debt = _to_float(info.get("totalDebt"))
    cash = _to_float(info.get("totalCash"))
    net_debt = None
    if total_debt is not None or cash is not None:
        net_debt = (total_debt or 0.0) - (cash or 0.0)
    ev_ebitda = (ev / ebitda) if ev is not None and ebitda not in (None, 0) else _to_float(info.get("enterpriseToEbitda"))
    revenue = _to_float(info.get("totalRevenue"))
    ev_sales = (
        (ev / revenue)
        if ev is not None and revenue not in (None, 0)
        else _to_float(info.get("enterpriseToRevenue"))
    )
    nd_ebitda = (net_debt / ebitda) if net_debt is not None and ebitda not in (None, 0) else None
    fcf = _to_float(info.get("freeCashflow"))
    fcf_yield = (fcf / mcap) if fcf is not None and mcap not in (None, 0) else None
    pe = _to_float(info.get("forwardPE")) or _to_float(info.get("trailingPE"))
    return {
        "ticker": sym.upper(),
        "name": info.get("shortName") or info.get("longName"),
        "price": _to_float(info.get("currentPrice") or info.get("regularMarketPrice")),
        "market_cap": mcap,
        "enterprise_value": ev,
        "ebitda": ebitda,
        "ev_to_ebitda": ev_ebitda,
        "ev_to_sales": ev_sales,
        "net_debt_to_ebitda": nd_ebitda,
        "pe": pe,
        "fcf_yield": fcf_yield,
        "roic": _to_float(info.get("returnOnEquity")),
        "beta": _to_float(info.get("beta")),
        "return_1y": _price_return(hist, 1.0),
        "return_5y": _price_return(hist, 5.0),
        "volatility": _ann_vol(hist),
        "history": hist,
    }


def fetch_peer_comps(
    ticker: str,
    peers: list[str] | None = None,
    fund: dict[str, Any] | None = None,
) -> dict[str, Any]:
    ticker = ticker.upper()
    fund = fund or {}
    snap = fund.get("snapshot") or {}
    sector = snap.get("sector") or fund.get("sector")
    industry = snap.get("industry") or fund.get("industry")
    if not peers:
        peers = suggest_peers(ticker, sector=sector, industry=industry)
    notes: list[str] = []
    if not peers:
        from src.preprocess import DEFAULT_PEER_FALLBACK

        peers = [p for p in DEFAULT_PEER_FALLBACK if p.upper() != ticker]
        notes.append("No industry peer map match; using default peer basket to populate comps.")
    else:
        curated = resolve_peer_basket(sector or "", industry or "", [])
        source = "curated sub-industry" if curated else "heuristic sector/industry"
        notes.append(f"Peer set ({source}): {', '.join(peers)}")

    universe = [ticker, *[p.upper() for p in peers if p.upper() != ticker]]
    rows: list[dict[str, Any]] = []
    histories: dict[str, pd.DataFrame] = {}
    for sym in universe:
        try:
            row = _snapshot_ticker(sym)
            histories[sym] = row.pop("history", pd.DataFrame())
            rows.append(row)
        except Exception as exc:  # noqa: BLE001
            logger.warning("peer %s failed: %s", sym, exc)
            notes.append(f"{sym}: {exc}")

    # Beta vs first peer if available
    subject_beta_vs_peer = None
    if len(universe) >= 2 and ticker in histories and universe[1] in histories:
        try:
            a = histories[ticker]["Close"].pct_change().dropna()
            b = histories[universe[1]]["Close"].pct_change().dropna()
            joined = pd.concat([a, b], axis=1, join="inner").dropna()
            if len(joined) > 60:
                cov = np.cov(joined.iloc[:, 0], joined.iloc[:, 1])
                var = cov[1, 1]
                if var:
                    subject_beta_vs_peer = float(cov[0, 1] / var)
                    notes.append(f"Beta vs {universe[1]} (daily, ~5y overlap): {subject_beta_vs_peer:.2f}")
        except Exception as exc:  # noqa: BLE001
            logger.debug("beta vs peer failed: %s", exc)

    others = [r for r in rows if (r.get("ticker") or "").upper() != ticker]
    median = {
        "ev_to_ebitda": _median([r.get("ev_to_ebitda") for r in others]),
        "ev_to_sales": _median([r.get("ev_to_sales") for r in others]),
        "pe": _median([r.get("pe") for r in others]),
        "fcf_yield": _median([r.get("fcf_yield") for r in others]),
        "net_debt_to_ebitda": _median([r.get("net_debt_to_ebitda") for r in others]),
        "roic": _median([r.get("roic") for r in others]),
    }

    return {
        "ticker": ticker,
        "peers": peers,
        "sector": sector,
        "industry": industry,
        "rows": rows,
        "median": median,
        "beta_vs_peer": subject_beta_vs_peer,
        "beta_vs_peer_symbol": universe[1] if len(universe) >= 2 else None,
        "notes": notes,
        "histories": {k: v for k, v in histories.items() if v is not None and not v.empty},
        "ok": bool(rows),
    }


def format_peer_comps_markdown(comps: dict[str, Any]) -> str:
    lines = [
        "## Peer & factor comps",
        "",
        f"- Sector / industry: {comps.get('sector') or '—'} / {comps.get('industry') or '—'}",
        f"- Peers: {', '.join(comps.get('peers') or []) or '—'}",
        "",
    ]
    rows = comps.get("rows") or []
    if not rows:
        lines.append("_No peer data available._")
        lines.append("")
        return "\n".join(lines) + "\n"

    def _m(v: Any) -> str:
        if v is None:
            return "—"
        v = float(v)
        sign = "-" if v < 0 else ""
        a = abs(v)
        if a >= 1e9:
            return f"{sign}${a / 1e9:.1f}B"
        if a >= 1e6:
            return f"{sign}${a / 1e6:.1f}M"
        return f"{sign}${a:,.0f}"

    def _pct(v: Any) -> str:
        return f"{float(v) * 100:.1f}%" if v is not None else "—"

    def _x(v: Any) -> str:
        return f"{float(v):.1f}x" if v is not None else "—"

    lines.append("| Ticker | Company | EV/EBITDA | P/E | FCF yield | ND/EBITDA | ROIC |")
    lines.append("|---|---|---:|---:|---:|---:|---:|")
    for r in rows:
        lines.append(
            "| {t} | {n} | {ev} | {pe} | {fy} | {nd} | {ro} |".format(
                t=r.get("ticker"),
                n=(r.get("name") or "—")[:28],
                ev=_x(r.get("ev_to_ebitda")),
                pe=_x(r.get("pe")) if r.get("pe") is not None else "—",
                fy=_pct(r.get("fcf_yield")),
                nd=_x(r.get("net_debt_to_ebitda")),
                ro=_pct(r.get("roic")),
            )
        )
    med = comps.get("median") or {}
    if med:
        lines.append(
            "| **Peer median** | | {ev} | {pe} | {fy} | {nd} | {ro} |".format(
                ev=_x(med.get("ev_to_ebitda")),
                pe=_x(med.get("pe")) if med.get("pe") is not None else "—",
                fy=_pct(med.get("fcf_yield")),
                nd=_x(med.get("net_debt_to_ebitda")),
                ro=_pct(med.get("roic")),
            )
        )
    lines.append("")
    for n in comps.get("notes") or []:
        lines.append(f"- {n}")
    lines.append("")
    lines.append("_Price returns are price-only (dividends ignored). Peer set is heuristic, not a formal comps universe._")
    lines.append("")
    return "\n".join(lines) + "\n"
