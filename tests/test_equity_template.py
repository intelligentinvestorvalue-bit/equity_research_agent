"""Equity-analyst MD note template is distinct from the memo spine."""

from __future__ import annotations

from src.memo_engine import REQUIRED_EQUITY_HEADINGS, _headings_ok, _rule_memo
from src.plan_templates import PACK_TEMPLATE_IDS, sections_for_template
from src.preprocess import run_single_memo_pipeline
from src.report_tabs import split_report_sections


def test_pack_includes_equity_first() -> None:
    assert PACK_TEMPLATE_IDS[0] == "equity"
    assert "memo" in PACK_TEMPLATE_IDS


def test_equity_sections_retitle_memo_slot() -> None:
    secs = sections_for_template("equity", "FBIN")
    memo = next(s for s in secs if s.id == "memo")
    assert "equity-analyst" in memo.title.lower() or "MD" in memo.title
    assert "draft_memo_sections" in memo.tools


def test_rule_memo_equity_spine_has_md_headings_and_tables() -> None:
    body = _rule_memo(
        "FBIN",
        {
            "company_name": "Fortune Brands",
            "price": 70.0,
            "revenue": 4.6e9,
            "free_cash_flow": 5e8,
            "operating_margin": 0.15,
                "ratios": {"fcf_yield": 0.06, "roic": 215.0, "operating_margin": 0.15},
            "growth": {"latest_revenue_yoy": 0.04},
            "capital_structure": {
                "cash": 4e8,
                "funded_debt": 2.2e9,
                "lease_liabilities": 3e8,
                "net_debt": 2.1e9,
                "funded_net_debt": 1.8e9,
                "net_debt_to_ebitda": 2.4,
                "funded_net_debt_to_ebitda": 2.0,
            },
        },
        None,
        None,
        None,
        None,
        nlp_business={"markdown": "Our reportable segments are Cabinets and Plumbing."},
        spine="equity",
    )
    for h in REQUIRED_EQUITY_HEADINGS:
        assert h in body
    assert _headings_ok(body, "equity")
    assert "Valuation Summary Table" in body
    assert "Credit Durability" in body
    assert "Falsification Criteria" in body
    assert "Reportable Segment" in body
    assert "Secular / Industry Growth Driver" in body
    assert "Cabinets" in body
    assert "Valuation Metric" in body
    assert "12-Month Target Price" in body
    assert "Blended weighting of DCF" in body or "Triangulation" in body
    assert "See SEC extract" not in body
    assert "Capital Structure Element" in body
    assert "N/M (Capital Base Distortion)" in body
    assert "{{" not in body
    tabs = split_report_sections(body)
    labels = {t["id"] for t in tabs}
    assert "exec" in labels
    assert "credit" in labels
    assert "valuation" in labels or "dcf" in {t["id"] for t in tabs}


def test_equity_prompt_pipeline_fills_tables() -> None:
    prompt = run_single_memo_pipeline(
        {
            "COMPANY_NAME": "Fortune Brands",
            "TICKER": "FBIN",
            "SECTOR_INDUSTRY": "Industrials / Building Products",
            "CURRENT_PRICE": "$70.00",
            "SHARES_OUTSTANDING": "120,000,000",
            "CASH_AMOUNT": "$400.00M",
            "FUNDED_DEBT_AMOUNT": "$2.20B",
            "LEASE_LIABILITIES": "$300.00M",
            "REPORTED_NET_DEBT": "$2.10B",
            "REPORTED_ND_EBITDA": "2.4x",
            "FUNDED_NET_DEBT": "$1.80B",
            "FUNDED_ND_EBITDA": "2.0x",
            "DEBT_STACK_TABLE": "| Capital Structure Element | Amount |\n| Cash | $400M |",
            "FINANCIAL_HISTORICALS": "Revenue $4.6B",
            "CAPITAL_STRUCTURE": "Funded debt $2.2B",
            "STREET_CONSENSUS": "Hold",
            "SEC_FILINGS_EXTRACT": "Cabinets and plumbing.",
            "TRANSCRIPTS_SUMMARY": "Guidance raised.",
            "PEER_GROUP": "MAS, AOS",
            "ENGINE_VALUATION": "DCF base $80",
            "ENGINE_RATING_HINT": "NEUTRAL",
            "CAPM_WACC_LINE": "WACC 8.5%",
            "DCF_MATRIX": "| Metric | Bear | Base | Bull |\n| Target Share Price | $50 | $80 | $110 |",
            "SENSITIVITY_GRID": "| Growth | Margin |",
            "ALTMAN_Z_SCORE": "3.10",
            "ALTMAN_Z_ZONE": "Safe",
            "BASE_UPSIDE": "14.3%",
            "BULL_UPSIDE": "57.1%",
            "BEAR_UPSIDE": "-28.6%",
            "SEC_SEGMENTS_RAW": "Cabinets 40% of sales. Plumbing 60%.",
            "SEC_DEBT_RAW": "Senior notes $500M mature 2029.",
            "SEC_RISKS_RAW": "Tariff exposure on imports.",
            "ROIC": 215.0,
        },
        prompt_id="equity",
    )
    assert "{{" not in prompt
    assert "## 1. Executive Summary & Valuation Summary Table" in prompt
    assert "## 4. Balance Sheet, Credit Durability & Capital Allocation" in prompt
    assert "N/M (Capital Base Distortion)" in prompt
    assert "Cabinets 40%" in prompt
    assert "Senior notes" in prompt
    assert "$80" in prompt
    assert "2.4x" in prompt
    assert "{{DCF_MATRIX}}" not in prompt
    assert "{{DEBT_STACK_TABLE}}" not in prompt
    assert "ADAPTIVE VALUATION" in prompt
    assert "STRICT SEGMENT PARSING" in prompt
    assert "75%" in prompt
    assert "PEER_GROUP" not in prompt or "MAS, AOS" in prompt
    assert "Reportable Segment" in prompt
    assert "Secular / Industry Growth Driver" in prompt
    assert "EV/Sales" in prompt
    assert "{{SEGMENT_TABLE}}" not in prompt
    assert "{{VALUATION_SUMMARY_TABLE}}" not in prompt
    assert "{{CASH_BURN_NOTE}}" not in prompt
    assert "{{LIQUIDITY_RUNWAY}}" not in prompt
