"""EV/EBITDA priced-in scenario valuation (with EV/Sales / P/B fallback)."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


UPSIDE_ANOMALY = 3.0  # 300%


def _f(val: Any) -> float | None:
    if val is None:
        return None
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def _clamp(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))


class MultiplesScenario(BaseModel):
    label: str
    ebitda: float | None = None  # operating metric (EBITDA, sales, or BVPS×shares proxy)
    multiple: float = 8.0


class MultiplesAssumptions(BaseModel):
    """Editable priced-in scenario pack (EV/EBITDA, EV/Sales, or P/B)."""

    method: str = "ev_ebitda"
    metric_label: str = "EBITDA"
    base: MultiplesScenario = Field(default_factory=lambda: MultiplesScenario(label="base", multiple=8.0))
    bull: MultiplesScenario = Field(default_factory=lambda: MultiplesScenario(label="bull", multiple=10.0))
    bear: MultiplesScenario = Field(default_factory=lambda: MultiplesScenario(label="bear", multiple=5.0))
    notes: list[str] = Field(default_factory=list)
    seed_ebitda: float | None = None
    seed_multiple: float | None = None
    seed_net_debt: float | None = None
    seed_shares: float | None = None
    user_edited: bool = False


def default_multiples() -> MultiplesAssumptions:
    return MultiplesAssumptions()


def multiples_from_fundamentals(fund: dict[str, Any]) -> MultiplesAssumptions:
    notes: list[str] = []
    ebitda = _f(fund.get("ebitda")) or _f((fund.get("snapshot") or {}).get("ebitda"))
    revenue = _f(fund.get("revenue"))
    raw = fund.get("raw_inputs") or {}
    net_debt = _f(raw.get("net_debt"))
    if net_debt is None:
        debt = _f(raw.get("total_debt")) or 0.0
        cash = _f(raw.get("cash")) or 0.0
        net_debt = debt - cash
    shares = _f(fund.get("shares_outstanding"))
    spot = _f(fund.get("price"))
    bvps = _f((fund.get("snapshot") or {}).get("book_value_per_share"))
    if bvps is None:
        be = _f((fund.get("capital_structure") or {}).get("book_equity"))
        if be is not None and shares not in (None, 0):
            bvps = be / shares
    cur_mult = _f((fund.get("ratios") or {}).get("ev_to_ebitda")) or _f(
        (fund.get("snapshot") or {}).get("ev_to_ebitda")
    )

    # Negative / missing EBITDA → never invent $1B placeholder
    if ebitda is None or ebitda <= 0:
        if revenue is not None and revenue > 0:
            method = "ev_sales"
            metric_label = "Revenue (EV/Sales)"
            metric = revenue
            notes.append(
                "EBITDA missing or non-positive — switched priced-in model to EV/Sales "
                "(no placeholder EBITDA)."
            )
            # Seed sales multiples from EV/Sales when available, else defaults
            ev = _f((fund.get("snapshot") or {}).get("enterprise_value"))
            if ev is not None and revenue > 0:
                cur_mult = _clamp(ev / revenue, 0.3, 25.0)
                notes.append(f"Base EV/Sales seeded from current EV ÷ revenue ({cur_mult:.1f}x).")
            else:
                cur_mult = 2.0
                notes.append("No EV/Sales history; defaulted base EV/Sales to 2.0x.")
            base_m = cur_mult
            bull_m = _clamp(base_m * 1.35, base_m + 0.2, 30.0)
            bear_m = _clamp(base_m * 0.65, 0.2, max(0.3, base_m - 0.2))
            return MultiplesAssumptions(
                method=method,
                metric_label=metric_label,
                base=MultiplesScenario(label="base", ebitda=metric, multiple=base_m),
                bull=MultiplesScenario(label="bull", ebitda=metric * 1.15, multiple=bull_m),
                bear=MultiplesScenario(label="bear", ebitda=metric * 0.85, multiple=bear_m),
                notes=notes,
                seed_ebitda=metric,
                seed_multiple=base_m,
                seed_net_debt=net_debt,
                seed_shares=shares,
                user_edited=False,
            )

        if bvps is not None and bvps > 0 and shares not in (None, 0):
            method = "price_to_book"
            metric_label = "Book value / sh (P/B)"
            notes.append(
                "EBITDA and revenue unavailable/non-positive — switched to Price/Book scenarios."
            )
            if spot is not None and bvps > 0:
                cur_pb = _clamp(spot / bvps, 0.2, 8.0)
                notes.append(f"Base P/B seeded from spot ÷ book value/sh ({cur_pb:.2f}x).")
            else:
                cur_pb = 1.0
                notes.append("Defaulted base P/B to 1.0x.")
            return MultiplesAssumptions(
                method=method,
                metric_label=metric_label,
                base=MultiplesScenario(label="base", ebitda=bvps, multiple=cur_pb),
                bull=MultiplesScenario(label="bull", ebitda=bvps, multiple=_clamp(cur_pb * 1.4, cur_pb + 0.1, 10.0)),
                bear=MultiplesScenario(label="bear", ebitda=bvps, multiple=_clamp(cur_pb * 0.7, 0.2, max(0.3, cur_pb - 0.1))),
                notes=notes,
                seed_ebitda=bvps,
                seed_multiple=cur_pb,
                seed_net_debt=net_debt,
                seed_shares=shares,
                user_edited=False,
            )

        notes.append(
            "EBITDA/revenue/book unavailable — cannot form priced-in multiples without inventing metrics."
        )
        return MultiplesAssumptions(
            method="unavailable",
            metric_label="n/a",
            notes=notes,
            seed_net_debt=net_debt,
            seed_shares=shares,
            user_edited=False,
        )

    notes.append(f"Base EBITDA seeded from latest reported/TTM figure ({ebitda:,.0f}).")
    if cur_mult is None or cur_mult <= 0:
        cur_mult = 8.0
        notes.append("No current EV/EBITDA; defaulted base multiple to 8.0x.")
    else:
        notes.append(f"Base multiple seeded from current EV/EBITDA ({cur_mult:.1f}x).")
        cur_mult = _clamp(cur_mult, 2.0, 40.0)

    base_m = cur_mult
    bull_m = _clamp(base_m * 1.25, base_m + 0.5, 45.0)
    bear_m = _clamp(base_m * 0.75, 1.5, base_m - 0.25 if base_m > 2 else 2.0)

    return MultiplesAssumptions(
        method="ev_ebitda",
        metric_label="EBITDA",
        base=MultiplesScenario(label="base", ebitda=ebitda, multiple=base_m),
        bull=MultiplesScenario(label="bull", ebitda=ebitda * 1.2, multiple=bull_m),
        bear=MultiplesScenario(label="bear", ebitda=ebitda * 0.7, multiple=bear_m),
        notes=notes,
        seed_ebitda=ebitda,
        seed_multiple=base_m,
        seed_net_debt=net_debt,
        seed_shares=shares,
        user_edited=False,
    )


def merge_multiples(
    fund: dict[str, Any],
    plan_multiples: dict[str, Any] | MultiplesAssumptions | None,
) -> MultiplesAssumptions:
    seeded = multiples_from_fundamentals(fund)
    if plan_multiples is None:
        return seeded
    if isinstance(plan_multiples, MultiplesAssumptions):
        raw = plan_multiples.model_dump()
    else:
        raw = dict(plan_multiples)
    if not raw.get("user_edited"):
        return seeded
    # Refuse to keep a user pack that still embeds the old $1B EBITDA fantasy when live EBITDA ≤ 0
    live_ebitda = _f(fund.get("ebitda")) or _f((fund.get("snapshot") or {}).get("ebitda"))
    if live_ebitda is None or live_ebitda <= 0:
        return seeded
    patched = seeded.model_dump()
    for scen in ("base", "bull", "bear"):
        if isinstance(raw.get(scen), dict):
            patched[scen] = {**patched.get(scen, {}), **raw[scen], "label": scen}
    patched["user_edited"] = True
    patched["notes"] = list(dict.fromkeys([*(seeded.notes), *((raw.get("notes") or []))]))
    return MultiplesAssumptions.model_validate(patched)


def _anomaly_flags(share_price: float | None, spot: float | None, equity: float | None) -> list[str]:
    flags: list[str] = []
    if share_price is not None and share_price < 0:
        flags.append("negative_equity_value")
    if equity is not None and equity < 0:
        flags.append("negative_equity_value")
    if share_price is not None and spot not in (None, 0):
        upside = share_price / float(spot) - 1.0
        if upside > UPSIDE_ANOMALY:
            flags.append("extreme_upside")
        if upside < -0.9:
            flags.append("extreme_downside")
    return flags


def run_ev_ebitda(
    fund: dict[str, Any],
    assumptions: MultiplesAssumptions | None = None,
) -> dict[str, Any]:
    """Priced-in share prices via EV/EBITDA, EV/Sales, or P/B depending on fundamentals."""
    assumptions = assumptions or multiples_from_fundamentals(fund)
    if assumptions.method == "unavailable":
        return {
            "ok": False,
            "method": "unavailable",
            "assumptions": assumptions.model_dump(),
            "spot_price": _f(fund.get("price")),
            "net_debt": assumptions.seed_net_debt,
            "shares": assumptions.seed_shares,
            "scenarios": {},
            "errors": ["No suitable operating metric for multiples (EBITDA/revenue/book missing)."],
            "notes": list(assumptions.notes),
            "anomaly_warnings": [],
        }

    raw = fund.get("raw_inputs") or {}
    net_debt = _f(assumptions.seed_net_debt)
    if net_debt is None:
        net_debt = _f(raw.get("net_debt"))
    if net_debt is None:
        net_debt = (_f(raw.get("total_debt")) or 0.0) - (_f(raw.get("cash")) or 0.0)
    shares = _f(assumptions.seed_shares) or _f(fund.get("shares_outstanding"))
    spot = _f(fund.get("price"))
    errors: list[str] = []
    if shares in (None, 0) and assumptions.method != "price_to_book":
        errors.append("Missing shares outstanding")
    scenarios: dict[str, Any] = {}
    anomaly_warnings: list[str] = []

    for key in ("bear", "base", "bull"):
        sc: MultiplesScenario = getattr(assumptions, key)
        metric = _f(sc.ebitda)
        multiple = _f(sc.multiple) or 0.0
        if metric is None:
            scenarios[key] = {"label": key, "ok": False, "error": "missing metric"}
            continue

        flags: list[str] = []
        if assumptions.method == "price_to_book":
            # metric is book value per share; multiple is P/B
            share_price = metric * multiple
            equity = share_price * (shares or 0.0) if shares else None
            ev = None
            flags = _anomaly_flags(share_price, spot, equity)
        else:
            ev = metric * multiple
            equity_raw = ev - (net_debt or 0.0)
            equity = equity_raw
            share_price = (equity / shares) if shares not in (None, 0) else None
            if share_price is not None and share_price < 0:
                rec = (ev / net_debt) if net_debt not in (None, 0) and net_debt > 0 else None
                rec_s = f"{rec * 100:.0f}%" if rec is not None else "n/a"
                msg = (
                    f"**Equity option floor ({key}):** EV does not cover net debt "
                    f"(implied recovery {rec_s}). Published share price is $0.00, "
                    "not a negative print."
                )
                if msg not in anomaly_warnings:
                    anomaly_warnings.append(msg)
                flags = ["equity_option_floor"]
                share_price = 0.0
                equity = 0.0
            else:
                flags = _anomaly_flags(share_price, spot, equity_raw)

        for f in flags:
            if f in {"equity_option_floor", "negative_equity_value"}:
                continue
            if f == "extreme_upside":
                up = (share_price / spot - 1.0) if share_price is not None and spot else None
                msg = (
                    f"**Valuation Model Anomaly Warning ({key}):** implied upside "
                    f"{(up or 0) * 100:.0f}% exceeds 300%. Driver is usually an aggressive "
                    f"multiple/metric vs spot; see sensitivity below."
                )
            else:
                up = (share_price / spot - 1.0) if share_price is not None and spot else None
                msg = (
                    f"**Valuation Model Anomaly Warning ({key}):** implied downside "
                    f"{(up or 0) * 100:.0f}% is extreme — check metric quality and leverage."
                )
            if msg not in anomaly_warnings:
                anomaly_warnings.append(msg)

        scenarios[key] = {
            "label": key,
            "ok": share_price is not None,
            "ebitda": metric,
            "metric": metric,
            "multiple": multiple,
            "enterprise_value": ev,
            "net_debt": net_debt,
            "equity_value": equity,
            "share_price": share_price,
            "upside_vs_price": (
                (share_price / spot - 1.0)
                if share_price is not None and spot not in (None, 0)
                else None
            ),
            "anomaly_flags": flags,
        }

    ok = any(s.get("ok") for s in scenarios.values()) and not errors
    return {
        "ok": ok,
        "method": assumptions.method,
        "metric_label": assumptions.metric_label,
        "assumptions": assumptions.model_dump(),
        "spot_price": spot,
        "net_debt": net_debt,
        "shares": shares,
        "scenarios": scenarios,
        "errors": errors,
        "notes": list(assumptions.notes),
        "anomaly_warnings": anomaly_warnings,
        "sensitivity": _sensitivity_matrix(assumptions, net_debt, shares, spot),
    }


def _sensitivity_matrix(
    assumptions: MultiplesAssumptions,
    net_debt: float | None,
    shares: float | None,
    spot: float | None,
) -> list[dict[str, Any]]:
    """Normalized metric × multiple grid for anomaly context."""
    if assumptions.method == "unavailable" or shares in (None, 0):
        return []
    base_metric = _f(assumptions.base.ebitda)
    base_mult = _f(assumptions.base.multiple) or 8.0
    if base_metric is None:
        return []
    rows: list[dict[str, Any]] = []
    for m_scale, m_label in ((0.85, "metric−15%"), (1.0, "base metric"), (1.15, "metric+15%")):
        for x_scale, x_label in ((0.75, "−25% multiple"), (1.0, "base multiple"), (1.25, "+25% multiple")):
            metric = base_metric * m_scale
            mult = base_mult * x_scale
            if assumptions.method == "price_to_book":
                px = metric * mult
            else:
                eq = metric * mult - (net_debt or 0.0)
                px = eq / shares
            up = (px / spot - 1.0) if spot not in (None, 0) else None
            rows.append(
                {
                    "metric_case": m_label,
                    "multiple_case": x_label,
                    "share_price": px,
                    "upside_vs_spot": up,
                }
            )
    return rows


def format_multiples_markdown(result: dict[str, Any]) -> str:
    method = result.get("method") or "ev_ebitda"
    metric_label = result.get("metric_label") or "EBITDA"
    if method == "ev_sales":
        title = "## Valuation — EV/Sales scenarios"
        formula = "> Priced-in model: implied price = (Revenue × EV/Sales − net debt) ÷ shares. Not a forecast."
        mult_hdr = "EV/Sales"
    elif method == "price_to_book":
        title = "## Valuation — Price/Book scenarios"
        formula = "> Priced-in model: implied price = Book value/sh × P/B. Not a forecast."
        mult_hdr = "P/B"
    elif method == "unavailable":
        return (
            "## Valuation — multiples unavailable\n\n"
            "> Could not form EV/EBITDA, EV/Sales, or P/B scenarios without inventing metrics.\n\n"
            + "\n".join(f"- {n}" for n in (result.get("notes") or []))
            + "\n"
        )
    else:
        title = "## Valuation — EV/EBITDA scenarios"
        formula = "> Priced-in model: implied price = (EBITDA × EV/EBITDA − net debt) ÷ shares. Not a forecast."
        mult_hdr = "EV/EBITDA"

    lines = [title, "", formula, ""]
    if result.get("spot_price") is not None:
        lines.append(f"- Spot: ${float(result['spot_price']):.2f}")
    if result.get("net_debt") is not None and method != "price_to_book":
        nd = float(result["net_debt"])
        sign = "-" if nd < 0 else ""
        abs_v = abs(nd)
        if abs_v >= 1e9:
            nd_s = f"{sign}${abs_v / 1e9:.2f}B"
        elif abs_v >= 1e6:
            nd_s = f"{sign}${abs_v / 1e6:.2f}M"
        else:
            nd_s = f"{sign}${abs_v:,.0f}"
        lines.append(f"- Net debt used: {nd_s}")
    lines.append(f"- Operating metric: {metric_label}")
    lines.append("")

    for w in result.get("anomaly_warnings") or []:
        lines.append(w)
        lines.append("")

    lines.append(
        '<div class="table-scroll"><table class="fin-table">'
        "<thead><tr>"
        "<th>Scenario</th>"
        f'<th class="num">{metric_label}</th>'
        f'<th class="num">{mult_hdr}</th>'
        '<th class="num">Implied EV</th>'
        '<th class="num">Equity value</th>'
        '<th class="num">Implied price</th>'
        "</tr></thead><tbody>"
    )
    for key in ("bear", "base", "bull"):
        sc = (result.get("scenarios") or {}).get(key) or {}
        if not sc:
            continue
        ebitda = sc.get("ebitda")
        mult = sc.get("multiple")
        ev = sc.get("enterprise_value")
        eq = sc.get("equity_value")
        px = sc.get("share_price")

        def _m(v: Any) -> str:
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

        def _px(v: Any) -> str:
            if v is None:
                return "—"
            try:
                return f"${float(v):.2f}"
            except (TypeError, ValueError):
                return "—"

        lines.append(
            "<tr>"
            f"<td>{key}</td>"
            f'<td class="num">{_m(ebitda)}</td>'
            f'<td class="num">{float(mult):.1f}x</td>'
            f'<td class="num">{_m(ev)}</td>'
            f'<td class="num">{_m(eq)}</td>'
            f'<td class="num">{_px(px)}</td>'
            "</tr>"
        )
    lines.append("</tbody></table></div>")
    lines.append("")

    sens = result.get("sensitivity") or []
    if sens and (result.get("anomaly_warnings") or []):
        lines += [
            "### Normalized sensitivity matrix",
            "",
            "> Cross-check of metric ±15% vs multiple ±25% when the base path looks anomalous.",
            "",
            '<div class="table-scroll"><table class="fin-table"><thead><tr>'
            "<th>Metric case</th><th>Multiple case</th>"
            '<th class="num">Share price</th><th class="num">Upside vs spot</th>'
            "</tr></thead><tbody>",
        ]
        for row in sens:
            up = row.get("upside_vs_spot")
            up_s = f"{up * 100:.0f}%" if up is not None else "—"
            px = row.get("share_price")
            px_s = f"${float(px):.2f}" if px is not None else "—"
            lines.append(
                "<tr>"
                f"<td>{row.get('metric_case')}</td>"
                f"<td>{row.get('multiple_case')}</td>"
                f'<td class="num">{px_s}</td>'
                f'<td class="num">{up_s}</td>'
                "</tr>"
            )
        lines.append("</tbody></table></div>")
        lines.append("")

    notes = result.get("notes") or []
    if notes:
        lines.append("### Assumption notes")
        for n in notes:
            lines.append(f"- {n}")
        lines.append("")
    return "\n".join(lines) + "\n"
