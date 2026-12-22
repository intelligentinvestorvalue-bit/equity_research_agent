"""Aggregate bear/base/bull price ranges from completed research jobs."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


def slim_scenario_prices(block: dict[str, Any] | None) -> dict[str, Any] | None:
    """Keep only scenario share prices (+ spot) for dashboards / slim job results."""
    if not block or not isinstance(block, dict):
        return None
    scenarios_in = block.get("scenarios") or {}
    if not isinstance(scenarios_in, dict):
        return None
    scenarios: dict[str, Any] = {}
    for key in ("bear", "base", "bull"):
        sc = scenarios_in.get(key) or {}
        if not isinstance(sc, dict):
            continue
        px = sc.get("share_price")
        if px is None:
            continue
        try:
            scenarios[key] = {"share_price": float(px)}
        except (TypeError, ValueError):
            continue
    if not scenarios:
        return None
    out: dict[str, Any] = {"scenarios": scenarios}
    if block.get("spot_price") is not None:
        try:
            out["spot_price"] = float(block["spot_price"])
        except (TypeError, ValueError):
            pass
    if block.get("ok") is not None:
        out["ok"] = bool(block.get("ok"))
    if block.get("method"):
        out["method"] = block.get("method")
    return out


def _company_from_markdown(md: str) -> str | None:
    if not md:
        return None
    m = re.search(r"(?im)^[-*]\s*Company:\s*(.+)$", md)
    if m:
        name = m.group(1).strip()
        return name[:120] if name else None
    return None


def _normalize_money_token(raw: str) -> float | None:
    """Parse cell text like '$2.00', '$-6.00', '−4.30', '13.23' into float."""
    if raw is None:
        return None
    s = str(raw).strip()
    if not s or s in {"—", "-", "n/a", "N/A"}:
        return None
    if re.search(r"[%xX]$", s) or "x" in s.lower() and "$" not in s:
        # multiples like 8.0x / growth pct — not a share price
        if re.search(r"\d+\s*x\b", s, flags=re.I) or s.endswith("%"):
            return None
    s = s.replace(",", "").replace("−", "-").replace("–", "-")
    m = re.search(r"(-?\d+(?:\.\d+)?)", s)
    if not m:
        return None
    try:
        return float(m.group(1))
    except ValueError:
        return None


def _section_chunk(md: str, heading_pat: str) -> str | None:
    hm = re.search(heading_pat, md, flags=re.I | re.M)
    if not hm:
        return None
    chunk = md[hm.end() :]
    next_h = re.search(r"(?m)^##\s+", chunk)
    if next_h:
        chunk = chunk[: next_h.start()]
    return chunk


def _parse_md_pipe_scenario_prices(chunk: str, *, price_header_hints: tuple[str, ...]) -> dict[str, float] | None:
    """Parse | bear | ... | $x.xx | markdown tables."""
    if not chunk:
        return None
    lines = [ln.strip() for ln in chunk.splitlines() if ln.strip().startswith("|")]
    if len(lines) < 2:
        return None

    header_idx = None
    price_col: int | None = None
    for i, ln in enumerate(lines):
        cells = [c.strip().lower() for c in ln.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c or "") for c in cells):
            continue
        for hint in price_header_hints:
            for j, c in enumerate(cells):
                if hint in c:
                    header_idx = i
                    price_col = j
                    break
            if price_col is not None:
                break
        if price_col is not None:
            break

    prices: dict[str, float] = {}
    data_lines = lines[(header_idx + 1) if header_idx is not None else 0 :]
    for ln in data_lines:
        cells = [c.strip() for c in ln.strip("|").split("|")]
        if not cells:
            continue
        key = cells[0].strip().lower()
        if key not in {"bear", "base", "bull"}:
            continue
        if all(re.fullmatch(r":?-{2,}:?", (c or "").strip()) for c in cells):
            continue
        px = None
        if price_col is not None and price_col < len(cells):
            px = _normalize_money_token(cells[price_col])
        if px is None:
            # walk from right; skip % and multiples
            for cell in reversed(cells[1:]):
                if "%" in cell or re.search(r"\d+\s*x\b", cell, flags=re.I):
                    continue
                # Prefer $-looking cells
                if "$" in cell or re.search(r"-?\d+\.\d{2}\b", cell):
                    px = _normalize_money_token(cell)
                    if px is not None:
                        break
        if px is not None:
            prices[key] = px
    return prices or None


def _parse_html_scenario_prices(chunk: str) -> dict[str, float] | None:
    if not chunk or "<tr" not in chunk.lower():
        return None
    prices: dict[str, float] = {}
    for key in ("bear", "base", "bull"):
        row = re.search(rf"(?is)<tr>\s*<td[^>]*>\s*{key}\s*</td>(.*?)</tr>", chunk)
        if not row:
            continue
        cells = re.findall(r"(?is)<td[^>]*>\s*([^<]+?)\s*</td>", row.group(1))
        for cell in reversed(cells):
            if "%" in cell or re.search(r"\d+\s*x\b", cell, flags=re.I):
                continue
            if "$" in cell or re.search(r"-?\d+\.\d{2}\b", cell):
                px = _normalize_money_token(cell)
                if px is not None:
                    prices[key] = px
                    break
    return prices or None


def _scenario_prices_from_section(md: str, heading_pat: str, *, price_hints: tuple[str, ...]) -> dict[str, float] | None:
    chunk = _section_chunk(md, heading_pat)
    if not chunk:
        return None
    return _parse_html_scenario_prices(chunk) or _parse_md_pipe_scenario_prices(
        chunk, price_header_hints=price_hints
    )


def parse_prices_from_markdown(md: str) -> dict[str, Any]:
    """Best-effort extraction of DCF + EV/EBITDA scenario prices from report markdown."""
    out: dict[str, Any] = {}
    if not md:
        return out

    # Evidence / tool summaries (DCF wording)
    m = re.search(
        r"Base share price\s*=\s*([0-9.\-]+)\s*,\s*bull\s*=\s*([0-9.\-]+)\s*,\s*bear\s*=\s*([0-9.\-]+)",
        md,
        flags=re.I,
    )
    if m:
        try:
            out["dcf"] = {
                "scenarios": {
                    "base": {"share_price": float(m.group(1))},
                    "bull": {"share_price": float(m.group(2))},
                    "bear": {"share_price": float(m.group(3))},
                }
            }
        except ValueError:
            pass

    # Multiples evidence style: "Base implied price=..."
    m2 = re.search(
        r"Base implied price\s*=\s*([0-9.\-]+)",
        md,
        flags=re.I,
    )
    # Prefer tables; evidence line alone only gives base

    dcf = _scenario_prices_from_section(
        md,
        r"(?im)^##\s+DCF valuation[^\n]*$",
        price_hints=("share price", "implied price", "price"),
    )
    if not dcf:
        dcf = _scenario_prices_from_section(
            md,
            r"(?im)^##\s+[^\n]*DCF[^\n]*$",
            price_hints=("share price", "implied price"),
        )
    if dcf:
        out["dcf"] = {"scenarios": {k: {"share_price": v} for k, v in dcf.items()}}

    mult = _scenario_prices_from_section(
        md,
        r"(?im)^##\s+Valuation\s*[—\-–]\s*EV/EBITDA[^\n]*$",
        price_hints=("implied price", "share price", "price"),
    )
    if not mult:
        mult = _scenario_prices_from_section(
            md,
            r"(?im)^##\s+[^\n]*EV/EBITDA[^\n]*$",
            price_hints=("implied price", "share price"),
        )
    if mult:
        out["multiples"] = {
            "method": "ev_ebitda",
            "scenarios": {k: {"share_price": v} for k, v in mult.items()},
        }

    company = _company_from_markdown(md)
    if company:
        out["company_name"] = company
    spot_m = re.search(
        r"(?im)^[-*]\s*(?:Spot(?:\s+price)?|Price)\s*:\s*\$?\s*(-?\d+(?:\.\d+)?)",
        md,
    )
    if spot_m:
        try:
            out["spot_price"] = float(spot_m.group(1))
        except ValueError:
            pass
    if m2 and "multiples" not in out:
        try:
            base = float(m2.group(1))
            out["multiples"] = {
                "method": "ev_ebitda",
                "scenarios": {"base": {"share_price": base}},
            }
        except ValueError:
            pass
    return out


def _load_financials_sidecar(result: dict[str, Any]) -> dict[str, Any]:
    path = result.get("financials_path")
    if not path:
        return {}
    try:
        p = Path(str(path))
        if not p.is_file():
            return {}
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, TypeError):
        return {}
    out: dict[str, Any] = {}
    if isinstance(data.get("valuation"), dict):
        out["dcf"] = slim_scenario_prices(data["valuation"])
    if isinstance(data.get("multiples"), dict):
        out["multiples"] = slim_scenario_prices(data["multiples"])
    fund = (data.get("quant") or {}).get("fundamentals") if isinstance(data.get("quant"), dict) else None
    if isinstance(fund, dict):
        out["company_name"] = fund.get("company_name")
        if fund.get("price") is not None:
            try:
                out["spot_price"] = float(fund["price"])
            except (TypeError, ValueError):
                pass
    return out


def _merge_scenarios(
    primary: dict[str, Any] | None, secondary: dict[str, Any] | None
) -> dict[str, Any] | None:
    """Fill missing bear/base/bull from secondary into primary."""
    if not primary and not secondary:
        return None
    if not primary:
        return secondary
    if not secondary:
        return primary
    scenarios: dict[str, Any] = dict(primary.get("scenarios") or {})
    for key, sc in (secondary.get("scenarios") or {}).items():
        if key not in scenarios and isinstance(sc, dict) and sc.get("share_price") is not None:
            scenarios[key] = {"share_price": sc["share_price"]}
        elif key in scenarios:
            cur = scenarios[key] if isinstance(scenarios[key], dict) else {}
            if cur.get("share_price") is None and isinstance(sc, dict) and sc.get("share_price") is not None:
                scenarios[key] = {"share_price": sc["share_price"]}
    out = dict(primary)
    out["scenarios"] = scenarios
    if out.get("spot_price") is None and secondary.get("spot_price") is not None:
        out["spot_price"] = secondary.get("spot_price")
    if not out.get("method") and secondary.get("method"):
        out["method"] = secondary.get("method")
    return out if scenarios else None


def extract_price_bundle(result: dict[str, Any] | None) -> dict[str, Any]:
    """Pull DCF + EV/EBITDA prices from a job result (structured, markdown, sidecar)."""
    result = result or {}
    company = None
    spot = None
    dcf = slim_scenario_prices(result.get("valuation") if isinstance(result.get("valuation"), dict) else None)
    multiples = slim_scenario_prices(result.get("multiples") if isinstance(result.get("multiples"), dict) else None)

    snap = result.get("price_ranges")
    if isinstance(snap, dict):
        dcf = _merge_scenarios(dcf, slim_scenario_prices(snap.get("dcf")))
        multiples = _merge_scenarios(multiples, slim_scenario_prices(snap.get("multiples")))
        company = snap.get("company_name") or company
        if snap.get("spot_price") is not None:
            try:
                spot = float(snap["spot_price"])
            except (TypeError, ValueError):
                pass

    fund = ((result.get("quant") or {}).get("fundamentals")) if isinstance(result.get("quant"), dict) else None
    if isinstance(fund, dict):
        company = company or fund.get("company_name")
        if spot is None and fund.get("price") is not None:
            try:
                spot = float(fund["price"])
            except (TypeError, ValueError):
                pass

    # Sidecar financials JSON (full multiples often survived here)
    side = _load_financials_sidecar(result)
    if side:
        company = company or side.get("company_name")
        if spot is None and side.get("spot_price") is not None:
            spot = side.get("spot_price")
        dcf = _merge_scenarios(dcf, side.get("dcf"))
        multiples = _merge_scenarios(multiples, side.get("multiples"))

    # Pack children
    if result.get("kind") == "pack":
        # Prefer valuation child first, then memo/deep
        children = list(result.get("template_reports") or [])
        children.sort(key=lambda c: 0 if (c or {}).get("id") == "valuation" else 1)
        for child in children:
            if not isinstance(child, dict):
                continue
            dcf = _merge_scenarios(dcf, slim_scenario_prices(child.get("valuation")))
            multiples = _merge_scenarios(multiples, slim_scenario_prices(child.get("multiples")))
            if isinstance(child.get("price_ranges"), dict):
                pr = child["price_ranges"]
                dcf = _merge_scenarios(dcf, slim_scenario_prices(pr.get("dcf")))
                multiples = _merge_scenarios(multiples, slim_scenario_prices(pr.get("multiples")))
                company = company or pr.get("company_name")
                if spot is None and pr.get("spot_price") is not None:
                    try:
                        spot = float(pr["spot_price"])
                    except (TypeError, ValueError):
                        pass
            parsed = parse_prices_from_markdown(child.get("report_markdown") or "")
            company = company or parsed.get("company_name")
            if spot is None and parsed.get("spot_price") is not None:
                spot = parsed.get("spot_price")
            dcf = _merge_scenarios(dcf, slim_scenario_prices(parsed.get("dcf")))
            multiples = _merge_scenarios(multiples, slim_scenario_prices(parsed.get("multiples")))

    parsed = parse_prices_from_markdown(result.get("report_markdown") or "")
    company = company or parsed.get("company_name")
    if spot is None and parsed.get("spot_price") is not None:
        spot = parsed.get("spot_price")
    dcf = _merge_scenarios(dcf, slim_scenario_prices(parsed.get("dcf")))
    multiples = _merge_scenarios(multiples, slim_scenario_prices(parsed.get("multiples")))

    if dcf and spot is None and dcf.get("spot_price") is not None:
        spot = dcf.get("spot_price")
    if multiples and spot is None and multiples.get("spot_price") is not None:
        spot = multiples.get("spot_price")

    return {
        "company_name": company,
        "spot_price": spot,
        "dcf": dcf,
        "multiples": multiples,
    }


def build_price_snapshot(result: dict[str, Any] | None, *, company_name: str | None = None) -> dict[str, Any]:
    """Compact snapshot to embed on slimmed job results going forward."""
    bundle = extract_price_bundle(result)
    if company_name and not bundle.get("company_name"):
        bundle["company_name"] = company_name
    return {
        "company_name": bundle.get("company_name"),
        "spot_price": bundle.get("spot_price"),
        "dcf": bundle.get("dcf"),
        "multiples": bundle.get("multiples"),
    }


def _case_prices(block: dict[str, Any] | None) -> dict[str, float | None]:
    scenarios = (block or {}).get("scenarios") or {}
    out: dict[str, float | None] = {"bear": None, "base": None, "bull": None}
    for key in ("bear", "base", "bull"):
        sc = scenarios.get(key) or {}
        px = sc.get("share_price") if isinstance(sc, dict) else None
        if px is None:
            continue
        try:
            out[key] = float(px)
        except (TypeError, ValueError):
            out[key] = None
    return out


def _merge_row_gaps(row: dict[str, Any], bundle: dict[str, Any], job: Any) -> None:
    """Fill None fields on an existing ticker row from another job's bundle."""
    dcf = _case_prices(bundle.get("dcf"))
    mult = _case_prices(bundle.get("multiples"))
    if not row.get("company") or row.get("company") == row.get("ticker"):
        if bundle.get("company_name"):
            row["company"] = bundle["company_name"]
    if row.get("spot") is None and bundle.get("spot_price") is not None:
        row["spot"] = bundle.get("spot_price")
    for src_key, dst_key in (
        ("bear", "dcf_bear"),
        ("base", "dcf_base"),
        ("bull", "dcf_bull"),
    ):
        if row.get(dst_key) is None and dcf.get(src_key) is not None:
            row[dst_key] = dcf[src_key]
    for src_key, dst_key in (
        ("bear", "ev_bear"),
        ("base", "ev_base"),
        ("bull", "ev_bull"),
    ):
        if row.get(dst_key) is None and mult.get(src_key) is not None:
            row[dst_key] = mult[src_key]
    row["has_prices"] = any(
        row.get(k) is not None
        for k in ("dcf_bear", "dcf_base", "dcf_bull", "ev_bear", "ev_base", "ev_bull")
    )


