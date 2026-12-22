"""Tests for SEC cleaning and single-pass master prompt fill."""

from __future__ import annotations

from src.preprocess import run_single_memo_pipeline
from src.sec_clean import clean_sec_text


def test_clean_sec_text_strips_safe_harbor_and_hyphens() -> None:
    raw = """
Item 1. Business
We operate top te --- e centers nationwide.
Forward-looking statements include risks that may cause actual results to differ
materially from those expressed. See our Safe Harbor.

Item 7. MD&A
Sales were strong in the top-
line segment.

Table of Contents
Table of Contents
"""
    out = clean_sec_text(raw)
    assert "forward-looking statements include" not in out.lower()
    assert "tecenters" in out.replace(" ", "") or "tee centers" in out or "te e centers" not in out
    assert "top te --- e" not in out
    assert "topline" in out.replace(" ", "").lower() or "top-line" not in out
    assert "table of contents" not in out.lower()
    assert "Item 7" in out or "MD&A" in out


def test_run_single_memo_pipeline_fills_placeholders_and_defaults_peers() -> None:
    prompt = run_single_memo_pipeline(
        {
            "COMPANY_NAME": "Acme",
            "TICKER": "ACME",
            "SECTOR_INDUSTRY": "Industrials / Building Products",
            "CURRENT_PRICE": "$10.00",
            "SHARES_OUTSTANDING": "1000000",
            "FINANCIAL_HISTORICALS": "Revenue $1B",
            "CAPITAL_STRUCTURE": "Funded debt $100M",
            "STREET_CONSENSUS": "Hold",
            "SEC_FILINGS_EXTRACT": "Forward-looking statements include blah.\n\nWe sell faucets.",
            "TRANSCRIPTS_SUMMARY": "Guidance raised.",
            "PEER_GROUP": "[]",
            "ENGINE_VALUATION": "DCF base $12",
            "ENGINE_RATING_HINT": "NEUTRAL",
        }
    )
    assert "{{" not in prompt
    assert "Acme" in prompt
    assert "MAS" in prompt and "AOS" in prompt
    assert "forward-looking statements include" not in prompt.lower()
    assert "We sell faucets." in prompt
    assert "## 1. Executive Summary" in prompt
    assert "Faded UFCF DCF" in prompt or "40% UFCF DCF" in prompt
    assert "Falsif" in prompt or "kill switch" in prompt.lower()


def test_sanitize_equity_payload_formats_comps_and_routes_sec() -> None:
    from src.preprocess import sanitize_equity_payload, run_single_memo_pipeline

    out = sanitize_equity_payload(
        {
            "PEER_COMPS_DATA": [
                {
                    "ticker": "MAS",
                    "name": "Masco",
                    "ev_to_ebitda": 12.34,
                    "pe": 18.2,
                    "fcf_yield": 0.045,
                    "net_debt_to_ebitda": 1.6,
                    "roic": 0.22,
                },
                {
                    "TICKER": "ACME",
                    "COMPANY": "Acme",
                    "EV_EBITDA": 11.0,
                    "P_E": 20.0,
                    "FCF_YIELD": 4.0,
                    "ND_EBITDA": 2.1,
                    "ROIC": 215.0,
                },
            ],
            "SEC_SEGMENTS_RAW": "Item 1. Cabinets and plumbing. Cautionary statement regarding forward-looking results.\n\nMix is 60% R&R.",
            "SEC_DEBT_RAW": "Item 7. Senior notes mature in 2029. top te --- e facility.",
            "SEC_RISKS_RAW": "",
            "ROIC": 0.18,
        }
    )
    mas = out["PEER_COMPS_DATA"][0]
    acme = out["PEER_COMPS_DATA"][1]
    assert mas["EV_EBITDA"] == "12.3x"
    assert mas["FCF_YIELD"] == "4.5%"
    assert mas["ROIC"] == "22.0%"
    assert acme["FCF_YIELD"] == "4.0%"
    assert "Distortion" in acme["ROIC"]
    assert "Cabinets" in out["SEC_SEGMENTS_CLEAN"]
    assert "forward-looking" not in out["SEC_SEGMENTS_CLEAN"].lower()
    assert "tefacility" in out["SEC_DEBT_CLEAN"].replace(" ", "") or "tee facility" in out["SEC_DEBT_CLEAN"]
    assert out["SEC_RISKS_CLEAN"] == "Data not available in filing extracts."
    assert out["ROIC"] == "18.0%"

    prompt = run_single_memo_pipeline(
        {
            "COMPANY_NAME": "Acme",
            "TICKER": "ACME",
            "SECTOR_INDUSTRY": "Industrials / Building Products",
            "CURRENT_PRICE": "$10.00",
            "SHARES_OUTSTANDING": "1000000",
            "FINANCIAL_HISTORICALS": "Revenue $1B",
            "CAPITAL_STRUCTURE": "Funded debt $100M",
            "STREET_CONSENSUS": "Hold",
            "SEC_FILINGS_EXTRACT": "We sell faucets.",
            "TRANSCRIPTS_SUMMARY": "Guidance raised.",
            "PEER_GROUP": "MAS, AOS",
            "ENGINE_VALUATION": "DCF base $12",
            "ENGINE_RATING_HINT": "NEUTRAL",
            "PEER_COMPS_DATA": [
                {"ticker": "MAS", "name": "Masco", "ev_to_ebitda": 12.3, "pe": 18, "fcf_yield": 0.04, "roic": 0.2}
            ],
            "SEC_SEGMENTS_RAW": "Cabinets 40% of sales.",
            "SEC_DEBT_RAW": "Senior notes $500M.",
            "SEC_RISKS_RAW": "Tariff exposure on imports.",
        }
    )
    assert "12.3x" in prompt
    assert "Cabinets 40%" in prompt
    assert "Senior notes" in prompt
    assert "Tariff exposure" in prompt
    assert "{{SEC_SEGMENTS_CLEAN}}" not in prompt
    assert "{{PEER_COMPS_TABLE}}" not in prompt


def test_extract_segments_and_clean_debt_routing() -> None:
    from src.preprocess import (
        clean_debt_block,
        extract_segment_names,
        extract_segment_rows,
        format_segment_table,
    )

    names = extract_segment_names(
        "Our reportable segments are MedSurg and Cardiovascular. The MedSurg segment includes endoscopy."
    )
    assert "MedSurg" in names
    assert "Cardiovascular" in names
    table = format_segment_table(names, "16.0%")
    assert "MedSurg" in table
    assert "Cardiovascular" in table
    assert "See SEC extract" not in table
    assert "Reportable Segment" in table
    assert "—" not in table

    text = (
        "The MedSurg segment accounted for 55% of net sales with operating margin of 18.2%. "
        "Cardiovascular represented 45% of revenue. Cabinets 40% of sales."
    )
    rows = extract_segment_rows(text)
    med = next((r for r in rows if "MedSurg" in r.get("name", "")), None)
    assert med is not None
    assert med.get("share") == "55.0%"
    assert med.get("margin") == "18.2%"
    assert any(r.get("share") == "40.0%" and "Cabinets" in r.get("name", "") for r in rows)
    parsed = format_segment_table(rows, "16.0%")
    assert "55.0%" in parsed
    assert "18.2%" in parsed

    debt = clean_debt_block(
        "Senior notes 4.50% due 2029 and a revolving credit facility.\n\n"
        "OECD Pillar Two global minimum tax updates may change cash taxes.\n\n"
        "We completed a tuck-in acquisition of a regional distributor last year."
    )
    assert "Senior notes" in debt
    assert "OECD" not in debt
    assert "tuck-in" not in debt.lower()
