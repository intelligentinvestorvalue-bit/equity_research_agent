"""Valuation assumptions + simple 3-scenario FCF DCF."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


def _clamp(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))


def calculate_faded_growth_path(
    initial_growth: float,
    terminal_g: float = 0.025,
    years: int = 5,
) -> list[float]:
    """
    Fade top-line growth toward long-term GDP / terminal growth instead of
    projecting high historical growth flat for the explicit period.

    Year-1 growth is capped at 15% when the seed is positive (large-cap maturity).
    Non-positive seeds keep the stated rate and still fade toward terminal g
    so a bear decline is not rewritten as +2%.
    """
    years = max(int(years or 1), 1)
    if initial_growth > 0:
        start_g = min(float(initial_growth), 0.15)
    else:
        start_g = float(initial_growth)
    if years == 1:
        return [start_g]
    return [start_g - (start_g - terminal_g) * (i / (years - 1)) for i in range(years)]


def _f(val: Any) -> float | None:
    if val is None:
        return None
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


class ScenarioParams(BaseModel):
    """Per-scenario forecast inputs (rates as decimals, e.g. 0.08 = 8%)."""

    label: str
    revenue_growth: float = 0.08
    fcf_margin: float = 0.05
    wacc: float = 0.10
    terminal_growth: float = 0.025
    explicit_years: int = Field(default=5, ge=1, le=15)


class ValuationAssumptions(BaseModel):
    """Editable assumption pack for collaborative planning + DCF."""

    method: str = "revenue_fcf_dcf"
    explicit_years: int = Field(default=5, ge=1, le=15)
    base: ScenarioParams = Field(
        default_factory=lambda: ScenarioParams(label="base", revenue_growth=0.08, fcf_margin=0.05, wacc=0.10, terminal_growth=0.025)
    )
    bull: ScenarioParams = Field(
        default_factory=lambda: ScenarioParams(label="bull", revenue_growth=0.15, fcf_margin=0.08, wacc=0.09, terminal_growth=0.03)
    )
    bear: ScenarioParams = Field(
        default_factory=lambda: ScenarioParams(label="bear", revenue_growth=0.02, fcf_margin=0.02, wacc=0.12, terminal_growth=0.015)
    )
    notes: list[str] = Field(default_factory=list)
    # Optional anchors filled from fundamentals at run time (or left for UI display)
    seed_revenue: float | None = None
    seed_fcf: float | None = None
    seed_shares: float | None = None
    seed_net_debt: float | None = None
    user_edited: bool = False


def default_assumptions() -> ValuationAssumptions:
    return ValuationAssumptions()


def assumptions_from_fundamentals(fund: dict[str, Any]) -> ValuationAssumptions:
    """Derive base/bull/bear heuristics from richer fundamentals."""
    notes: list[str] = []
    revenue = _f(fund.get("revenue"))
    fcf = _f(fund.get("free_cash_flow"))
    shares = _f(fund.get("shares_outstanding"))
    raw = fund.get("raw_inputs") or {}
    cap = fund.get("capital_structure") or {}
    cash = _f(raw.get("cash")) or 0.0
    use_funded = bool(
        raw.get("use_funded_net_debt_for_dcf") or cap.get("use_funded_net_debt_for_dcf")
    )
    funded_nd = _f(raw.get("funded_net_debt"))
    if funded_nd is None and _f(raw.get("funded_debt")) is not None:
        funded_nd = (_f(raw.get("funded_debt")) or 0.0) - cash
    reported_nd = _f(raw.get("net_debt"))
    if reported_nd is None:
        reported_nd = (_f(raw.get("total_debt")) or 0.0) - cash

    if use_funded and funded_nd is not None:
        net_debt = funded_nd
        notes.append(
            "Retail/lease-heavy issuer: DCF equity bridge uses Funded Net Debt "
            "(bonds + bank debt − cash), excluding ASC 842 / capital lease liabilities."
        )
        leases = _f(raw.get("lease_liabilities")) or _f(cap.get("lease_liabilities"))
        nd_eb = _f(cap.get("net_debt_to_ebitda"))
        if leases and nd_eb is not None and nd_eb > 4.0:
            notes.append(
                f"Reported net debt / EBITDA is {nd_eb:.1f}x with lease liabilities "
                f"of roughly {_fmt_money(leases)}; raw totals reflect a non-adjusted lease debt overhang."
            )
    else:
        net_debt = reported_nd if reported_nd is not None else 0.0

    growth = fund.get("growth") or {}
    hist_g = _f(growth.get("latest_revenue_yoy"))
    if hist_g is None:
        hist_g = _f(growth.get("revenue_cagr"))
    if hist_g is None:
        hist_g = 0.08
        notes.append("No revenue growth history; defaulted base growth to 8%.")
    else:
        notes.append(f"Base revenue growth seeded from historical rate ({hist_g * 100:.1f}%).")
    notes.append(
        "Explicit-period revenue growth fades linearly toward terminal g "
        "(year-1 positive growth capped at 15% to avoid terminal over-inflation)."
    )

    if hist_g < 0:
        notes.append(
            f"Recent revenue declined ({hist_g * 100:.1f}% YoY); "
            "base/bull use normalized mid-cycle growth instead of extrapolating the decline."
        )
        base_g = 0.06
        bull_g = 0.15
        bear_g = _clamp(hist_g, -0.25, 0.0)
    else:
        base_g = _clamp(hist_g, -0.15, 0.35)
        bull_g = _clamp(base_g + 0.07, -0.05, 0.45)
        bear_g = _clamp(base_g - 0.07, -0.25, 0.25)

    op_margin = _f(fund.get("operating_margin"))
    ufcf, da, nopat = _implied_ufcf(fund)
    if ufcf is not None and revenue not in (None, 0) and ufcf > 0:
        fcf_m = ufcf / revenue
        notes.append(
            "UFCF margin seeded from NOPAT + D&A − Capex (ΔNWC not observed → treated as 0). "
            f"NOPAT {_fmt_money(nopat)}, D&A {_fmt_money(da)}, implied UFCF {_fmt_money(ufcf)}."
        )
        if fcf is not None:
            notes.append(
                f"Reported FCF (OCF − |capex|) is {_fmt_money(fcf)}; DCF projects unlevered FCF, not levered FCF."
            )
    elif revenue and revenue != 0 and fcf is not None:
        fcf_m = fcf / revenue
        notes.append(
            "UFCF margin approximated from reported FCF / revenue (OCF − |capex|); "
            "interest in OCF means this is a levered-FCF proxy."
        )
    elif op_margin is not None:
        fcf_m = op_margin * 0.6
        notes.append("FCF margin approximated from operating margin (NOPAT/Capex path unavailable).")
    else:
        fcf_m = 0.05
        notes.append("No FCF/revenue; defaulted UFCF margin to 5%.")

    # Negative FCF margins are common for developers/miners — normalize for going-concern DCF
    if fcf_m < 0:
        notes.append(
            f"Latest FCF margin was {fcf_m * 100:.1f}%; "
            "scenarios use normalized positive margins for a going-concern DCF."
        )
        base_m, bull_m, bear_m = 0.03, 0.08, 0.01
    else:
        base_m = _clamp(fcf_m, 0.01, 0.25)
        bull_m = _clamp(base_m + 0.03, 0.02, 0.30)
        bear_m = _clamp(base_m - 0.02, 0.005, 0.20)

    if not revenue or revenue <= 0:
        notes.append("Missing/invalid revenue — DCF may be unreliable.")
    if not shares or shares <= 0:
        notes.append("Missing shares outstanding — cannot compute per-share value.")

    wacc_pack = build_wacc(fund)
    notes.extend(wacc_pack.get("notes") or [])
    base_w = _clamp(float(wacc_pack["wacc"]), 0.06, 0.16)

    return ValuationAssumptions(
        seed_revenue=revenue,
        seed_fcf=fcf,
        seed_shares=shares,
        seed_net_debt=net_debt,
        base=ScenarioParams(label="base", revenue_growth=base_g, fcf_margin=base_m, wacc=base_w, terminal_growth=0.025),
        bull=ScenarioParams(label="bull", revenue_growth=bull_g, fcf_margin=bull_m, wacc=_clamp(base_w - 0.010, 0.055, 0.14), terminal_growth=0.03),
        bear=ScenarioParams(label="bear", revenue_growth=bear_g, fcf_margin=bear_m, wacc=_clamp(base_w + 0.020, 0.07, 0.18), terminal_growth=0.015),
        notes=notes,
        user_edited=False,
    )


def merge_assumptions(
    fund: dict[str, Any],
    overrides: ValuationAssumptions | dict[str, Any] | None,
) -> ValuationAssumptions:
    """Auto-seed from fundamentals; keep user-edited scenario rates when provided."""
    auto = assumptions_from_fundamentals(fund)
    if not overrides:
        return auto
    if isinstance(overrides, dict):
        overrides = ValuationAssumptions.model_validate(overrides)

    # Always refresh seed anchors from live fundamentals
    merged = overrides.model_copy(deep=True)
    merged.seed_revenue = auto.seed_revenue
    merged.seed_fcf = auto.seed_fcf
    merged.seed_shares = auto.seed_shares
    merged.seed_net_debt = auto.seed_net_debt

    if not overrides.user_edited:
        # Plan still has generic defaults — prefer auto-seeded scenarios
        merged.base = auto.base
        merged.bull = auto.bull
        merged.bear = auto.bear
        merged.notes = auto.notes
    else:
        merged.notes = list(dict.fromkeys([*(auto.notes or []), *(overrides.notes or [])]))

    years = overrides.explicit_years or auto.explicit_years
    merged.explicit_years = years
    for sc in (merged.base, merged.bull, merged.bear):
        sc.explicit_years = years
    return merged


def build_wacc(fund: dict[str, Any]) -> dict[str, Any]:
    """CAPM + after-tax cost of debt. Heuristic Rf/ERP are documented, not live Treasury prints."""
    snap = fund.get("snapshot") or {}
    cap = fund.get("capital_structure") or {}
    ratios = fund.get("ratios") or {}
    rf = 0.0425
    erp = 0.050
    beta = _f(snap.get("beta")) or 1.0
    r_e = rf + beta * erp
    tax = _f(cap.get("effective_tax_rate")) or _f(ratios.get("effective_tax_rate")) or 0.21
    tax = _clamp(tax, 0.0, 0.40)
    funded = _f(cap.get("funded_debt"))
    if funded is None:
        funded = _f(cap.get("total_debt")) or 0.0
    interest = _f(cap.get("interest_expense"))
    r_d = (interest / funded) if funded and interest else 0.055
    r_d = _clamp(r_d, 0.015, 0.14)
    r_d_after = r_d * (1.0 - tax)
    equity_v = _f(fund.get("market_cap")) or 0.0
    if equity_v <= 0:
        px = _f(fund.get("price"))
        sh = _f(fund.get("shares_outstanding"))
        if px and sh:
            equity_v = px * sh
    debt_v = max(0.0, funded)
    total_v = equity_v + debt_v
    e_w = (equity_v / total_v) if total_v else 1.0
    d_w = (debt_v / total_v) if total_v else 0.0
    raw_wacc = e_w * r_e + d_w * r_d_after
    wacc = _clamp(raw_wacc, 0.06, 0.16)
    notes = [
        f"Rf {rf:.2%} (10y heuristic) + beta {beta:.2f} × ERP {erp:.1%} → r_e {r_e:.2%}.",
        f"r_d {r_d:.2%} pretax, tax {tax:.1%} → after-tax {r_d_after:.2%}.",
        f"Weights E/V {e_w:.1%} / D/V {d_w:.1%} → WACC {raw_wacc:.2%}.",
    ]
    if abs(wacc - raw_wacc) > 0.002:
        notes.append(f"DCF uses clamped WACC {wacc:.2%} (raw {raw_wacc:.2%}) for terminal-value stability.")
    return {
        "rf": rf,
        "erp": erp,
        "beta": beta,
        "cost_of_equity": r_e,
        "pre_tax_cost_of_debt": r_d,
        "effective_tax_rate": tax,
        "after_tax_cost_of_debt": r_d_after,
        "equity_weight": e_w,
        "debt_weight": d_w,
        "wacc": wacc,
        "wacc_raw": raw_wacc,
        "notes": notes,
    }


def _implied_ufcf(fund: dict[str, Any]) -> tuple[float | None, float | None, float | None]:
    """UFCF ≈ NOPAT + D&A − Capex − ΔNWC (ΔNWC = 0 when not observed)."""
    raw = fund.get("raw_inputs") or {}
    ebit = _f(raw.get("ebit")) or _f(fund.get("operating_income"))
    ebitda = _f(fund.get("ebitda")) or _f(raw.get("ebitda"))
    capex = _f(raw.get("capex"))
    tax = 0.21
    da = None
    if ebitda is not None and ebit is not None:
        da = max(0.0, ebitda - ebit)
    nopat = (ebit * (1.0 - tax)) if ebit is not None else None
    ufcf = None
    if nopat is not None:
        ufcf = nopat + (da or 0.0) - abs(capex or 0.0)
    return ufcf, da, nopat


def _equity_option_floor(
    enterprise_value: float,
    net_debt: float,
    shares: float,
    label: str,
) -> tuple[float, float, list[str], list[str]]:
    """
    Never publish an uninterpreted negative share price.
    If EV − net debt < 0, equity is an option on residual value (floor $0) and
    the model reports implied debt recovery (EV / net debt).
    """
    equity_raw = enterprise_value - net_debt
    warnings: list[str] = []
    flags: list[str] = []
    if shares and equity_raw >= 0:
        return equity_raw, equity_raw / shares, warnings, flags
    if not shares:
        return equity_raw, 0.0, warnings, flags
    flags.append("equity_option_floor")
    recovery = (enterprise_value / net_debt) if net_debt not in (0, None) and net_debt > 0 else None
    rec_s = f"{recovery * 100:.0f}%" if recovery is not None else "n/a"
    warnings.append(
        f"**Equity option floor ({label}):** unlevered DCF enterprise value "
        f"({_fmt_money(enterprise_value)}) does not cover net debt ({_fmt_money(net_debt)}); "
        f"implied debt recovery ≈ {rec_s} of par. Residual equity is impaired — "
        f"published share price is **$0.00** (call-option floor), not a negative print."
    )
    return equity_raw, 0.0, warnings, flags


def _project_scenario(
    revenue0: float,
    net_debt: float,
    shares: float,
    params: ScenarioParams,
    price: float | None,
) -> dict[str, Any]:
    wacc = params.wacc
    g_t = params.terminal_growth
    warnings: list[str] = []
    if wacc <= g_t:
        warnings.append(f"{params.label}: WACC ({wacc:.1%}) <= terminal growth ({g_t:.1%}); capped terminal growth.")
        g_t = wacc - 0.005

    years = params.explicit_years
    growth_path = calculate_faded_growth_path(params.revenue_growth, g_t, years)
    cashflows: list[dict[str, Any]] = []
    rev = revenue0
    pv_fcf = 0.0
    fcf_n = 0.0
    for t in range(1, years + 1):
        g = growth_path[t - 1]
        rev = rev * (1.0 + g)
        fcf = rev * params.fcf_margin
        disc = (1.0 + wacc) ** t
        pv = fcf / disc
        pv_fcf += pv
        fcf_n = fcf
        cashflows.append({"year": t, "revenue": rev, "fcf": fcf, "pv_fcf": pv, "growth": g})
    try:
        revenue_cagr = (rev / revenue0) ** (1.0 / years) - 1.0 if revenue0 else None
    except (TypeError, ValueError, ZeroDivisionError):
        revenue_cagr = None

    tv = fcf_n * (1.0 + g_t) / (wacc - g_t) if (wacc - g_t) else 0.0
    pv_tv = tv / ((1.0 + wacc) ** years)
    implied_exit = ((1.0 + g_t) / (wacc - g_t)) if (wacc - g_t) else None
    enterprise_value = pv_fcf + pv_tv
    tv_capped = False
    max_tv_share = 0.75
    if pv_fcf > 0 and pv_tv > 0 and enterprise_value > 0:
        if (pv_tv / enterprise_value) > max_tv_share + 1e-9:
            pv_tv = (max_tv_share / (1.0 - max_tv_share)) * pv_fcf
            tv = pv_tv * ((1.0 + wacc) ** years)
            enterprise_value = pv_fcf + pv_tv
            tv_capped = True
            warnings.append(
                f"**Terminal-value cap ({params.label}):** PV(TV) reduced so it does not exceed "
                f"75% of enterprise value (explicit UFCF remains at least 25% of EV)."
            )
    tv_share = (pv_tv / enterprise_value) if enterprise_value else None
    equity_raw, share_price, floor_warn, floor_flags = _equity_option_floor(
        enterprise_value, net_debt, shares or 0.0, params.label
    )
    warnings.extend(floor_warn)
    anomaly_flags: list[str] = list(floor_flags)
    equity_value = max(0.0, equity_raw) if "equity_option_floor" in anomaly_flags else equity_raw
    upside = None
    if share_price is not None and price not in (None, 0):
        upside = (share_price / float(price)) - 1.0
        if upside > 3.0:
            anomaly_flags.append("extreme_upside")
            warnings.append(
                f"**Valuation Model Anomaly Warning ({params.label}):** implied upside "
                f"{upside * 100:.0f}% exceeds 300%. Often driven by normalized UFCF margins on "
                f"currently depressed cash flow or aggressive growth — see sensitivity matrix."
            )
        elif upside < -0.9 and "equity_option_floor" not in anomaly_flags:
            anomaly_flags.append("extreme_downside")
            warnings.append(
                f"**Valuation Model Anomaly Warning ({params.label}):** implied downside "
                f"{upside * 100:.0f}% is extreme versus spot."
            )

    bridge = {
        "pv_explicit_ufcf": pv_fcf,
        "pv_terminal_value": pv_tv,
        "tv_share_of_ev": tv_share,
        "tv_capped_at_75pct": tv_capped,
        "enterprise_value": enterprise_value,
        "less_net_debt": net_debt,
        "equity_value_raw": equity_raw,
        "equity_value_published": equity_value,
        "option_floor_applied": "equity_option_floor" in anomaly_flags,
        "implied_debt_recovery": (
            (enterprise_value / net_debt) if net_debt not in (0, None) and net_debt > 0 else None
        ),
        "diluted_shares": shares,
        "share_price": share_price,
    }

    return {
        "label": params.label,
        "params": params.model_dump(),
        "cashflows": cashflows,
        "growth_path": growth_path,
        "revenue_cagr": revenue_cagr,
        "terminal_value": tv,
        "pv_terminal_value": pv_tv,
        "tv_share_of_ev": tv_share,
        "tv_capped_at_75pct": tv_capped,
        "enterprise_value": enterprise_value,
        "equity_value": equity_value,
        "equity_value_raw": equity_raw,
        "share_price": share_price,
        "upside_vs_price": upside,
        "bridge": bridge,
        "implied_exit_multiple": implied_exit,
        "warnings": warnings,
        "anomaly_flags": anomaly_flags,
    }


def run_dcf(
    fund: dict[str, Any],
    assumptions: ValuationAssumptions,
) -> dict[str, Any]:
    """
    Revenue → UFCF margin DCF (UFCF ≈ NOPAT + D&A − Capex − ΔNWC).
    Equity bridge: EV = PV(explicit UFCF) + PV(terminal); Equity = max(0, EV − net debt).
    """
    revenue0 = _f(assumptions.seed_revenue) or _f(fund.get("revenue"))
    shares = _f(assumptions.seed_shares) or _f(fund.get("shares_outstanding"))
    raw = fund.get("raw_inputs") or {}
    cap = fund.get("capital_structure") or {}
    use_funded = bool(
        raw.get("use_funded_net_debt_for_dcf") or cap.get("use_funded_net_debt_for_dcf")
    )
    net_debt = _f(assumptions.seed_net_debt)
    net_debt_basis = "funded" if use_funded else "reported"
    if net_debt is None:
        if use_funded and _f(raw.get("funded_net_debt")) is not None:
            net_debt = _f(raw.get("funded_net_debt"))
            net_debt_basis = "funded"
        elif use_funded and _f(raw.get("funded_debt")) is not None:
            net_debt = (_f(raw.get("funded_debt")) or 0.0) - (_f(raw.get("cash")) or 0.0)
            net_debt_basis = "funded"
        else:
            net_debt = (_f(raw.get("total_debt")) or 0.0) - (_f(raw.get("cash")) or 0.0)
            net_debt_basis = "reported"
    price = _f(fund.get("price"))
    fcf0 = _f(assumptions.seed_fcf) or _f(fund.get("free_cash_flow"))
    leases = _f(raw.get("lease_liabilities")) or _f(cap.get("lease_liabilities"))
    reported_nd = _f(raw.get("net_debt"))
    if reported_nd is None:
        reported_nd = (_f(raw.get("total_debt")) or 0.0) - (_f(raw.get("cash")) or 0.0)

    errors: list[str] = []
    if not revenue0 or revenue0 <= 0:
        errors.append("Cannot run DCF without positive base revenue.")
    if not shares or shares <= 0:
        errors.append("Cannot run DCF without shares outstanding.")

    if errors:
        return {
            "ok": False,
            "errors": errors,
            "assumptions": assumptions.model_dump(),
            "scenarios": {},
            "spot_price": price,
        }

    scenarios = {
        "base": _project_scenario(revenue0, net_debt, shares, assumptions.base, price),
        "bull": _project_scenario(revenue0, net_debt, shares, assumptions.bull, price),
        "bear": _project_scenario(revenue0, net_debt, shares, assumptions.bear, price),
    }
    lease_notes: list[str] = []
    nd_eb = _f(cap.get("net_debt_to_ebitda"))
    if leases and nd_eb is not None and nd_eb > 4.0:
        lease_notes.append(
            "**Lease / Debt-Overhang Note:** Reported net debt / EBITDA exceeds 4.0x with material "
            f"lease liabilities ({_fmt_money(leases)}). Raw consolidated leverage includes ASC 842 "
            "operating/capital lease capitalization; DCF equity bridges on lease-heavy retail names "
            f"use **Funded Net Debt** ({_fmt_money(net_debt)}) rather than reported net debt "
            f"({_fmt_money(reported_nd)})."
        )
    neg_equity = any(
        (sc.get("equity_value") is not None and sc.get("equity_value") < 0)
        for sc in scenarios.values()
    )
    if neg_equity and (leases or (reported_nd is not None and net_debt is not None and reported_nd > net_debt)):
        lease_notes.append(
            "**Lease-Adjusted / Enterprise Multiplier Note:** Raw EV − reported net debt can print "
            f"negative equity even with positive operating cash (latest FCF {_fmt_money(fcf0)}). "
            "Published per-share values use an **equity option floor of $0.00** and report implied "
            "debt recovery (EV / net debt). Use funded-net-debt bridges and EV/EBITDA alongside."
        )

    anomaly_warnings: list[str] = list(lease_notes)
    for key, sc in scenarios.items():
        for w in sc.get("warnings") or []:
            if w not in anomaly_warnings:
                anomaly_warnings.append(w)

    notes = list(assumptions.notes or [])
    if net_debt_basis == "funded":
        notes = list(dict.fromkeys([*notes, "DCF net debt basis: Funded Net Debt (ex-leases)."]))
    notes = list(dict.fromkeys([
        *notes,
        "Cash flows labeled UFCF: projected as revenue × UFCF margin (NOPAT+D&A−Capex−ΔNWC identity).",
    ]))

    return {
        "ok": True,
        "method": "ufcf_dcf",
        "spot_price": price,
        "base_revenue": revenue0,
        "shares": shares,
        "net_debt": net_debt,
        "net_debt_basis": net_debt_basis,
        "reported_net_debt": reported_nd,
        "lease_liabilities": leases,
        "assumptions": assumptions.model_dump(),
        "scenarios": scenarios,
        "notes": notes,
        "lease_notes": lease_notes,
        "anomaly_warnings": anomaly_warnings,
        "sensitivity": _dcf_sensitivity(revenue0, net_debt, shares, assumptions.base, price),
        "wacc_build": build_wacc(fund),
    }


def _dcf_sensitivity(
    revenue0: float,
    net_debt: float,
    shares: float,
    base: ScenarioParams,
    price: float | None,
) -> list[dict[str, Any]]:
    """Growth ±20% crossed with UFCF/operating margin ±150 bps around the base path."""
    rows: list[dict[str, Any]] = []
    for g_scale, g_label in ((0.80, "growth-20%"), (1.0, "base growth"), (1.20, "growth+20%")):
        for m_delta, m_label in ((-0.015, "margin-150bps"), (0.0, "base margin"), (0.015, "margin+150bps")):
            params = ScenarioParams(
                label="sens",
                revenue_growth=_clamp(base.revenue_growth * g_scale, -0.3, 0.5),
                fcf_margin=_clamp(base.fcf_margin + m_delta, 0.005, 0.35),
                wacc=base.wacc,
                terminal_growth=base.terminal_growth,
            )
            sc = _project_scenario(revenue0, net_debt, shares, params, price)
            rows.append(
                {
                    "growth_case": g_label,
                    "margin_case": m_label,
                    "share_price": sc.get("share_price"),
                    "upside_vs_spot": sc.get("upside_vs_price"),
                }
            )
    return rows


def _fmt_money(val: float | None) -> str:
    if val is None:
        return "—"
    abs_v = abs(val)
    sign = "-" if val < 0 else ""
    if abs_v >= 1e9:
        return f"{sign}${abs_v / 1e9:.2f}B"
    if abs_v >= 1e6:
        return f"{sign}${abs_v / 1e6:.2f}M"
    return f"{sign}${abs_v:,.0f}"


def _fmt_pct(val: float | None) -> str:
    if val is None:
        return "—"
    return f"{val * 100:.1f}%"


def _fmt_price(val: float | None) -> str:
    if val is None:
        return "—"
    return f"${val:.2f}"


def _fmt_shares(val: float | None) -> str:
    if val is None:
        return "—"
    if val >= 1e9:
        return f"{val / 1e9:.2f}B"
    if val >= 1e6:
        return f"{val / 1e6:.2f}M"
    return f"{val:,.0f}"


def format_valuation_markdown(valuation: dict[str, Any]) -> str:
    lines = [
        "## DCF valuation (base / bull / bear)",
        "",
        "> UFCF DCF: NOPAT + D&A − Capex − ΔNWC (ΔNWC = 0 if unobserved). "
        "EV → equity bridge is explicit. Impaired equity uses a $0 option floor. "
        "Not investment advice; assumptions are editable heuristics.",
        "",
    ]
    if not valuation.get("ok"):
        for err in valuation.get("errors") or []:
            lines.append(f"- **Error:** {err}")
        return "\n".join(lines) + "\n"

    nd_label = "Funded net debt (ex-leases)" if valuation.get("net_debt_basis") == "funded" else "Net debt (Debt−Cash)"
    lines += [
        f"- Spot price: {_fmt_price(_f(valuation.get('spot_price')))}",
        f"- Base revenue: {_fmt_money(_f(valuation.get('base_revenue')))}",
        f"- Shares: {_fmt_shares(_f(valuation.get('shares')))}",
        f"- {nd_label}: {_fmt_money(_f(valuation.get('net_debt')))}",
        "",
    ]
    if valuation.get("lease_liabilities") is not None:
        lines.append(
            f"- Lease liabilities (not in funded DCF bridge): "
            f"{_fmt_money(_f(valuation.get('lease_liabilities')))}"
        )
        if valuation.get("reported_net_debt") is not None:
            lines.append(
                f"- Reported net debt (incl. leases): "
                f"{_fmt_money(_f(valuation.get('reported_net_debt')))}"
            )
        lines.append("")

    lines.append("")

    # Explicit EV → equity bridge (base)
    base_sc = (valuation.get("scenarios") or {}).get("base") or {}
    br = base_sc.get("bridge") or {}
    if br:
        lines += [
            "### EV → equity bridge (base)",
            "",
            f"- PV of explicit UFCF: {_fmt_money(_f(br.get('pv_explicit_ufcf')))}",
            f"- PV of terminal value: {_fmt_money(_f(br.get('pv_terminal_value')))}",
            f"- **Enterprise value:** {_fmt_money(_f(br.get('enterprise_value')))}",
            f"- Less net debt ({nd_label}): {_fmt_money(_f(br.get('less_net_debt')))}",
            f"- Equity value (raw): {_fmt_money(_f(br.get('equity_value_raw')))}",
            f"- Equity value (published): {_fmt_money(_f(br.get('equity_value_published')))}"
            + (
                " — **option floor $0.00/sh applied**"
                if br.get("option_floor_applied")
                else ""
            ),
            f"- Diluted shares: {_fmt_shares(_f(br.get('diluted_shares')))}",
            f"- Implied debt recovery (EV / net debt): {_fmt_pct(_f(br.get('implied_debt_recovery')))}"
            if br.get("option_floor_applied")
            else "",
            f"- **Share price:** {_fmt_price(_f(br.get('share_price')))}",
            "",
        ]
        lines = [ln for ln in lines if ln is not None]

    headers = ["Scenario", "Yr1 g → term. g", "UFCF margin", "WACC", "Term. g", "EV", "Equity (pub.)", "Share price", "Upside"]
    body_rows: list[str] = []
    for key in ("bear", "base", "bull"):
        sc = (valuation.get("scenarios") or {}).get(key) or {}
        p = sc.get("params") or {}
        path = sc.get("growth_path") or []
        g0 = path[0] if path else p.get("revenue_growth")
        g_cell = f"{_fmt_pct(g0)} → {_fmt_pct(p.get('terminal_growth'))}"
        cells = [
            key,
            g_cell,
            _fmt_pct(p.get("fcf_margin")),
            _fmt_pct(p.get("wacc")),
            _fmt_pct(p.get("terminal_growth")),
            _fmt_money(_f(sc.get("enterprise_value"))),
            _fmt_money(_f(sc.get("equity_value"))),
            _fmt_price(_f(sc.get("share_price"))),
            _fmt_pct(_f(sc.get("upside_vs_price"))),
        ]
        tds = "".join(
            f'<td class="num">{c}</td>' if i else f"<td>{c}</td>" for i, c in enumerate(cells)
        )
        body_rows.append(f"<tr>{tds}</tr>")
    ths = "".join(
        f'<th class="num">{h}</th>' if i else f"<th>{h}</th>" for i, h in enumerate(headers)
    )
    lines.append(
        '<div class="table-scroll"><table class="fin-table">'
        f"<thead><tr>{ths}</tr></thead>"
        f"<tbody>{''.join(body_rows)}</tbody>"
        "</table></div>"
    )
    lines.append("")

    for w in valuation.get("anomaly_warnings") or []:
        lines.append(w)
        lines.append("")

    notes = valuation.get("notes") or []
    if notes:
        lines.append("### Assumption notes")
        for n in notes:
            lines.append(f"- {n}")
        lines.append("")

    for key in ("base", "bull", "bear"):
        sc = (valuation.get("scenarios") or {}).get(key) or {}
        for w in sc.get("warnings") or []:
            if w not in (valuation.get("anomaly_warnings") or []):
                lines.append(f"- _{w}_")

    sens = valuation.get("sensitivity") or []
    if sens:
        lines += [
            "",
            "### Normalized DCF sensitivity matrix",
            "",
            "> Growth ±20% crossed with UFCF / operating margin ±150 bps around the base path.",
            "",
            '<div class="table-scroll"><table class="fin-table"><thead><tr>'
            "<th>Growth case</th><th>Margin case</th>"
            '<th class="num">Share price</th><th class="num">Upside vs spot</th>'
            "</tr></thead><tbody>",
        ]
        for row in sens:
            up = row.get("upside_vs_spot")
            up_s = f"{up * 100:.0f}%" if up is not None else "—"
            lines.append(
                "<tr>"
                f"<td>{row.get('growth_case')}</td>"
                f"<td>{row.get('margin_case')}</td>"
                f'<td class="num">{_fmt_price(_f(row.get("share_price")))}</td>'
                f'<td class="num">{up_s}</td>'
                "</tr>"
            )
        lines.append("</tbody></table></div>")

    # Brief base-case path
    base = (valuation.get("scenarios") or {}).get("base") or {}
    cfs = base.get("cashflows") or []
    if cfs:
        lines += ["", "### Base-case projected FCF", ""]
        for row in cfs:
            g = row.get("growth")
            g_s = f", growth {_fmt_pct(g)}" if g is not None else ""
            lines.append(
                f"- Year {row['year']}: revenue {_fmt_money(row['revenue'])}, "
                f"FCF {_fmt_money(row['fcf'])} (PV {_fmt_money(row['pv_fcf'])}){g_s}"
            )
        lines.append(
            f"- Terminal value {_fmt_money(_f(base.get('terminal_value')))} "
            f"(PV {_fmt_money(_f(base.get('pv_terminal_value')))})"
        )
        lines.append("")

    return "\n".join(lines) + "\n"