def build_price_dashboard_rows(jobs: list[Any]) -> list[dict[str, Any]]:
    """
    One row per ticker. Newest completed job seeds the row; older jobs fill missing
    EV/EBITDA or DCF cells.
    """
    rows_by_ticker: dict[str, dict[str, Any]] = {}
    for job in jobs:
        status = getattr(job, "status", None) or (job.get("status") if isinstance(job, dict) else None)
        if status != "completed":
            continue
        ticker = (
            getattr(job, "ticker", None) or (job.get("ticker") if isinstance(job, dict) else "") or ""
        ).upper()
        if not ticker or ticker == "TEST":
            continue
        result = getattr(job, "result", None) if not isinstance(job, dict) else job.get("result")
        bundle = extract_price_bundle(result if isinstance(result, dict) else None)
        if ticker in rows_by_ticker:
            _merge_row_gaps(rows_by_ticker[ticker], bundle, job)
            continue

        dcf = _case_prices(bundle.get("dcf"))
        mult = _case_prices(bundle.get("multiples"))
        job_id = getattr(job, "id", None) or (job.get("id") if isinstance(job, dict) else None)
        finished = getattr(job, "finished_at", None) or (
            job.get("finished_at") if isinstance(job, dict) else None
        )
        created = getattr(job, "created_at", None) or (
            job.get("created_at") if isinstance(job, dict) else None
        )
        template = getattr(job, "template", None) or (
            job.get("template") if isinstance(job, dict) else None
        )
        rows_by_ticker[ticker] = {
            "ticker": ticker,
            "company": bundle.get("company_name") or ticker,
            "spot": bundle.get("spot_price"),
            "dcf_bear": dcf["bear"],
            "dcf_base": dcf["base"],
            "dcf_bull": dcf["bull"],
            "ev_bear": mult["bear"],
            "ev_base": mult["base"],
            "ev_bull": mult["bull"],
            "job_id": job_id,
            "template": template,
            "as_of": finished or created,
            "href": f"/equities/{ticker}",
            "report_href": f"/jobs/{job_id}/report" if job_id else None,
            "has_prices": any(
                v is not None
                for v in (
                    dcf["bear"],
                    dcf["base"],
                    dcf["bull"],
                    mult["bear"],
                    mult["base"],
                    mult["bull"],
                )
            ),
        }
    rows = list(rows_by_ticker.values())
    rows.sort(key=lambda r: r["ticker"])
    return rows
