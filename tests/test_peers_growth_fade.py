"""Curated sub-industry peers and DCF growth-fade helpers."""

from __future__ import annotations

from src.peer_lookup import resolve_peer_basket
from src.peers import get_curated_peers, suggest_peers
from src.valuation import calculate_faded_growth_path


def test_curated_peers_match_sub_industry() -> None:
    defaults = ["AAA", "BBB"]
    assert get_curated_peers("Medical Devices", defaults)[0] == "MDT"
    assert "MAS" in get_curated_peers("Building Products & Equipment", defaults)
    assert "FBIN" in get_curated_peers("Building Products", defaults)
    assert "MU" in get_curated_peers("Semiconductors", defaults)
    assert "DDOG" in get_curated_peers("Software—Infrastructure", defaults)
    assert "WDAY" in get_curated_peers("Software - Application", defaults)
    assert "LMT" in get_curated_peers("Aerospace & Defense", defaults)
    assert "VRTX" in get_curated_peers("Biotechnology", defaults)
    assert "LLY" in get_curated_peers("Pharmaceuticals", defaults)
    assert "CAT" in get_curated_peers("Industrial Machinery", defaults)
    assert "ACN" in get_curated_peers("Information Technology Services", defaults)
    assert "MGA" in get_curated_peers("Auto Parts", defaults)
    assert get_curated_peers("Unknown Widgets", defaults) == defaults


def test_resolve_peer_basket_uses_sector_and_industry() -> None:
    defaults = ["AAA"]
    basket = resolve_peer_basket("Technology", "Data Center / Digital Infrastructure", defaults)
    assert "DLR" in basket and "IREN" in basket
    assert resolve_peer_basket("Unknown", "Widgets", defaults) == defaults


def test_suggest_peers_prefers_curated_and_excludes_subject() -> None:
    peers = suggest_peers("BSX", sector="Healthcare", industry="Medical Devices")
    assert "BSX" not in peers
    assert "MDT" in peers
    assert "SYK" in peers


def test_faded_growth_path_caps_and_converges() -> None:
    path = calculate_faded_growth_path(0.20, 0.025, 5)
    assert len(path) == 5
    assert abs(path[0] - 0.15) < 1e-12
    assert abs(path[-1] - 0.025) < 1e-12
    assert path[0] > path[1] > path[-1]


def test_faded_growth_path_preserves_negative_bear() -> None:
    path = calculate_faded_growth_path(-0.10, 0.015, 5)
    assert path[0] == -0.10
    assert path[-1] == 0.015
    assert calculate_faded_growth_path(0.08, 0.025, 1) == [0.08]


def test_valuation_summary_table_has_engine_prices() -> None:
    from src.preprocess import _valuation_summary_table

    table = _valuation_summary_table(
        {"price": 50.0},
        {
            "scenarios": {
                "bear": {"share_price": 35.0, "upside_vs_price": -0.30},
                "base": {
                    "share_price": 60.0,
                    "upside_vs_price": 0.20,
                    "params": {"wacc": 0.085, "terminal_growth": 0.025},
                },
                "bull": {"share_price": 80.0, "upside_vs_price": 0.60},
            }
        },
        {
            "blended": 62.0,
            "upside": 0.24,
            "adaptive": False,
            "method_note": "Triangulation: 40% DCF + 30% Multiples + 30% Comps",
        },
    )
    assert "Current Spot Price" in table
    assert "$50.00" in table
    assert "$60.00" in table
    assert "$62.00" in table
    assert "$35.00 – $80.00" in table
    assert "8.5%" in table
    assert "[X.XX]" not in table


def test_blend_target_skips_zero_dcf_on_cash_burn() -> None:
    from src.memo_engine import _blend_target

    out = _blend_target(
        {"scenarios": {"base": {"share_price": 0.0}}},
        {"scenarios": {"base": {"share_price": 12.0}}, "method": "ev_sales"},
        None,
        10.0,
        peers=None,
        fund={
            "ebitda": -50.0,
            "free_cash_flow": -20.0,
            "revenue": 100.0,
            "shares_outstanding": 10.0,
            "capital_structure": {"funded_net_debt": 0.0},
        },
    )
    assert out["adaptive"] is True
    assert out["dcf"] == 0.0
    assert out["blended"] == 12.0
    assert "$0 DCF" in (out.get("method_note") or "")


def test_peer_comps_table_includes_ev_sales() -> None:
    from src.preprocess import sanitize_equity_payload

    out = sanitize_equity_payload(
        {
            "PEER_COMPS_DATA": [
                {
                    "ticker": "IREN",
                    "name": "Iris Energy",
                    "ev_to_sales": 4.2,
                    "ev_to_ebitda": None,
                    "pe": None,
                    "net_debt_to_ebitda": 0.5,
                    "roic": 0.08,
                }
            ]
        }
    )
    assert "EV / Sales" in out["PEER_COMPS_TABLE"]
    assert "4.2x" in out["PEER_COMPS_TABLE"]


def test_terminal_value_pv_capped_at_75pct_of_ev() -> None:
    from src.valuation import ScenarioParams, _project_scenario

    sc = _project_scenario(
        1_000.0,
        0.0,
        10.0,
        ScenarioParams(
            label="base",
            revenue_growth=0.15,
            fcf_margin=0.20,
            wacc=0.08,
            terminal_growth=0.04,
        ),
        50.0,
    )
    share = sc.get("tv_share_of_ev")
    assert share is not None
    assert share <= 0.75 + 1e-9
    ev = float(sc["enterprise_value"])
    pv_tv = float(sc["pv_terminal_value"])
    assert pv_tv / ev <= 0.75 + 1e-9
