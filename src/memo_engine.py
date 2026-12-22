"""Institutional memo thesis sections (LLM + rule-based fallback)."""

from __future__ import annotations

import logging
import re
from typing import Any

from src.llm_providers import current_llm_provider, provider_available
from src.nlp_engine import sanitize_public_markdown

logger = logging.getLogger(__name__)

REQUIRED_MEMO_HEADINGS = [
    "## 1. Executive Summary & Investment Recommendation",
    "## 2. Variant Perception & Street Consensus Debate",
    "## 3. Segment Operating Teardown & Revenue Forensics",
    "## 4. Balance Sheet, Credit Durability & Capital Allocation",
    "## 5. Integrated Valuation & Scenario Blueprint",
    "## 6. Catalyst Roadmap & Thesis Falsifiers",
]

REQUIRED_EQUITY_HEADINGS = [
    "## 1. Executive Summary & Valuation Summary Table",
    "## 2. Variant Perception & Street Consensus Debate",
    "## 3. Segment Operating Teardown & Revenue Forensics",
    "## 4. Balance Sheet, Credit Durability & Capital Allocation",
    "## 5. Integrated Valuation & Scenario Blueprint",
    "## 6. Catalyst Roadmap & Thesis Falsification Criteria",
]

_HEADING_NEEDLES = [
    "executive summary",
    "variant perception",
    "segment operating teardown",
    "balance sheet, credit durability",
    "integrated valuation",
    "catalyst roadmap",
]

_EQUITY_NEEDLES = [
    "executive summary",
    "variant perception",
    "segment operating teardown",
    "balance sheet, credit durability",
    "integrated valuation",
    "catalyst roadmap",
]


def _headings_ok(body: str, prompt_id: str = "memo") -> bool:
    low = (body or "").lower()
    needles = _EQUITY_NEEDLES if prompt_id == "equity" else _HEADING_NEEDLES
    return all(n in low for n in needles)

MEMO_PROMPT = """You are a Lead Equity Research Analyst at a top-tier institutional asset manager.
Write a unified institutional research memorandum using ONLY the facts in the context.
This is a local research draft, not a solicitation — still assign a relative rating from the math.

GUARDRAILS:
- Strip Safe Harbor, generic legal risk, and boilerplate. No raw dicts or fallback tags.
- Never print an uninterpreted negative share price. If equity is impaired, state the $0 option floor
  and implied debt recovery (EV / net debt).
- Distinguish Funded Net Debt vs ASC 842 leases. Use the DCF net-debt basis given in context.
- Do not invent segment margins, covenants, or guidance. Write "Not disclosed" if missing.
- Rating must be one of OVERWEIGHT / NEUTRAL / UNDERWEIGHT, derived from blended 12-month PT vs spot:
  >15% upside → OVERWEIGHT; between −15% and +15% → NEUTRAL; <−15% → UNDERWEIGHT.

Write markdown with these EXACT top-level headings (##) and nothing else at the top level:

## 1. Executive Summary & Investment Recommendation
## 2. Variant Perception & Street Consensus Debate
## 3. Segment Operating Teardown & Revenue Forensics
## 4. Balance Sheet, Credit Durability & Capital Allocation
## 5. Integrated Valuation & Scenario Blueprint
## 6. Catalyst Roadmap & Thesis Falsifiers

Context:
{chunk}
"""


def _money(v: Any) -> str:
    if v is None:
        return "—"
    try:
        v = float(v)
    except (TypeError, ValueError):
        return "—"
    sign = "-" if v < 0 else ""
    a = abs(v)
    if a >= 1e9:
        return f"{sign}${a / 1e9:.2f}B"
    if a >= 1e6:
        return f"{sign}${a / 1e6:.2f}M"
    return f"{sign}${a:,.0f}"


def _pct(v: Any) -> str:
    if v is None:
        return "—"
    try:
        return f"{float(v) * 100:.1f}%"
    except (TypeError, ValueError):
        return "—"


def _price(v: Any) -> str:
    if v is None:
        return "—"
    try:
        return f"${float(v):.2f}"
    except (TypeError, ValueError):
        return "—"


def _peer_implied_price(
    fund: dict[str, Any] | None,
    peers: dict[str, Any] | None,
) -> float | None:
    fund = fund or {}
    cap = fund.get("capital_structure") or {}
    ebitda = fund.get("ebitda")
    revenue = fund.get("revenue")
    shares = fund.get("shares_outstanding")
    nd = cap.get("funded_net_debt")
    if nd is None:
        nd = cap.get("net_debt") or 0.0
    med = (peers or {}).get("median") or {}

    def _med(key: str) -> float | None:
        val = med.get(key)
        if val is not None:
            try:
                return float(val)
            except (TypeError, ValueError):
                return None
        others = [
            r.get(key)
            for r in (peers or {}).get("rows") or []
            if (r.get("ticker") or "").upper() != (fund.get("ticker") or "").upper()
            and r.get(key) is not None
        ]
        if not others:
            return None
        others = sorted(float(x) for x in others)
        mid = len(others) // 2
        return others[mid] if len(others) % 2 else (others[mid - 1] + others[mid]) / 2.0

    try:
        if shares in (None, 0):
            return None
        if ebitda not in (None, 0) and float(ebitda) > 0:
            mult = _med("ev_to_ebitda")
            if mult is None:
                return None
            equity = float(mult) * float(ebitda) - float(nd or 0.0)
        elif revenue not in (None, 0) and float(revenue) > 0:
            mult = _med("ev_to_sales")
            if mult is None:
                return None
            equity = float(mult) * float(revenue) - float(nd or 0.0)
        else:
            return None
        if equity < 0:
            return 0.0
        return equity / float(shares)
    except (TypeError, ValueError, ZeroDivisionError):
        return None


def _blend_target(
    valuation: dict[str, Any] | None,
    multiples: dict[str, Any] | None,
    scenario_ranges: dict[str, Any] | None,
    spot: Any,
    peers: dict[str, Any] | None = None,
    fund: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """40/30/30 DCF–multiples–peers, or adaptive EV/Sales when DCF is a $0 floor."""
    dcf_px = ((valuation or {}).get("scenarios") or {}).get("base", {}).get("share_price")
    mul_px = ((multiples or {}).get("scenarios") or {}).get("base", {}).get("share_price")
    if mul_px is None:
        mul_px = (scenario_ranges or {}).get("expected_mid")
    peer_px = _peer_implied_price(fund, peers)
    ebitda = (fund or {}).get("ebitda")
    fcf = (fund or {}).get("free_cash_flow")
    cash_burn = False
    try:
        cash_burn = (ebitda is not None and float(ebitda) <= 0) or (
            fcf is not None and float(fcf) <= 0
        )
    except (TypeError, ValueError):
        cash_burn = False
    dcf_floor = False
    try:
        dcf_floor = dcf_px is not None and float(dcf_px) <= 0
    except (TypeError, ValueError):
        dcf_floor = False
    adaptive = bool(cash_burn or dcf_floor)
    weights: list[tuple[float, float]] = []
    if adaptive:
        if mul_px is not None:
            weights.append((0.50, float(mul_px)))
        if peer_px is not None:
            weights.append((0.50, float(peer_px)))
        method_note = (
            "Adaptive: $0 DCF floor excluded from PT; 50% EV/Sales or run-rate multiples / "
            "50% peer asset multiples"
        )
    else:
        if dcf_px is not None:
            weights.append((0.40, float(dcf_px)))
        if mul_px is not None:
            weights.append((0.30, float(mul_px)))
        if peer_px is not None:
            weights.append((0.30, float(peer_px)))
        method_note = "40% faded UFCF DCF / 30% SOTP-EV multiples / 30% peer multiples"
    if not weights:
        return {
            "blended": None,
            "upside": None,
            "rating": "NEUTRAL",
            "dcf": dcf_px,
            "multiples": mul_px,
            "sotp": mul_px,
            "peers": peer_px,
            "adaptive": adaptive,
            "method_note": method_note,
        }
    wsum = sum(w for w, _ in weights)
    blended = sum(w * px for w, px in weights) / wsum
    upside = None
    try:
        sp = float(spot) if spot not in (None, 0) else None
    except (TypeError, ValueError):
        sp = None
    if sp:
        upside = blended / sp - 1.0
        if upside > 0.15:
            rating = "OVERWEIGHT"
        elif upside < -0.15:
            rating = "UNDERWEIGHT"
        else:
            rating = "NEUTRAL"
    else:
        rating = "NEUTRAL"
    return {
        "blended": blended,
        "upside": upside,
        "rating": rating,
        "dcf": dcf_px,
        "multiples": mul_px,
        "sotp": mul_px,
        "peers": peer_px,
        "adaptive": adaptive,
        "method_note": method_note,
    }


def _build_context(
    ticker: str,
    fund: dict[str, Any] | None,
    valuation: dict[str, Any] | None,
    multiples: dict[str, Any] | None,
    peers: dict[str, Any] | None,
    web: dict[str, Any] | None,
    nlp_business: dict[str, Any] | None,
    nlp_1a: dict[str, Any] | None,
    nlp_7: dict[str, Any] | None,
    earnings: dict[str, Any] | None,
    filings_extra: dict[str, Any] | None,
    goal: str = "",
    scenario_ranges: dict[str, Any] | None = None,
    altman: dict[str, Any] | None = None,
    associate: dict[str, Any] | None = None,
) -> str:
    fund = fund or {}
    snap = fund.get("snapshot") or {}
    cap = fund.get("capital_structure") or {}
    ratios = fund.get("ratios") or {}
    growth = fund.get("growth") or {}
    hist = fund.get("history") or {}
    parts = [
        f"Ticker: {ticker}",
        f"Company: {fund.get('company_name')}",
        f"Goal: {goal or 'Institutional deep-dive memo — Wall Street forensic framework'}",
        f"Price: {fund.get('price')}, Mkt cap: {_money(fund.get('market_cap'))}, EV: {_money(snap.get('enterprise_value'))}",
        f"Sector/Industry: {snap.get('sector')} / {snap.get('industry')}",
        f"Revenue: {_money(fund.get('revenue'))}, EBITDA: {_money(fund.get('ebitda'))}, "
        f"Operating income/EBIT: {_money(fund.get('operating_income'))}, FCF: {_money(fund.get('free_cash_flow'))}",
        f"Operating margin: {_pct(fund.get('operating_margin') or ratios.get('operating_margin'))}, "
        f"FCF yield: {_pct(ratios.get('fcf_yield'))}, ROIC: {_pct(ratios.get('roic'))}",
        f"Net debt (reported): {_money(cap.get('net_debt'))}, Funded net debt: {_money(cap.get('funded_net_debt'))}, "
        f"Total debt: {_money(cap.get('total_debt'))}, Funded debt: {_money(cap.get('funded_debt'))}, "
        f"Lease liabilities: {_money(cap.get('lease_liabilities'))}, Cash: {_money(cap.get('cash'))}, "
        f"ND/EBITDA: {cap.get('net_debt_to_ebitda')}, Funded ND/EBITDA: {cap.get('funded_net_debt_to_ebitda')}, "
        f"DCF uses funded ND: {cap.get('use_funded_net_debt_for_dcf')}, "
        f"D/E: {ratios.get('debt_to_equity')}, Book equity: {_money(cap.get('book_equity'))}",
        f"Working capital: {_money(cap.get('working_capital'))}, Current ratio: {cap.get('current_ratio')}, "
        f"Total assets: {_money(cap.get('total_assets'))}, Total liabilities: {_money(cap.get('total_liabilities'))}",
        f"Rev YoY: {_pct(growth.get('latest_revenue_yoy'))}, FCF YoY: {_pct(growth.get('latest_fcf_yoy'))}, "
        f"Rev CAGR: {_pct(growth.get('revenue_cagr'))}, FCF CAGR: {_pct(growth.get('fcf_cagr'))}",
        f"52w: {snap.get('fifty_two_week_low')} – {snap.get('fifty_two_week_high')}, beta={snap.get('beta')}",
        f"Street (sparse): target mean={snap.get('target_mean_price')}, rec={snap.get('recommendation')}",
    ]
    ni_hist = hist.get("net_income") or []
    fcf_hist = hist.get("free_cash_flow") or []
    if ni_hist or fcf_hist:
        parts.append("Historical NI vs FCF (newest first, up to 4 periods):")
        for i in range(min(4, max(len(ni_hist), len(fcf_hist)))):
            ni = ni_hist[i] if i < len(ni_hist) else {}
            fc = fcf_hist[i] if i < len(fcf_hist) else {}
            parts.append(
                f"  {ni.get('period') or fc.get('period')}: "
                f"NI={_money(ni.get('value'))}, FCF={_money(fc.get('value'))}"
            )
    if altman and (altman.get("ok") or altman.get("z") is not None):
        parts.append(
            f"Altman Z: z={altman.get('z')}, zone={altman.get('zone')}, "
            f"model={altman.get('primary_model')}, read={altman.get('medium_term_read')}"
        )
    if multiples and multiples.get("scenarios"):
        for k, sc in (multiples.get("scenarios") or {}).items():
            parts.append(
                f"EV/EBITDA {k}: ebitda={_money(sc.get('ebitda'))}, mult={sc.get('multiple')}, "
                f"equity={_money(sc.get('equity_value'))}, px={sc.get('share_price')}"
            )
    if valuation and valuation.get("scenarios"):
        parts.append(
            f"DCF spot={valuation.get('spot_price')}, base_revenue={_money(valuation.get('base_revenue'))}, "
            f"shares={valuation.get('shares')}, net_debt={_money(valuation.get('net_debt'))}, "
            f"net_debt_basis={valuation.get('net_debt_basis')}, "
            f"reported_net_debt={_money(valuation.get('reported_net_debt'))}, "
            f"lease_liabilities={_money(valuation.get('lease_liabilities'))}"
        )
        for note in valuation.get("lease_notes") or []:
            parts.append(f"Lease note: {note}")
        for k, sc in (valuation.get("scenarios") or {}).items():
            p = sc.get("params") or {}
            parts.append(
                f"DCF {k}: growth={p.get('revenue_growth')}, fcf_margin={p.get('fcf_margin')}, "
                f"wacc={p.get('wacc')}, term_g={p.get('terminal_growth')}, "
                f"equity={_money(sc.get('equity_value'))}, share_price={sc.get('share_price')}"
            )
    if scenario_ranges and scenario_ranges.get("scenarios"):
        parts.append(
            f"Driver scenario expected mid={scenario_ranges.get('expected_mid')} "
            f"horizon={scenario_ranges.get('horizon')}"
        )
        for k, sc in (scenario_ranges.get("scenarios") or {}).items():
            parts.append(
                f"Driver scenario {k}: prob={sc.get('probability')} "
                f"range={sc.get('price_low')}-{sc.get('price_high')} mid={sc.get('price_mid')}"
            )
        for h in (scenario_ranges.get("headwinds") or [])[:5]:
            parts.append(f"Headwind: {h.get('theme')} — {h.get('signal')}")
        for t in (scenario_ranges.get("tailwinds") or [])[:5]:
            parts.append(f"Tailwind: {t.get('theme')} — {t.get('signal')}")
    if peers:
        parts.append(f"Peers: {', '.join(peers.get('peers') or [])}")
        for r in (peers.get("rows") or [])[:6]:
            parts.append(
                f"Peer {r.get('ticker')}: EV/EBITDA={r.get('ev_to_ebitda')}, "
                f"ND/EBITDA={r.get('net_debt_to_ebitda')}, 1y={r.get('return_1y')}, vol={r.get('volatility')}"
            )
    if earnings:
        parts.append(f"Next earnings: {earnings.get('next_earnings')}")
        for r in (earnings.get("rows") or [])[:4]:
            parts.append(
                f"Earnings {r.get('date')}: est={r.get('eps_estimate')} act={r.get('eps_actual')} move={r.get('one_day_move')}"
            )
    if filings_extra:
        for f in (filings_extra.get("recent") or [])[:8]:
            parts.append(f"Filing {f.get('form')} {f.get('filing_date')}: {f.get('description') or f.get('accession')}")
    if nlp_business:
        parts.append(
            "Item 1 Business summary:\n"
            + sanitize_public_markdown((nlp_business.get("markdown") or "")[:6000])
        )
    if nlp_1a:
        parts.append(
            "Item 1A summary:\n" + sanitize_public_markdown((nlp_1a.get("markdown") or "")[:2200])
        )
    if nlp_7:
        parts.append(
            "Item 7 MD&A summary:\n" + sanitize_public_markdown((nlp_7.get("markdown") or "")[:2200])
        )
    blend = _blend_target(
        valuation, multiples, scenario_ranges, fund.get("price"), peers=peers, fund=fund
    )
    parts.append(
        f"Blended PT={_price(blend.get('blended'))} rating={blend.get('rating')} "
        f"upside={_pct(blend.get('upside'))} (weights DCF 40 / EV-EBITDA 30 / peer multiples 30)"
    )
    if associate and associate.get("markdown"):
        parts.append(
            "Associate forensics (segments/ops/credit/guidance):\n"
            + sanitize_public_markdown((associate.get("markdown") or "")[:5000])
        )
    if web:
        for h in (web.get("hits") or [])[:8]:
            parts.append(f"Web: {h.get('title')} — {(h.get('snippet') or '')[:220]}")
        for p in (web.get("pages") or [])[:3]:
            if p.get("ok"):
                parts.append(f"Page {p.get('title')}: {(p.get('text') or '')[:500]}")
    return "\n".join(parts)


def _rule_memo(
    ticker: str,
    fund: dict[str, Any] | None,
    multiples: dict[str, Any] | None,
    peers: dict[str, Any] | None,
    earnings: dict[str, Any] | None,
    filings_extra: dict[str, Any] | None,
    goal: str = "",
    nlp_business: dict[str, Any] | None = None,
    nlp_1a: dict[str, Any] | None = None,
    nlp_7: dict[str, Any] | None = None,
    valuation: dict[str, Any] | None = None,
    altman: dict[str, Any] | None = None,
    associate: dict[str, Any] | None = None,
    scenario_ranges: dict[str, Any] | None = None,
    spine: str = "memo",
) -> str:
    fund = fund or {}
    snap = fund.get("snapshot") or {}
    cap = fund.get("capital_structure") or {}
    ratios = fund.get("ratios") or {}
    growth = fund.get("growth") or {}
    name = fund.get("company_name") or ticker
    peer_list = ", ".join((peers or {}).get("peers") or []) or "n/a"
    next_e = (earnings or {}).get("next_earnings") or "unconfirmed"
    recent = (filings_extra or {}).get("recent") or []
    nd_ebitda = cap.get("net_debt_to_ebitda")
    funded_nd_eb = cap.get("funded_net_debt_to_ebitda")
    nd_s = f"{float(nd_ebitda):.2f}x" if nd_ebitda is not None else "—"
    fnd_s = f"{float(funded_nd_eb):.2f}x" if funded_nd_eb is not None else "—"
    leases = cap.get("lease_liabilities")
    blend = _blend_target(
        valuation, multiples, scenario_ranges, fund.get("price"), peers=peers, fund=fund
    )
    dcf_base = ((valuation or {}).get("scenarios") or {}).get("base") or {}
    dcf_bear = ((valuation or {}).get("scenarios") or {}).get("bear") or {}
    dcf_bull = ((valuation or {}).get("scenarios") or {}).get("bull") or {}
    mul_base = ((multiples or {}).get("scenarios") or {}).get("base") or {}
    mul_bear = ((multiples or {}).get("scenarios") or {}).get("bear") or {}
    mul_bull = ((multiples or {}).get("scenarios") or {}).get("bull") or {}
    assoc_md = sanitize_public_markdown(((associate or {}).get("markdown") or "").strip())
    heads = REQUIRED_EQUITY_HEADINGS if spine == "equity" else REQUIRED_MEMO_HEADINGS

    cov = cap.get("interest_coverage") or ratios.get("interest_coverage")
    cov_s = f"{float(cov):.1f}x" if cov is not None else "Not disclosed"
    wacc = (valuation or {}).get("wacc_build") or {}
    med = (peers or {}).get("median") or {}
    from src.preprocess import (
        _capm_line,
        _cash_burn_note,
        _dcf_matrix,
        _debt_stack_table,
        _liquidity_runway,
        _peer_comps_data,
        _sensitivity_grid,
        _valuation_summary_table,
        clean_roic,
        extract_segment_names,
        extract_segment_rows,
        format_segment_table,
        sanitize_equity_payload,
    )

    roic_s = clean_roic(ratios.get("roic"))
    op_m = _pct(fund.get("operating_margin") or ratios.get("operating_margin"))
    if blend.get("adaptive"):
        method = (
            "Methodology: Adaptive EV/Sales and asset/run-rate multiples "
            "($0 DCF floor excluded from the 12-month PT)"
        )
        b_up, bu_up, be_up = (
            mul_base.get("upside_vs_price"),
            mul_bull.get("upside_vs_price"),
            mul_bear.get("upside_vs_price"),
        )
    else:
        method = (
            "Methodology: Blended weighting of DCF, Multiple Comps, and Asset/Run-Rate Multiples"
        )
        b_up, bu_up, be_up = (
            dcf_base.get("upside_vs_price"),
            dcf_bull.get("upside_vs_price"),
            dcf_bear.get("upside_vs_price"),
        )

    rec_lines = [
        f"**Recommendation**: {blend['rating']}",
        f"**12-Month Target Price**: {_price(blend.get('blended'))} ({method})",
        f"**Target Price Spread**: Base {_pct(b_up)}, "
        f"Bull {_pct(bu_up)}, Bear {_pct(be_up)} "
        f"vs. Spot ({_price(fund.get('price'))})",
    ]
    seg_src = " ".join(
        [
            ((nlp_business or {}).get("markdown") or ""),
            ((nlp_7 or {}).get("markdown") or ""),
            assoc_md,
        ]
    )
    seg_rows = extract_segment_rows(seg_src) or extract_segment_names(seg_src)
    seg_md = format_segment_table(seg_rows, op_m)

    lines = [
        heads[0],
        "",
    ]
    if spine == "equity":
        lines += [
            _valuation_summary_table(fund, valuation, blend, multiples),
            "",
        ]
    lines += [
        *rec_lines,
        "",
        f"- **Pillar 1 — cash generation:** revenue {_money(fund.get('revenue'))}, "
        f"FCF {_money(fund.get('free_cash_flow'))}, FCF yield {_pct(ratios.get('fcf_yield'))}, "
        f"ROIC {roic_s}.",
        f"- **Pillar 2 — leverage mix:** funded ND {_money(cap.get('funded_net_debt'))} ({fnd_s} EBITDA) vs "
        f"reported ND {_money(cap.get('net_debt'))} ({nd_s}) with leases {_money(leases)}.",
        f"- **Pillar 3 — operating trajectory:** Rev YoY {_pct(growth.get('latest_revenue_yoy'))}, "
        f"op. margin {op_m}.",
        "",
        heads[1],
        "",
        f"- **Street Consensus View:** rec={snap.get('recommendation') or '—'}, "
        f"mean target={_price(snap.get('target_mean_price'))}. Sparse targets are not a full Street model.",
        "- **Variant Thesis:** (1) funded-vs-lease split can re-rate equity if the market capitalizes ASC 842 as funded debt; "
        "(2) UFCF DCF vs levered FCF; (3) peer-median EV/EBITDA vs the name's print.",
        "- **The Inflection Trigger:** funded ND/EBITDA path and whether FCF covers capex plus funded-debt service.",
        "",
        heads[2],
        "",
        seg_md,
        "",
    ]
    if assoc_md:
        lines.append(assoc_md)
        lines.append("")
    else:
        biz = sanitize_public_markdown(((nlp_business or {}).get("markdown") or "").strip())
        mda = sanitize_public_markdown(((nlp_7 or {}).get("markdown") or "").strip())
        if biz and "No text" not in biz:
            lines.append(re.sub(r"^###\s+[^\n]+\n+", "", biz, count=1, flags=re.I).strip())
            lines.append("")
        if mda and "No text" not in mda:
            lines.append(re.sub(r"^###\s+[^\n]+\n+", "", mda, count=1, flags=re.I).strip())
            lines.append("")
        if (not biz or "No text" in biz) and (not mda or "No text" in mda):
            lines.append(
                "- Segment revenue/margin mix not disclosed in structured data. "
                "Company-level operating margin "
                f"{_pct(fund.get('operating_margin') or ratios.get('operating_margin'))}; "
                "price/volume/mix bridge not available without MD&A extract."
            )
            lines.append("")
    lines += [
        f"- **Margin mechanics / channel mix:** Not disclosed in structured feed unless MD&A extract below states it. "
        f"Company-level ROIC {roic_s}.",
        "",
        heads[3],
        "",
    ]
    if spine == "equity":
        lines.append(_debt_stack_table(fund))
        lines.append("")
    lines += [
        f"- Cash & Equivalents: {_money(cap.get('cash'))}",
        f"- Funded Financial Debt (senior notes / credit facilities): {_money(cap.get('funded_debt'))}",
        f"- ASC 842 Lease Liabilities: {_money(leases)}",
        f"- Net Debt / EBITDA (Reported vs Funded): {nd_s} vs {fnd_s}",
        f"- Interest coverage (EBIT / interest): {cov_s}",
        f"- Liquidity runway: {_liquidity_runway(fund)}",
        f"- Cash-burn / adaptive note: {_cash_burn_note(fund, valuation)}",
        "- Debt maturity wall (1–5 years): Not disclosed in structured feed.",
        f"- Dividend yield: {_pct(ratios.get('dividend_yield'))}; buybacks: Not disclosed.",
    ]
    if altman and (altman.get("ok") or altman.get("z") is not None):
        lines.append(
            f"- Altman Z: {altman.get('z')} ({altman.get('zone')}; {altman.get('primary_model')}). "
            f"{altman.get('medium_term_read') or ''}".strip()
        )
    else:
        lines.append("- Altman Z: not computed this pass.")
    lines += ["", heads[4], ""]
    if spine == "equity":
        lines.append(f"- **Cost of capital:** {_capm_line(valuation)}")
    elif wacc:
        lines.append(
            f"- **WACC:** Rf {_pct(wacc.get('rf'))}, beta {wacc.get('beta')}, ERP {_pct(wacc.get('erp'))} "
            f"→ r_e {_pct(wacc.get('cost_of_equity'))}; r_d {_pct(wacc.get('pre_tax_cost_of_debt'))} "
            f"after-tax {_pct(wacc.get('after_tax_cost_of_debt'))}; E/V {_pct(wacc.get('equity_weight'))} "
            f"D/V {_pct(wacc.get('debt_weight'))} → WACC {_pct(wacc.get('wacc'))}."
        )
    basis = (valuation or {}).get("net_debt_basis") or "reported"
    br = dcf_base.get("bridge") or {}
    if br:
        lines.append(
            f"- **EV → equity (base):** PV UFCF {_money(br.get('pv_explicit_ufcf'))} + PV TV "
            f"{_money(br.get('pv_terminal_value'))} = EV {_money(br.get('enterprise_value'))}; "
            f"less {basis} ND {_money(br.get('less_net_debt'))} → raw equity "
            f"{_money(br.get('equity_value_raw'))} → published {_money(br.get('equity_value_published'))}"
            + (" (option floor $0.00/sh)" if br.get("option_floor_applied") else "")
            + f" / {_price(br.get('share_price'))}."
        )
    lines.append("")
    if spine == "equity":
        lines.append(_dcf_matrix(valuation, multiples))
        lines.append("")
    else:
        lines.append("| Scenario | Top-line CAGR | Operating / UFCF Margin | WACC | Terminal g | Exit Multiple | Implied EV | Implied Share Price | Upside/Downside |")
        lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
        for key, sc in (("bear", dcf_bear), ("base", dcf_base), ("bull", dcf_bull)):
            p = sc.get("params") or {}
            up = sc.get("upside_vs_price")
            up_s = f"{float(up) * 100:.0f}%" if up is not None else "—"
            xm = sc.get("implied_exit_multiple")
            xm_s = f"{float(xm):.1f}x" if xm is not None else "—"
            lines.append(
                f"| **{key.title()}** | {_pct(p.get('revenue_growth'))} | {_pct(p.get('fcf_margin'))} | "
                f"{_pct(p.get('wacc'))} | {_pct(p.get('terminal_growth'))} | {xm_s} | "
                f"{_money(sc.get('enterprise_value'))} | {_price(sc.get('share_price'))} | {up_s} |"
            )
    for note in (valuation or {}).get("lease_notes") or []:
        lines.append(f"- {note}")
    if spine == "equity":
        peer_md = sanitize_equity_payload({"PEER_COMPS_DATA": _peer_comps_data(peers)}).get(
            "PEER_COMPS_TABLE"
        ) or ""
        lines += ["", "**Institutional Peer Comps Matrix**", "", peer_md]
        lines += ["", _sensitivity_grid(valuation, multiples)]
    else:
        peer_rows = (peers or {}).get("rows") or []
        lines += [
            "",
            "**Institutional Peer Comps Matrix**",
            "",
            "| Ticker | Company Name | EV / NTM EBITDA | P / NTM EPS | FCF Yield | ND / EBITDA | ROIC |",
            "|---|---|---:|---:|---:|---:|---:|",
        ]
        if peer_rows:
            for r in peer_rows[:8]:
                lines.append(
                    f"| {r.get('ticker')} | {(r.get('name') or '—')[:28]} | "
                    f"{r.get('ev_to_ebitda') if r.get('ev_to_ebitda') is not None else '—'} | "
                    f"{r.get('pe') if r.get('pe') is not None else '—'} | "
                    f"{_pct(r.get('fcf_yield'))} | "
                    f"{r.get('net_debt_to_ebitda') if r.get('net_debt_to_ebitda') is not None else '—'} | "
                    f"{clean_roic(r.get('roic'))} |"
                )
            lines.append(
                f"| **Peer Median** | | {med.get('ev_to_ebitda') if med.get('ev_to_ebitda') is not None else '—'} | "
                f"{med.get('pe') if med.get('pe') is not None else '—'} | {_pct(med.get('fcf_yield'))} | "
                f"{med.get('net_debt_to_ebitda') if med.get('net_debt_to_ebitda') is not None else '—'} | "
                f"{clean_roic(med.get('roic'))} |"
            )
        else:
            lines.append(f"| {ticker} | {name} | — | — | — | — | — |")
            lines.append("| **Peer Median** | | — | — | — | — | — |")
            lines.append(f"_Target peers: {peer_list}._")
        sens = (valuation or {}).get("sensitivity") or []
        if sens:
            lines += [
                "",
                "**3×3 sensitivity (revenue growth ±20% × UFCF/operating margin ±150 bps):**",
                "",
                "| Growth case | Margin case | Share price | Upside vs spot |",
                "|---|---|---:|---:|",
            ]
            for row in sens:
                up = row.get("upside_vs_spot")
                up_s = f"{float(up) * 100:.0f}%" if up is not None else "—"
                lines.append(
                    f"| {row.get('growth_case')} | {row.get('margin_case')} | "
                    f"{_price(row.get('share_price'))} | {up_s} |"
                )
    if spine == "equity":
        cat_header = "| Date / Window | Event / Filing | Expected Focus & Key Metric to Monitor |"
        cat_align = "| :--- | :--- | :--- |"
        kill_h = "**Thesis Falsifiers (Kill Switches)**"
    else:
        cat_header = "| Window | Catalyst | Notes |"
        cat_align = "|---|---|---|"
        kill_h = "### Falsification Triggers (Kill Switches)"
    lines += [
        "",
        heads[5],
        "",
        cat_header,
        cat_align,
        f"| {next_e} | Earnings | Next print from calendar |",
    ]
    for f in recent[:5]:
        if f.get("form") in {"8-K", "10-Q", "10-K"}:
            lines.append(
                f"| {f.get('filing_date')} | {f.get('form')} | {(f.get('description') or '')[:120]} |"
            )
    lines += [
        "",
        f"- Peer tape: {peer_list}.",
        "",
        kill_h,
        "",
    ]
    if spine == "equity":
        lines += [
            f"- *Kill Switch 1 (Liquidity / Cash Burn)*: Cash runway below six months at trailing FCF burn, or a primary raise that dilutes shares >15% without a contracted capacity offset. Current cash {_money(cap.get('cash'))}.",
            "- *Kill Switch 2 (Execution / Contract Failure)*: Contracted pipeline, lease, or MW energization slips more than two quarters vs the last disclosed timetable.",
            f"- *Kill Switch 3 (Unit Cost / Margin Break)*: Company-level operating margin break vs last reported print ({op_m}) without a disclosed price/mix or unit-cost offset.",
            f"- *Credit overlay*: Funded ND/EBITDA sustained above {fnd_s} without EBITDA growth (or >4.0x if funded print was lower).",
        ]
    else:
        lines += [
            "- *Kill Switch 1 (Core Growth Deceleration)*: Segment organic growth turning negative for two consecutive prints without a disclosed one-time mix shift.",
            f"- *Kill Switch 2 (Margin Breakdown)*: Company-level operating margin break vs last reported print ({op_m}) without a disclosed price/mix offset.",
            "- *Kill Switch 3 (Integration / Regulatory Friction)*: Material clinical, regulatory, or integration setback disclosed in 8-K that is not in this extract.",
            f"- *Credit overlay*: Funded ND/EBITDA sustained above {fnd_s} without EBITDA growth (or >4.0x if funded print was lower).",
        ]
    lines += [
        "",
        "_Source limits: yfinance + SEC extracts + public web. Heuristic peers. Local draft — not investment advice._",
        "",
    ]
    return "\n".join(lines)


def _extract_proxy_rows(web: dict[str, Any] | None, ticker: str) -> list[dict[str, str]]:
    """Heuristic proxy tracker rows from web snippets."""
    rows: list[dict[str, str]] = []
    seen: set[str] = set()
    patterns = [
        (r"guidance|outlook|forecast", "Guidance / outlook", "Forward cash/earnings path"),
        (r"debt|refinanc|leverage|maturity|lease", "Leverage / leases / refinancing", "Balance-sheet repair"),
        (r"contract|backlog|customer|hyperscaler|partnership", "Contract / backlog", "Demand durability"),
        (r"capex|buildout|capacity|miles", "Capex / capacity", "Leading indicator of future revenue"),
        (r"margin|ebitda", "Margin / EBITDA", "Mix and operating leverage"),
    ]
    texts: list[tuple[str, str]] = []
    for h in (web or {}).get("hits") or []:
        texts.append((h.get("title") or "", f"{h.get('title') or ''} {h.get('snippet') or ''}"))
    for p in (web or {}).get("pages") or []:
        if p.get("ok"):
            texts.append((p.get("title") or "", (p.get("text") or "")[:800]))

    for title, blob in texts:
        low = blob.lower()
        for pat, proxy, why in patterns:
            if re.search(pat, low) and proxy not in seen:
                seen.add(proxy)
                snippet = re.sub(r"\s+", " ", blob).strip()[:180]
                rows.append(
                    {
                        "proxy": proxy,
                        "why": why,
                        "signal": snippet or title or "See web sources",
                        "source": title or ticker,
                    }
                )
    if not rows:
        rows = [
            {
                "proxy": "Free cash flow",
                "why": "Cash generation vs leverage",
                "signal": "Track quarterly FCF and one-time adjustments in filings",
                "source": "financials",
            },
            {
                "proxy": "Funded net debt / EBITDA",
                "why": "Credit leverage ex-leases",
                "signal": "Watch funded ND vs reported ND and lease liabilities",
                "source": "financials",
            },
        ]
    return rows[:8]


def format_proxy_tracker_markdown(rows: list[dict[str, str]]) -> str:
    def _cell(value: str) -> str:
        return re.sub(r"\s+", " ", (value or "").replace("|", "/")).strip()

    lines = [
        "## Early proxy tracker",
        "",
        "| Proxy | Why it matters | Current signal | Source |",
        "| --- | --- | --- | --- |",
    ]
    for r in rows:
        lines.append(
            "| {proxy} | {why} | {signal} | {source} |".format(
                proxy=_cell(r.get("proxy", "")),
                why=_cell(r.get("why", "")),
                signal=_cell(r.get("signal", "")),
                source=_cell(r.get("source", "")),
            )
        )
    lines.append("")
    lines.append("_Proxies are heuristic extractions from public web/SEC context; verify against primary filings._")
    lines.append("")
    return "\n".join(lines) + "\n"


def format_catalyst_calendar_markdown(
    earnings: dict[str, Any] | None,
    filings_extra: dict[str, Any] | None,
    web: dict[str, Any] | None,
) -> str:
    lines = [
        "## Catalyst calendar",
        "",
        "| Window | Catalyst | Notes |",
        "|---|---|---|",
    ]
    if earnings and earnings.get("next_earnings"):
        lines.append(f"| {earnings['next_earnings']} | Earnings | Next report date from yfinance calendar |")
    for f in (filings_extra or {}).get("recent") or []:
        if f.get("form") in {"8-K", "10-Q", "10-K"}:
            lines.append(
                f"| {f.get('filing_date')} | {f.get('form')} | {(f.get('description') or '')[:120]} |"
            )
    # dated-ish web headlines
    date_re = re.compile(r"\b(20\d{2}[-/]\d{1,2}[-/]\d{1,2}|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+20\d{2})", re.I)
    for h in (web or {}).get("hits") or []:
        title = h.get("title") or ""
        m = date_re.search(f"{title} {h.get('snippet') or ''}")
        if m:
            lines.append(f"| {m.group(0)} | Web event | {title[:140]} |")
    if len(lines) <= 4:
        lines.append("| Near term | Monitor filings & earnings | No dated catalysts extracted |")
    lines.append("")
    return "\n".join(lines) + "\n"


def draft_memo_sections(
    ticker: str,
    *,
    fund: dict[str, Any] | None = None,
    valuation: dict[str, Any] | None = None,
    multiples: dict[str, Any] | None = None,
    peers: dict[str, Any] | None = None,
    web: dict[str, Any] | None = None,
    nlp_business: dict[str, Any] | None = None,
    nlp_1a: dict[str, Any] | None = None,
    nlp_7: dict[str, Any] | None = None,
    earnings: dict[str, Any] | None = None,
    filings_extra: dict[str, Any] | None = None,
    scenario_ranges: dict[str, Any] | None = None,
    altman: dict[str, Any] | None = None,
    associate: dict[str, Any] | None = None,
    sections: dict[str, Any] | None = None,
    goal: str = "",
    llm_provider: str | None = None,
    prompt_id: str = "memo",
) -> dict[str, Any]:
    mode = "rules"
    body = ""
    spine = "equity" if prompt_id == "equity" else "memo"
    provider = llm_provider or current_llm_provider()
    if provider_available(provider):
        try:
            from src.llm_providers import generate
            from src.preprocess import build_engine_inputs, run_single_memo_pipeline

            prompt = run_single_memo_pipeline(
                build_engine_inputs(
                    ticker,
                    fund=fund,
                    sections=sections,
                    web=web,
                    valuation=valuation,
                    multiples=multiples,
                    peers=peers,
                    earnings=earnings,
                    altman=altman,
                    scenario_ranges=scenario_ranges,
                ),
                prompt_id=spine,
            )
            body = sanitize_public_markdown((generate(prompt, provider) or "").strip())
            mode = provider
            if not _headings_ok(body, spine):
                body = ""
        except Exception as exc:  # noqa: BLE001
            logger.warning("%s %s failed: %s", spine, provider, exc)
            body = ""

    if not body:
        body = _rule_memo(
            ticker,
            fund,
            multiples,
            peers,
            earnings,
            filings_extra,
            goal=goal,
            nlp_business=nlp_business,
            nlp_1a=nlp_1a,
            nlp_7=nlp_7,
            valuation=valuation,
            altman=altman,
            associate=associate,
            scenario_ranges=scenario_ranges,
            spine=spine,
        )
        mode = "rules"

    proxy_rows = _extract_proxy_rows(web, ticker)
    # Single-pass memo already contains catalysts (section 6). Do not concatenate
    # extra tracker/calendar templates onto a successful LLM memo.
    if mode == "rules":
        proxy_md = format_proxy_tracker_markdown(proxy_rows)
        calendar_md = format_catalyst_calendar_markdown(earnings, filings_extra, web)
        full = sanitize_public_markdown(body.rstrip() + "\n\n" + proxy_md + calendar_md)
    else:
        full = sanitize_public_markdown(body.rstrip() + "\n")
    return {
        "ticker": ticker.upper(),
        "mode": mode,
        "markdown": full,
        "proxy_rows": proxy_rows,
        "ok": True,
        "prompt_id": spine,
        "rating": _blend_target(
            valuation, multiples, scenario_ranges, (fund or {}).get("price"), peers=peers, fund=fund
        ).get("rating"),
    }


def _replace_section(markdown: str, heading: str, replacement: str) -> str:
    """Replace a ## section through the next ## heading (or EOF)."""
    pattern = re.compile(
        rf"(^{re.escape(heading)}\s*\n)(.*?)(?=^## |\Z)",
        re.M | re.S,
    )
    if not pattern.search(markdown):
        return markdown.rstrip() + "\n\n" + replacement.strip() + "\n"
    return pattern.sub(replacement.rstrip() + "\n\n", markdown, count=1)
