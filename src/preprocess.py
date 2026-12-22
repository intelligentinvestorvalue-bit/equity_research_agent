"""Single-pass memo preprocessing: clean SEC text, fill the master prompt once."""

from __future__ import annotations

import copy
import math
import re
from typing import Any

from src.config import ROOT_DIR
from src.sec_clean import clean_sec_text

PROMPT_PATH = ROOT_DIR / "prompts" / "universal_master_prompt_v2.md"
EQUITY_PROMPT_PATH = ROOT_DIR / "prompts" / "equity_analyst_prompt.md"

# Last-resort comps if the peer API / industry map returns nothing.
DEFAULT_PEER_FALLBACK = ["MAS", "AOS", "ALLE", "LII", "SPB", "FBIN"]

_PLACEHOLDER = re.compile(r"\{\{([A-Z0-9_]+)\}\}")

_SEGMENT_NEEDLES = (
    "segment",
    "brand",
    "product line",
    "store",
    "revenue",
    "omnichannel",
    "private label",
    "own brand",
    "end-market",
    "repair",
    "remodel",
    "new construction",
)
_DEBT_NEEDLES = (
    "senior note",
    "term loan",
    "credit facility",
    "revolver",
    "maturity",
    "covenant",
    "lease",
    "interest",
    "funded debt",
    "indenture",
    "refinanc",
)
_RISK_NEEDLES = (
    "covenant",
    "union",
    "wage",
    "regulation",
    "leverage",
    "refinanc",
    "tariff",
    "litigation",
    "cyber",
    "supply chain",
)


def _is_nan(val: Any) -> bool:
    try:
        return math.isnan(float(val))
    except (TypeError, ValueError):
        return False


def fmt_x(val: Any) -> str:
    if val is None or val == "" or _is_nan(val):
        return "N/A"
    if isinstance(val, str):
        s = val.strip()
        if s.endswith("x") or s in {"N/A", "N/M", "—"}:
            return s
        val = s
    try:
        return f"{float(val):.1f}x"
    except (TypeError, ValueError):
        return "N/A"


def fmt_pct(val: Any) -> str:
    """Format a rate. Values in (1, 100] are treated as percent points, not decimals."""
    if val is None or val == "" or _is_nan(val):
        return "N/A"
    if isinstance(val, str):
        s = val.strip()
        if s.endswith("%") or s in {"N/A", "N/M", "—"}:
            return s
        val = s
    try:
        v = float(val)
    except (TypeError, ValueError):
        return "N/A"
    # Unit-multiplication error: 2.15 stored as percent-points instead of 0.0215
    if 1.0 < abs(v) <= 100.0:
        v = v / 100.0
    if abs(v) > 1.5:
        return "N/M"
    return f"{v * 100:.1f}%"


def clean_roic(roic_val: Any, invested_capital: Any = None) -> str:
    """ROIC with buyback / negative-equity distortion clamp."""
    del invested_capital  # reserved for invested-capital override
    if roic_val is None or roic_val == "" or _is_nan(roic_val):
        return "N/A"
    if isinstance(roic_val, str):
        s = roic_val.strip()
        if "distortion" in s.lower() or s in {"N/A", "N/M", "—"}:
            return s
        if s.endswith("%"):
            try:
                roic_val = float(s[:-1]) / 100.0
            except (TypeError, ValueError):
                return s
    try:
        v = float(roic_val)
    except (TypeError, ValueError):
        return "N/A"
    # Decimal (0.18) vs already-percent (18)
    pct = v * 100.0 if abs(v) <= 1.5 else v
    if pct > 100.0 or pct < -50.0:
        return "N/M (Capital Base Distortion)"
    return f"{pct:.1f}%"


def clean_sec_block(text: str) -> str:
    if not text:
        return "Data not available in filing extracts."
    cleaned = clean_sec_text(text)
    cleaned = re.sub(
        r"(?is)cautionary statement.*?forward-looking.*?(?:\n\n|\Z)",
        "",
        cleaned,
    )
    cleaned = re.sub(r"(?i)item\s+[0-9][a-z]?\.\s*", "", cleaned)
    cleaned = re.sub(r"(\w+)\s*---\s*(\w+)", r"\1\2", cleaned)
    cleaned = cleaned.strip()
    return cleaned or "Data not available in filing extracts."


_DEBT_KEEP = re.compile(
    r"(?i)\b(senior notes?|credit facility|credit facilities|revolving|maturity|maturit"
    r"|coupon|interest rate|indenture|term loan|lease|liquidity|commercial paper"
    r"|funded debt|principal|unsecured|secured notes?)\b"
)
_DEBT_DROP = re.compile(
    r"(?i)\b(oecd|pillar\s*(?:two|2)|global minimum tax|inclusive framework"
    r"|base erosion|qualified domestic minimum)\b"
)


def clean_debt_block(text: str) -> str:
    """Keep coupons, facilities, and maturities; drop OECD tax and generic M&A footnotes."""
    cleaned = clean_sec_block(text)
    if cleaned.startswith("Data not available"):
        return cleaned
    keep: list[str] = []
    for para in re.split(r"\n{2,}", cleaned):
        low = para.lower()
        if _DEBT_DROP.search(low):
            continue
        ma_only = bool(re.search(r"\b(acquisition|acquired|merger|tuck-in)\b", low)) and not _DEBT_KEEP.search(low)
        if ma_only:
            continue
        keep.append(para.strip())
    return "\n\n".join(p for p in keep if p).strip() or cleaned


def extract_segment_names(text: str) -> list[str]:
    """Pull reportable segment names from an Item 1 / MD&A extract."""
    if not text:
        return []
    names: list[str] = []
    patterns = (
        r"(?i)reportable segments?(?:\s+are|\s+were|:)\s+([^\n.]{8,400})",
        r"(?i)operating segments?(?:\s+are|\s+were|:)\s+([^\n.]{8,400})",
        r"(?i)consist(?:s|ed) of (?:two|three|four|five|\d+) (?:reportable )?segments?[:,]?\s+([^\n.]{8,400})",
    )
    for pat in patterns:
        m = re.search(pat, text)
        if not m:
            continue
        chunk = re.split(r"\b(?:respectively|as follows|which)\b", m.group(1), maxsplit=1, flags=re.I)[0]
        for part in re.split(r",|\band\b|&", chunk):
            name = re.sub(r"[^A-Za-z0-9 /&+-]+", "", part).strip(" -/")
            if 2 < len(name) < 48 and name.lower() not in {"the", "our", "its", "segment", "segments"}:
                names.append(name)
        if names:
            break
    if not names:
        skip = {"reportable", "operating", "business", "this", "each", "our", "the"}
        for m in re.finditer(r"(?i)\b(?:the\s+)?([A-Z][A-Za-z0-9& /-]{2,40})\s+segment\b", text):
            name = m.group(1).strip()
            if name.lower() not in skip:
                names.append(name)
    out: list[str] = []
    seen: set[str] = set()
    for n in names:
        key = n.lower()
        if key not in seen:
            seen.add(key)
            out.append(n)
    return out[:8]


def extract_segment_rows(text: str) -> list[dict[str, str]]:
    """Names plus any disclosed mix %, margin, and nearby product/driver language."""
    if not text:
        return []
    names = extract_segment_names(text)
    contrib = re.finditer(
        r"(?i)([A-Z][A-Za-z0-9 &/+-]{2,40}?)\s+"
        r"(?:segment|business(?: line)?|operations?)?\s*"
        r".{0,90}?(?:accounted for|contributed|represented|comprised|was)\s+"
        r"(?:approximately\s+)?(\d+(?:\.\d+)?)\s*%",
        text,
    )
    extra_shares: dict[str, str] = {}
    for m in contrib:
        extra_shares[m.group(1).strip()] = f"{float(m.group(2)):.1f}%"
        if m.group(1).strip() not in names:
            names.append(m.group(1).strip())
    mix = re.finditer(
        r"(?i)([A-Z][A-Za-z0-9 &/+-]{2,40}?)\s+(\d+(?:\.\d+)?)\s*%\s+"
        r"(?:of\s+)?(?:net\s+)?(?:sales|revenue)",
        text,
    )
    for m in mix:
        name = m.group(1).strip()
        extra_shares[name] = f"{float(m.group(2)):.1f}%"
        if name not in names:
            names.append(name)
    names = names[:8]
    rows: list[dict[str, str]] = []
    for name in names:
        window = ""
        idx = text.lower().find(name.lower())
        if idx >= 0:
            window = text[max(0, idx - 80) : idx + 360]
        share = extra_shares.get(name, "")
        if not share:
            sm = re.search(r"(\d+(?:\.\d+)?)\s*%", window)
            if sm:
                share = f"{float(sm.group(1)):.1f}%"
        mm = re.search(r"(?i)operating margin(?: of| was|:)?\s*(\d+(?:\.\d+)?)\s*%", window)
        if not mm:
            mm = re.search(r"(?i)margin of\s*(\d+(?:\.\d+)?)\s*%", window)
        products = ""
        pm = re.search(
            r"(?i)(?:includes?|including|compris(?:es|ing)|products?(?: include)?)\s+([^.]{8,80})",
            window,
        )
        if pm:
            products = re.sub(r"\s+", " ", pm.group(1)).strip(" ,;")
        drivers = ""
        dm = re.search(
            r"(?i)(\d+(?:\.\d+)?\s*(?:MW|GW|EH/s|PH/s|\$/kWh|kWh)|hashrate|utilization|contracted|lease)",
            window,
        )
        if dm:
            drivers = dm.group(0)
        if not drivers:
            gm = re.search(
                r"(?i)((?:electrification|autonomy|ADAS|software-defined|SDV|"
                r"aftermarket|content per vehicle|EV|hybrid|connectivity|"
                r"harsh.environment|utilization|contracted)[^.]{0,80})",
                window,
            )
            if gm:
                drivers = re.sub(r"\s+", " ", gm.group(1)).strip(" ,;")
        if not products:
            clause = re.sub(re.escape(name), "", window, flags=re.I)
            clause = re.sub(r"\s+", " ", clause).strip(" -:;,.")
            if len(clause) >= 12:
                products = clause[:90].rstrip(" ,;")
        pricing = ""
        pm2 = re.search(
            r"(?i)((?:pricing|pass-through|commodity|copper|gross margin|"
            r"operating margin|R&D|aftermarket)[^.]{0,70})",
            window,
        )
        if pm2:
            pricing = re.sub(r"\s+", " ", pm2.group(1)).strip(" ,;")
        rows.append(
            {
                "name": name,
                "products": products,
                "share": share,
                "margin": f"{float(mm.group(1)):.1f}%" if mm else "",
                "drivers": drivers,
                "pricing": pricing,
            }
        )
    return rows


def _seg_cell(*parts: Any, fallback: str = "") -> str:
    for p in parts:
        s = str(p or "").strip()
        if s and s not in {"—", "-", "N/A", "Not disclosed", "Not Disclosed"}:
            return re.sub(r"\s+", " ", s)
    return fallback


def format_segment_table(
    names: list[Any] | None = None,
    op_margin: str = "",
) -> str:
    lines = [
        "| Reportable Segment | Core Product Lines & Offerings | Secular / Industry Growth Driver | Margin / Pricing Dynamics |",
        "| :--- | :--- | :--- | :--- |",
    ]
    rows: list[dict[str, str]] = []
    for item in names or []:
        if isinstance(item, dict):
            rows.append(item)
        elif isinstance(item, str) and item.strip():
            rows.append({"name": item.strip(), "products": "", "share": "", "margin": "", "drivers": "", "pricing": ""})
    if rows:
        for r in rows:
            name = _seg_cell(r.get("name"), fallback="Consolidated operations")
            share = r.get("share") or ""
            products = _seg_cell(
                r.get("products"),
                fallback=f"{name} product lines as described in the segment extract",
            )
            if share and share not in products:
                products = f"{products} ({share} of sales)" if products else f"{share} of sales"
            drivers = _seg_cell(
                r.get("drivers"),
                fallback=f"End-market demand and content mix in {name}",
            )
            margin = _seg_cell(
                r.get("pricing"),
                f"Operating margin {r.get('margin')}" if r.get("margin") else "",
                fallback=(
                    f"Company-level operating margin {op_margin}"
                    if op_margin
                    else f"Margin and pricing mix for {name} as disclosed in MD&A"
                ),
            )
            lines.append(f"| **{name}** | {products} | {drivers} | {margin} |")
    else:
        margin = _seg_cell(
            f"Company-level operating margin {op_margin}" if op_margin else "",
            fallback="Company-level margin mix as disclosed in MD&A",
        )
        lines.append(
            f"| **Consolidated operations** | Company-level product mix from the segment extract | "
            f"Industry demand at the consolidated level | {margin} |"
        )
    return "\n".join(lines)


def _peer_comps_table(rows: list[dict[str, Any]]) -> str:
    lines = [
        "| Ticker | Company Name | EV / Sales | EV / EBITDA | P / E | ND / EBITDA | ROIC |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    if not rows:
        lines.append("| — | — | N/A | N/A | N/A | N/A | N/A |")
        return "\n".join(lines)
    for row in rows:
        lines.append(
            "| {t} | {n} | {es} | {ev} | {pe} | {nd} | {ro} |".format(
                t=row.get("TICKER") or row.get("ticker") or "—",
                n=(row.get("COMPANY") or row.get("name") or "—")[:28],
                es=row.get("EV_SALES") or "N/A",
                ev=row.get("EV_EBITDA") or "N/A",
                pe=row.get("P_E") or "N/A",
                nd=row.get("ND_EBITDA") or "N/A",
                ro=row.get("ROIC") or "N/A",
            )
        )
    return "\n".join(lines)


def sanitize_equity_payload(data: dict[str, Any]) -> dict[str, Any]:
    """
    Sanitize raw numbers, clamp distorted accounting metrics,
    format floating decimals, and route SEC text cleanly.
    Run this before substituting into the Gemini master prompt.
    """
    clean_data = copy.deepcopy(data)

    comps = clean_data.get("PEER_COMPS_DATA")
    if isinstance(comps, list):
        for row in comps:
            if not isinstance(row, dict):
                continue
            ev = row.get("EV_EBITDA", row.get("ev_to_ebitda"))
            es = row.get("EV_SALES", row.get("ev_to_sales"))
            pe = row.get("P_E", row.get("pe"))
            fy = row.get("FCF_YIELD", row.get("fcf_yield"))
            nd = row.get("ND_EBITDA", row.get("net_debt_to_ebitda"))
            ro = row.get("ROIC", row.get("roic"))
            row["EV_EBITDA"] = fmt_x(ev)
            row["EV_SALES"] = fmt_x(es)
            row["P_E"] = fmt_x(pe)
            row["FCF_YIELD"] = fmt_pct(fy)
            row["ND_EBITDA"] = fmt_x(nd)
            row["ROIC"] = clean_roic(ro)
            if "TICKER" not in row and row.get("ticker"):
                row["TICKER"] = row["ticker"]
            if "COMPANY" not in row and row.get("name"):
                row["COMPANY"] = row["name"]
        clean_data["PEER_COMPS_DATA"] = comps
        clean_data["PEER_COMPS_TABLE"] = _peer_comps_table(comps)

    clean_data["SEC_SEGMENTS_CLEAN"] = clean_sec_block(
        str(clean_data.get("SEC_SEGMENTS_RAW") or clean_data.get("SEC_SEGMENTS_CLEAN") or "")
    )
    clean_data["SEC_DEBT_CLEAN"] = clean_debt_block(
        str(clean_data.get("SEC_DEBT_RAW") or clean_data.get("SEC_DEBT_CLEAN") or "")
    )
    clean_data["SEC_RISKS_CLEAN"] = clean_sec_block(
        str(clean_data.get("SEC_RISKS_RAW") or clean_data.get("SEC_RISKS_CLEAN") or "")
    )
    if clean_data.get("SEC_FILINGS_EXTRACT"):
        clean_data["SEC_FILINGS_EXTRACT"] = clean_sec_text(str(clean_data["SEC_FILINGS_EXTRACT"]))

    if "ROIC" in clean_data:
        clean_data["ROIC"] = clean_roic(clean_data.get("ROIC"))
    if not clean_data.get("SEGMENT_TABLE"):
        seg_text = str(clean_data.get("SEC_SEGMENTS_CLEAN") or "")
        clean_data["SEGMENT_TABLE"] = format_segment_table(
            extract_segment_rows(seg_text) or extract_segment_names(seg_text),
            str(clean_data.get("OPERATING_MARGIN") or "—"),
        )
    return clean_data


def _money(v: Any) -> str:
    if v is None:
        return "—"
    try:
        v = float(v)
    except (TypeError, ValueError):
        return str(v)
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
        return str(v)


def _price(v: Any) -> str:
    if v is None:
        return "—"
    try:
        return f"${float(v):.2f}"
    except (TypeError, ValueError):
        return str(v)


def _clip(text: str, n: int) -> str:
    text = (text or "").strip()
    if len(text) <= n:
        return text
    return text[: n - 1].rstrip() + "…"


def load_master_prompt(prompt_id: str = "memo") -> str:
    path = EQUITY_PROMPT_PATH if prompt_id == "equity" else PROMPT_PATH
    if path.exists():
        return path.read_text(encoding="utf-8")
    raise FileNotFoundError(f"Missing master prompt: {path}")


def format_peer_group(peers: Any) -> str:
    if isinstance(peers, str):
        s = peers.strip()
        if s and s not in {"[]", "n/a", "None"}:
            return s
        return ""
    if isinstance(peers, (list, tuple)):
        names = [str(p).strip().upper() for p in peers if str(p).strip()]
        return ", ".join(names)
    return ""


def resolve_peer_group(
    peers_obj: dict[str, Any] | None,
    *,
    ticker: str,
    sector: str | None = None,
    industry: str | None = None,
) -> str:
    from src.peers import suggest_peers

    listed = format_peer_group((peers_obj or {}).get("peers"))
    if listed:
        return listed
    mapped = suggest_peers(ticker, sector=sector, industry=industry)
    if mapped:
        return ", ".join(mapped)
    return ", ".join(DEFAULT_PEER_FALLBACK)


def _route_sec_raw(sections: dict[str, Any] | None) -> dict[str, str]:
    """Split 10-K extracts into segment vs debt vs risk windows for section routing."""
    from src.associate_engine import _windows, strip_boilerplate

    sec = sections or {}
    item1 = strip_boilerplate(sec.get("item_1") or "")
    item7 = strip_boilerplate(sec.get("item_7") or "")
    item1a = strip_boilerplate(sec.get("item_1a") or "")
    notes = strip_boilerplate(sec.get("debt_notes") or "")
    segments = "\n\n".join(
        p
        for p in (
            _windows(item1, _SEGMENT_NEEDLES),
            _windows(item7, ("segment", "brand", "price", "volume", "mix", "gross margin", "operating income")),
        )
        if p.strip()
    )
    debt = "\n\n".join(
        p
        for p in (
            _windows(item7, _DEBT_NEEDLES),
            _windows(notes, _DEBT_NEEDLES) if notes else "",
            notes[:4000] if notes else "",
        )
        if p.strip()
    )
    risks = _windows(item1a, _RISK_NEEDLES)
    return {
        "SEC_SEGMENTS_RAW": _clip(segments, 10_000),
        "SEC_DEBT_RAW": _clip(debt, 8_000),
        "SEC_RISKS_RAW": _clip(risks, 6_000),
    }


def _peer_comps_data(peers: dict[str, Any] | None) -> list[dict[str, Any]]:
    rows_out: list[dict[str, Any]] = []
    for r in (peers or {}).get("rows") or []:
        rows_out.append(
            {
                "TICKER": r.get("ticker"),
                "COMPANY": r.get("name"),
                "EV_EBITDA": r.get("ev_to_ebitda"),
                "EV_SALES": r.get("ev_to_sales"),
                "P_E": r.get("pe"),
                "FCF_YIELD": r.get("fcf_yield"),
                "ND_EBITDA": r.get("net_debt_to_ebitda"),
                "ROIC": r.get("roic"),
            }
        )
    med = (peers or {}).get("median") or {}
    if med and rows_out:
        rows_out.append(
            {
                "TICKER": "Peer Median",
                "COMPANY": "",
                "EV_EBITDA": med.get("ev_to_ebitda"),
                "EV_SALES": med.get("ev_to_sales"),
                "P_E": med.get("pe"),
                "FCF_YIELD": med.get("fcf_yield"),
                "ND_EBITDA": med.get("net_debt_to_ebitda"),
                "ROIC": med.get("roic"),
            }
        )
    return rows_out


def _sec_extract(sections: dict[str, Any] | None) -> str:
    sec = sections or {}
    parts: list[str] = []
    for key, label, cap in (
        ("item_1", "Item 1 — Business", 12_000),
        ("item_1a", "Item 1A — Risk Factors", 6_000),
        ("item_7", "Item 7 — MD&A", 12_000),
    ):
        body = clean_sec_text(sec.get(key) or "")
        if body:
            parts.append(f"### {label}\n{_clip(body, cap)}")
    return "\n\n".join(parts) if parts else "Not disclosed"


def _transcripts(web: dict[str, Any] | None) -> str:
    from src.associate_engine import transcripts_corpus

    blob = clean_sec_text(transcripts_corpus(web, max_chars=10_000))
    return blob or "Not disclosed"


def _financials(fund: dict[str, Any] | None) -> str:
    fund = fund or {}
    snap = fund.get("snapshot") or {}
    ratios = fund.get("ratios") or {}
    growth = fund.get("growth") or {}
    hist = fund.get("history") or {}
    lines = [
        f"Revenue {_money(fund.get('revenue'))}; EBITDA {_money(fund.get('ebitda'))}; "
        f"EBIT {_money(fund.get('operating_income'))}; FCF {_money(fund.get('free_cash_flow'))}",
        f"Op. margin {_pct(fund.get('operating_margin') or ratios.get('operating_margin'))}; "
        f"FCF yield {fmt_pct(ratios.get('fcf_yield'))}; ROIC {clean_roic(ratios.get('roic'))}",
        f"Rev YoY {_pct(growth.get('latest_revenue_yoy'))}; FCF YoY {_pct(growth.get('latest_fcf_yoy'))}; "
        f"Rev CAGR {_pct(growth.get('revenue_cagr'))}",
        f"Mkt cap {_money(fund.get('market_cap'))}; EV {_money(snap.get('enterprise_value'))}",
    ]
    ni_hist = hist.get("net_income") or []
    fcf_hist = hist.get("free_cash_flow") or []
    if ni_hist or fcf_hist:
        lines.append("Historical NI vs FCF (newest first):")
        for i in range(min(4, max(len(ni_hist), len(fcf_hist)))):
            ni = ni_hist[i] if i < len(ni_hist) else {}
            fc = fcf_hist[i] if i < len(fcf_hist) else {}
            lines.append(
                f"  {ni.get('period') or fc.get('period')}: "
                f"NI={_money(ni.get('value'))}, FCF={_money(fc.get('value'))}"
            )
    return "\n".join(lines)


def _capital(fund: dict[str, Any] | None) -> str:
    cap = (fund or {}).get("capital_structure") or {}
    ratios = (fund or {}).get("ratios") or {}
    return (
        f"Total debt {_money(cap.get('total_debt'))}; funded debt {_money(cap.get('funded_debt'))}; "
        f"ASC 842 leases {_money(cap.get('lease_liabilities'))}; cash {_money(cap.get('cash'))}\n"
        f"Reported ND {_money(cap.get('net_debt'))} ({fmt_x(cap.get('net_debt_to_ebitda'))} EBITDA); "
        f"funded ND {_money(cap.get('funded_net_debt'))} ({fmt_x(cap.get('funded_net_debt_to_ebitda'))}); "
        f"DCF uses funded ND: {cap.get('use_funded_net_debt_for_dcf')}\n"
        f"D/E {ratios.get('debt_to_equity')}; WC {_money(cap.get('working_capital'))}; "
        f"current ratio {cap.get('current_ratio')}; book equity {_money(cap.get('book_equity'))}\n"
        f"Interest expense {_money(cap.get('interest_expense'))}; "
        f"interest coverage {cap.get('interest_coverage')}; "
        f"effective tax {ratios.get('effective_tax_rate') or cap.get('effective_tax_rate')}; "
        f"dividend yield {ratios.get('dividend_yield')}"
    )


def _street(fund: dict[str, Any] | None, earnings: dict[str, Any] | None) -> str:
    snap = (fund or {}).get("snapshot") or {}
    lines = [
        f"Recommendation {snap.get('recommendation') or '—'}; "
        f"mean target {_price(snap.get('target_mean_price'))}",
        f"52w {snap.get('fifty_two_week_low')} – {snap.get('fifty_two_week_high')}; beta={snap.get('beta')}",
    ]
    if earnings:
        lines.append(f"Next earnings: {earnings.get('next_earnings') or 'unconfirmed'}")
        for r in (earnings.get("rows") or [])[:4]:
            lines.append(
                f"  {r.get('date')}: est={r.get('eps_estimate')} act={r.get('eps_actual')} "
                f"move={r.get('one_day_move')}"
            )
    return "\n".join(lines)


def _valuation_pack(
    valuation: dict[str, Any] | None,
    multiples: dict[str, Any] | None,
    peers: dict[str, Any] | None,
    altman: dict[str, Any] | None,
    scenario_ranges: dict[str, Any] | None,
) -> str:
    parts: list[str] = []
    if valuation:
        wacc = valuation.get("wacc_build") or {}
        if wacc:
            parts.append(
                f"WACC build: Rf={wacc.get('rf')} beta={wacc.get('beta')} ERP={wacc.get('erp')} "
                f"r_e={wacc.get('cost_of_equity')} r_d={wacc.get('pre_tax_cost_of_debt')} "
                f"tax={wacc.get('effective_tax_rate')} r_d_after={wacc.get('after_tax_cost_of_debt')} "
                f"E/V={wacc.get('equity_weight')} D/V={wacc.get('debt_weight')} WACC={wacc.get('wacc')}"
            )
        parts.append(
            f"DCF method={valuation.get('method')} net_debt_basis={valuation.get('net_debt_basis')} "
            f"shares={valuation.get('shares')} net_debt={_money(valuation.get('net_debt'))}"
        )
        for note in valuation.get("lease_notes") or []:
            parts.append(f"Lease note: {note}")
        for k, sc in (valuation.get("scenarios") or {}).items():
            p = sc.get("params") or {}
            br = sc.get("bridge") or {}
            path = sc.get("growth_path") or []
            fade = ""
            if len(path) >= 2:
                fade = f" fade={float(path[0])*100:.1f}%→{float(path[-1])*100:.1f}%"
            tv_s = sc.get("tv_share_of_ev")
            tv_note = f" tv_share={float(tv_s)*100:.1f}%" if tv_s is not None else ""
            if sc.get("tv_capped_at_75pct"):
                tv_note += " (capped 75%)"
            parts.append(
                f"DCF {k}: g={p.get('revenue_growth')}{fade} ufcf_m={p.get('fcf_margin')} "
                f"wacc={p.get('wacc')} term_g={p.get('terminal_growth')} "
                f"EV={_money(sc.get('enterprise_value'))} equity_pub={_money(sc.get('equity_value'))} "
                f"px={_price(sc.get('share_price'))} floor={br.get('option_floor_applied')} "
                f"exit_mult={sc.get('implied_exit_multiple')}{tv_note}"
            )
        base_br = ((valuation.get("scenarios") or {}).get("base") or {}).get("bridge") or {}
        if base_br:
            parts.append(
                "EV→equity base: "
                f"PV UFCF {_money(base_br.get('pv_explicit_ufcf'))} + PV TV "
                f"{_money(base_br.get('pv_terminal_value'))} = EV {_money(base_br.get('enterprise_value'))}; "
                f"less ND {_money(base_br.get('less_net_debt'))} → raw "
                f"{_money(base_br.get('equity_value_raw'))} → published "
                f"{_money(base_br.get('equity_value_published'))} / {_price(base_br.get('share_price'))}"
            )
        sens = valuation.get("sensitivity") or []
        if sens:
            parts.append("3x3 sensitivity (growth ±20% × UFCF margin ±150bps):")
            for row in sens:
                parts.append(
                    f"  {row.get('growth_case')} / {row.get('margin_case')}: "
                    f"{_price(row.get('share_price'))} ({_pct(row.get('upside_vs_spot'))})"
                )
    if multiples:
        for k, sc in (multiples.get("scenarios") or {}).items():
            parts.append(
                f"Multiples {k}: metric={_money(sc.get('ebitda') or sc.get('metric'))} "
                f"mult={sc.get('multiple')} px={_price(sc.get('share_price'))}"
            )
    if peers:
        med = peers.get("median") or {}
        if med:
            parts.append(
                f"Peer median: EV/EBITDA={fmt_x(med.get('ev_to_ebitda'))} P/E={fmt_x(med.get('pe'))} "
                f"FCF yld={fmt_pct(med.get('fcf_yield'))} ND/EBITDA={fmt_x(med.get('net_debt_to_ebitda'))} "
                f"ROIC={clean_roic(med.get('roic'))}"
            )
        for r in (peers.get("rows") or [])[:8]:
            parts.append(
                f"Peer {r.get('ticker')} ({r.get('name')}): EV/EBITDA={fmt_x(r.get('ev_to_ebitda'))} "
                f"P/E={fmt_x(r.get('pe'))} FCF yld={fmt_pct(r.get('fcf_yield'))} "
                f"ND/EBITDA={fmt_x(r.get('net_debt_to_ebitda'))} ROIC={clean_roic(r.get('roic'))}"
            )
    if altman and (altman.get("ok") or altman.get("z") is not None):
        parts.append(
            f"Altman Z={altman.get('z')} zone={altman.get('zone')} model={altman.get('primary_model')}"
        )
    if scenario_ranges:
        parts.append(f"Scenario mid={scenario_ranges.get('expected_mid')}")
    return "\n".join(parts) if parts else "Not disclosed"


def _ev_share(amount: Any, ev: Any) -> str:
    try:
        a = float(amount)
        e = float(ev)
        if e <= 0:
            return "N/A"
        return f"{(a / e) * 100:.1f}%"
    except (TypeError, ValueError):
        return "N/A"


def _debt_stack_table(fund: dict[str, Any] | None) -> str:
    fund = fund or {}
    cap = fund.get("capital_structure") or {}
    snap = fund.get("snapshot") or {}
    ev = snap.get("enterprise_value") or fund.get("enterprise_value")
    cash = cap.get("cash")
    funded = cap.get("funded_debt")
    leases = cap.get("lease_liabilities")
    total = None
    try:
        total = (funded or 0.0) + (leases or 0.0)
    except TypeError:
        total = None
    lines = [
        "| Capital Structure Element | Amount ($M / $B) | % of Total EV | Notes & Interest Profile |",
        "| :--- | :--- | :--- | :--- |",
        f"| Cash & Cash Equivalents | {_money(cash)} | {_ev_share(cash, ev)} | Unrestricted liquidity |",
        f"| Funded Financial Debt | {_money(funded)} | {_ev_share(funded, ev)} | Senior notes & credit facilities |",
        f"| ASC 842 Lease Liabilities | {_money(leases)} | {_ev_share(leases, ev)} | Capitalized operating leases |",
        f"| **Total Debt Stack** | **{_money(total)}** | **{_ev_share(total, ev)}** | — |",
        f"| **Funded Net Debt / Reported Net Debt** | **{_money(cap.get('funded_net_debt'))} / {_money(cap.get('net_debt'))}** | — | "
        f"**{fmt_x(cap.get('funded_net_debt_to_ebitda'))} / {fmt_x(cap.get('net_debt_to_ebitda'))} EBITDA** |",
    ]
    return "\n".join(lines)


def _cash_burn_note(fund: dict[str, Any] | None, valuation: dict[str, Any] | None) -> str:
    fund = fund or {}
    ebitda = fund.get("ebitda")
    fcf = fund.get("free_cash_flow")
    bits: list[str] = []
    try:
        if ebitda is not None and float(ebitda) <= 0:
            bits.append(f"Trailing EBITDA is negative ({_money(ebitda)}).")
    except (TypeError, ValueError):
        pass
    try:
        if fcf is not None and float(fcf) <= 0:
            bits.append(f"Trailing FCF is negative ({_money(fcf)}).")
    except (TypeError, ValueError):
        pass
    dcf0 = ((valuation or {}).get("scenarios") or {}).get("base") or {}
    if dcf0.get("share_price") is not None:
        try:
            if float(dcf0["share_price"]) <= 0:
                bits.append(
                    "UFCF DCF prints a $0.00 option floor — 12-month PT must use EV/Sales "
                    "and asset/run-rate multiples, not that floor alone."
                )
        except (TypeError, ValueError):
            pass
    return " ".join(bits) or "Trailing EBITDA/FCF not flagged as cash-burning on this pass."


def _liquidity_runway(fund: dict[str, Any] | None) -> str:
    fund = fund or {}
    cash = (fund.get("capital_structure") or {}).get("cash")
    fcf = fund.get("free_cash_flow")
    try:
        cash_f = float(cash)
        fcf_f = float(fcf)
    except (TypeError, ValueError):
        return "Not disclosed"
    if cash_f <= 0:
        return "Cash balance not disclosed or zero"
    if fcf_f >= 0:
        return "Trailing FCF is not a burn — runway not applicable"
    months = (cash_f / abs(fcf_f)) * 12.0
    return f"{months:.1f} months at trailing FCF burn ({_money(fcf_f)} / year vs cash {_money(cash_f)})"


def _valuation_summary_table(
    fund: dict[str, Any] | None,
    valuation: dict[str, Any] | None,
    blend: dict[str, Any] | None,
    multiples: dict[str, Any] | None = None,
) -> str:
    fund = fund or {}
    blend = blend or {}
    dcf_sc = (valuation or {}).get("scenarios") or {}
    dcf_base = dcf_sc.get("base") or {}
    dcf_bear = dcf_sc.get("bear") or {}
    dcf_bull = dcf_sc.get("bull") or {}
    mul_sc = (multiples or {}).get("scenarios") or {}
    params = dcf_base.get("params") or {}
    wacc = params.get("wacc")
    if wacc is None:
        wacc = ((valuation or {}).get("wacc_build") or {}).get("wacc")
    g = params.get("terminal_growth")
    adaptive = bool(blend.get("adaptive"))
    if adaptive:
        dcf_method = (
            f"5-Year Unlevered DCF (WACC: {_pct(wacc)}, g: {_pct(g)}; "
            "$0 option floor — not used as the sole 12-month PT)"
        )
        pt_method = (
            blend.get("method_note")
            or "Adaptive triangulation: EV/Sales + asset/run-rate (DCF $0 floor excluded)"
        )
        bear_px = (mul_sc.get("bear") or {}).get("share_price") or dcf_bear.get("share_price")
        bull_px = (mul_sc.get("bull") or {}).get("share_price") or dcf_bull.get("share_price")
        bear_up = (mul_sc.get("bear") or {}).get("upside_vs_price")
        bull_up = (mul_sc.get("bull") or {}).get("upside_vs_price")
    else:
        dcf_method = f"5-Year Unlevered DCF (WACC: {_pct(wacc)}, g: {_pct(g)})"
        pt_method = blend.get("method_note") or "Triangulation: 40% DCF + 30% Multiples + 30% Comps"
        bear_px = dcf_bear.get("share_price")
        bull_px = dcf_bull.get("share_price")
        bear_up = dcf_bear.get("upside_vs_price")
        bull_up = dcf_bull.get("upside_vs_price")
    return "\n".join(
        [
            "| Valuation Metric | Value | Implied Upside / Downside | Methodology Description |",
            "| :--- | :--- | :--- | :--- |",
            f"| **Current Spot Price** | {_price(fund.get('price'))} | — | Live market price |",
            f"| **DCF Intrinsic Value (Base)** | {_price(dcf_base.get('share_price'))} | "
            f"{_pct(dcf_base.get('upside_vs_price'))} | {dcf_method} |",
            f"| **12-Month Target Price** | {_price(blend.get('blended'))} | "
            f"{_pct(blend.get('upside'))} | {pt_method} |",
            f"| **Bear / Bull Range** | {_price(bear_px)} – {_price(bull_px)} | "
            f"{_pct(bear_up)} / {_pct(bull_up)} | Downside stress test vs. secular upside case |",
        ]
    )


def _dcf_matrix(
    valuation: dict[str, Any] | None,
    multiples: dict[str, Any] | None = None,
) -> str:
    keys = ("bear", "base", "bull")
    dcf_sc = (valuation or {}).get("scenarios") or {}
    mul_sc = (multiples or {}).get("scenarios") or {}
    method = (multiples or {}).get("method") or ""
    dcf_base_px = (dcf_sc.get("base") or {}).get("share_price")
    use_sales = method in {"ev_sales", "price_to_book"} or (
        dcf_base_px is not None and float(dcf_base_px or 0) <= 0 and bool(mul_sc)
    )

    def up(sc: dict[str, Any]) -> str:
        v = sc.get("upside_vs_price")
        return _pct(v) if v is not None else "N/A"

    if use_sales and mul_sc:
        def anchor(sc: dict[str, Any]) -> str:
            return f"{(multiples or {}).get('metric_label') or 'Revenue'} {_money(sc.get('metric') or sc.get('ebitda'))}"

        def mult_wacc(sc: dict[str, Any]) -> str:
            m = sc.get("multiple")
            w = ((dcf_sc.get(sc.get("label") or "") or {}).get("params") or {}).get("wacc")
            ms = f"{float(m):.1f}x" if m is not None else "N/A"
            ws = _pct(w) if w is not None else "N/A"
            return f"{ms} / {ws}"

        def ev_nd(sc: dict[str, Any]) -> str:
            nd = (valuation or {}).get("net_debt")
            return f"{_money(sc.get('enterprise_value'))} / {_money(nd)}"

        lines = [
            "| Metric | Bear Case | Base Case | Bull Case |",
            "| :--- | :--- | :--- | :--- |",
            "| Operating Metric Anchor | "
            + " | ".join(anchor(mul_sc.get(k) or {}) for k in keys)
            + " |",
            "| Target Multiple / WACC | "
            + " | ".join(mult_wacc(mul_sc.get(k) or {}) for k in keys)
            + " |",
            "| Implied Enterprise Value | "
            + " | ".join(_money((mul_sc.get(k) or {}).get("enterprise_value")) for k in keys)
            + " |",
            "| Less: Net Debt & Leases | "
            + " | ".join(_money((valuation or {}).get("net_debt")) for _ in keys)
            + " |",
            "| **Target Share Price** | "
            + " | ".join(f"**{_price((mul_sc.get(k) or {}).get('share_price'))}**" for k in keys)
            + " |",
            "| **Implied Upside / Downside** | "
            + " | ".join(f"**{up(mul_sc.get(k) or {})}**" for k in keys)
            + " |",
        ]
        return "\n".join(lines)

    def g_pct(sc: dict[str, Any], field: str) -> str:
        if field == "revenue_growth" and sc.get("revenue_cagr") is not None:
            return _pct(sc.get("revenue_cagr"))
        p = sc.get("params") or {}
        return _pct(p.get(field))

    def fade(sc: dict[str, Any]) -> str:
        path = sc.get("growth_path") or []
        if len(path) >= 2:
            return f"Fade: {float(path[0]) * 100:.1f}% → {float(path[-1]) * 100:.1f}%"
        if path:
            return f"Fade: {float(path[0]) * 100:.1f}%"
        return g_pct(sc, "revenue_growth")

    def wacc_g(sc: dict[str, Any]) -> str:
        return f"{g_pct(sc, 'wacc')} / {g_pct(sc, 'terminal_growth')}"

    def ev_nd(sc: dict[str, Any]) -> str:
        nd = (sc.get("bridge") or {}).get("less_net_debt")
        if nd is None:
            nd = (valuation or {}).get("net_debt")
        return f"{_money(sc.get('enterprise_value'))} / {_money(nd)}"

    lines = [
        "| Metric | Bear Case | Base Case | Bull Case |",
        "| :--- | :--- | :--- | :--- |",
        "| Operating Metric Anchor | "
        + " | ".join(fade(dcf_sc.get(k) or {}) for k in keys)
        + " |",
        "| Target Multiple / WACC | "
        + " | ".join(wacc_g(dcf_sc.get(k) or {}) for k in keys)
        + " |",
        "| Implied Enterprise Value | "
        + " | ".join(_money((dcf_sc.get(k) or {}).get("enterprise_value")) for k in keys)
        + " |",
        "| Less: Net Debt & Leases | "
        + " | ".join(_money((dcf_sc.get(k) or {}).get("bridge", {}).get("less_net_debt") or (valuation or {}).get("net_debt")) for k in keys)
        + " |",
        "| **Target Share Price** | "
        + " | ".join(f"**{_price((dcf_sc.get(k) or {}).get('share_price'))}**" for k in keys)
        + " |",
        "| **Implied Upside / Downside** | "
        + " | ".join(f"**{up(dcf_sc.get(k) or {})}**" for k in keys)
        + " |",
    ]
    return "\n".join(lines)


def _sensitivity_grid(
    valuation: dict[str, Any] | None,
    multiples: dict[str, Any] | None = None,
) -> str:
    method = (multiples or {}).get("method") or ""
    mul_sc = (multiples or {}).get("scenarios") or {}
    dcf0 = ((valuation or {}).get("scenarios") or {}).get("base") or {}
    if method in {"ev_sales", "price_to_book"} or (
        dcf0.get("share_price") is not None and float(dcf0.get("share_price") or 0) <= 0 and mul_sc
    ):
        base = mul_sc.get("base") or {}
        metric = base.get("metric") or base.get("ebitda")
        multiple = base.get("multiple")
        nd = (valuation or {}).get("net_debt")
        shares = (valuation or {}).get("shares") or (dcf0.get("bridge") or {}).get("diluted_shares")
        spot = (valuation or {}).get("spot_price")
        try:
            metric_f = float(metric)
            multiple_f = float(multiple)
            shares_f = float(shares)
        except (TypeError, ValueError):
            metric_f = None
        if metric_f and multiple_f and shares_f:
            g_scales = [0.80, 1.00, 1.20]
            m_scales = [0.80, 1.00, 1.20]
            g_labels = ["**Lower Growth Case**", "**Base Growth Case**", "**Higher Growth Case**"]
            lines = [
                "| Top-Line Growth \\ Margin / Multiple | Multiple -20% | Base Multiple | Multiple +20% |",
                "| :--- | :--- | :--- | :--- |",
            ]
            for gi, gs in enumerate(g_scales):
                cells = []
                for ms in m_scales:
                    ev = metric_f * gs * multiple_f * ms
                    eq = ev - float(nd or 0.0)
                    px = max(0.0, eq / shares_f)
                    up = (px / float(spot) - 1.0) if spot not in (None, 0) else None
                    cell = f"{_price(px)} ({_pct(up) if up is not None else 'N/A'})"
                    if gs == 1.0 and ms == 1.0:
                        cell = f"**{cell}**"
                    cells.append(cell)
                lines.append(f"| {g_labels[gi]} | " + " | ".join(cells) + " |")
            return "\n".join(lines)

    rows = (valuation or {}).get("sensitivity") or []
    lookup: dict[tuple[str, str], dict[str, Any]] = {}
    for r in rows:
        lookup[(str(r.get("growth_case") or ""), str(r.get("margin_case") or ""))] = r
    g_labels = [
        ("growth-20%", "**Lower Growth Path**"),
        ("base growth", "**Base Growth Path**"),
        ("growth+20%", "**Higher Growth Path**"),
    ]
    m_keys = ["margin-150bps", "base margin", "margin+150bps"]
    lines = [
        "| Top-Line Growth \\ UFCF Margin | Margin -150 bps | Base Margin | Margin +150 bps |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for gk, glabel in g_labels:
        cells = []
        for mk in m_keys:
            r = lookup.get((gk, mk)) or {}
            px = _price(r.get("share_price"))
            up = _pct(r.get("upside_vs_spot")) if r.get("upside_vs_spot") is not None else "N/A"
            cell = f"{px} ({up})"
            if gk == "base growth" and mk == "base margin":
                cell = f"**{cell}**"
            cells.append(cell)
        lines.append(f"| {glabel} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def _capm_line(valuation: dict[str, Any] | None) -> str:
    w = (valuation or {}).get("wacc_build") or {}
    if not w:
        return "Not disclosed"
    beta = w.get("beta")
    beta_s = f"{float(beta):.2f}x" if beta is not None else "N/A"
    return (
        f"Rf {_pct(w.get('rf'))}, beta {beta_s}, ERP {_pct(w.get('erp'))} → r_e {_pct(w.get('cost_of_equity'))}; "
        f"r_d {_pct(w.get('pre_tax_cost_of_debt'))}, tax {_pct(w.get('effective_tax_rate'))} → "
        f"after-tax {_pct(w.get('after_tax_cost_of_debt'))}; "
        f"E/V {_pct(w.get('equity_weight'))} vs D/V {_pct(w.get('debt_weight'))} → WACC {_pct(w.get('wacc'))}"
    )


def build_engine_inputs(
    ticker: str,
    *,
    fund: dict[str, Any] | None = None,
    sections: dict[str, Any] | None = None,
    web: dict[str, Any] | None = None,
    valuation: dict[str, Any] | None = None,
    multiples: dict[str, Any] | None = None,
    peers: dict[str, Any] | None = None,
    earnings: dict[str, Any] | None = None,
    altman: dict[str, Any] | None = None,
    scenario_ranges: dict[str, Any] | None = None,
) -> dict[str, Any]:
    from src.memo_engine import _blend_target

    fund = fund or {}
    snap = fund.get("snapshot") or {}
    cap = fund.get("capital_structure") or {}
    blend = _blend_target(
        valuation, multiples, scenario_ranges, fund.get("price"), peers=peers, fund=fund
    )
    peer_group = resolve_peer_group(
        peers,
        ticker=ticker,
        sector=snap.get("sector"),
        industry=snap.get("industry"),
    )
    hint = (
        f"Blended PT={_price(blend.get('blended'))} rating={blend.get('rating')} "
        f"upside={_pct(blend.get('upside'))} "
        f"({blend.get('method_note') or 'DCF / multiples / peers'}) "
        f"dcf={_price(blend.get('dcf'))} multiples={_price(blend.get('sotp'))} "
        f"peers={_price(blend.get('peers'))}"
    )
    dcf_sc = (valuation or {}).get("scenarios") or {}
    src_sc = dcf_sc
    if blend.get("adaptive"):
        mul_sc = (multiples or {}).get("scenarios") or {}
        if mul_sc:
            src_sc = mul_sc
    shares = fund.get("shares_outstanding")
    try:
        sh_s = f"{float(shares):,.0f}"
    except (TypeError, ValueError):
        sh_s = str(shares or "—")
    z = None
    zone = "Not disclosed"
    if altman and (altman.get("ok") or altman.get("z") is not None):
        z = altman.get("z")
        zone = str(altman.get("zone") or "Not disclosed")
        try:
            z = f"{float(z):.2f}"
        except (TypeError, ValueError):
            z = str(z)
    routed = _route_sec_raw(sections)
    payload = {
        "COMPANY_NAME": str(fund.get("company_name") or ticker),
        "TICKER": ticker.upper(),
        "SECTOR_INDUSTRY": f"{snap.get('sector') or '—'} / {snap.get('industry') or '—'}",
        "CURRENT_PRICE": _price(fund.get("price")),
        "SHARES_OUTSTANDING": sh_s,
        "CASH_AMOUNT": _money(cap.get("cash")),
        "FUNDED_DEBT_AMOUNT": _money(cap.get("funded_debt")),
        "LEASE_LIABILITIES": _money(cap.get("lease_liabilities")),
        "REPORTED_NET_DEBT": _money(cap.get("net_debt")),
        "REPORTED_ND_EBITDA": fmt_x(cap.get("net_debt_to_ebitda")),
        "FUNDED_NET_DEBT": _money(cap.get("funded_net_debt")),
        "FUNDED_ND_EBITDA": fmt_x(cap.get("funded_net_debt_to_ebitda")),
        "DEBT_STACK_TABLE": _debt_stack_table(fund),
        "FINANCIAL_HISTORICALS": _financials(fund),
        "CAPITAL_STRUCTURE": _capital(fund),
        "STREET_CONSENSUS": _street(fund, earnings),
        "SEC_FILINGS_EXTRACT": _sec_extract(sections),
        "TRANSCRIPTS_SUMMARY": _transcripts(web),
        "PEER_GROUP": peer_group,
        "PEER_COMPS_DATA": _peer_comps_data(peers),
        "ENGINE_VALUATION": _valuation_pack(valuation, multiples, peers, altman, scenario_ranges),
        "ENGINE_RATING_HINT": hint,
        "ROIC": (fund.get("ratios") or {}).get("roic"),
        "ALTMAN_Z_SCORE": z or "Not disclosed",
        "ALTMAN_Z_ZONE": zone,
        "CAPM_WACC_LINE": _capm_line(valuation),
        "VALUATION_SUMMARY_TABLE": _valuation_summary_table(fund, valuation, blend, multiples),
        "DCF_MATRIX": _dcf_matrix(valuation, multiples),
        "SENSITIVITY_GRID": _sensitivity_grid(valuation, multiples),
        "CASH_BURN_NOTE": _cash_burn_note(fund, valuation),
        "LIQUIDITY_RUNWAY": _liquidity_runway(fund),
        "SEGMENT_TABLE": format_segment_table(
            extract_segment_rows(routed.get("SEC_SEGMENTS_RAW") or "")
            or extract_segment_names(routed.get("SEC_SEGMENTS_RAW") or ""),
            _pct(fund.get("operating_margin") or (fund.get("ratios") or {}).get("operating_margin")),
        ),
        "BASE_UPSIDE": _pct((src_sc.get("base") or {}).get("upside_vs_price")),
        "BULL_UPSIDE": _pct((src_sc.get("bull") or {}).get("upside_vs_price")),
        "BEAR_UPSIDE": _pct((src_sc.get("bear") or {}).get("upside_vs_price")),
        **routed,
    }
    return payload


def run_single_memo_pipeline(engine_inputs: dict[str, Any], prompt_id: str = "memo") -> str:
    """
    Render inputs into the selected master prompt for a single-pass LLM run.
    """
    inputs = sanitize_equity_payload(dict(engine_inputs))
    peer = format_peer_group(inputs.get("PEER_GROUP"))
    if not peer:
        inputs["PEER_GROUP"] = ", ".join(DEFAULT_PEER_FALLBACK)
    else:
        inputs["PEER_GROUP"] = peer
    if not inputs.get("PEER_COMPS_TABLE"):
        comps = inputs.get("PEER_COMPS_DATA")
        if isinstance(comps, list):
            inputs["PEER_COMPS_TABLE"] = _peer_comps_table(comps)

    skip = {
        "PEER_COMPS_DATA",
        "SEC_SEGMENTS_RAW",
        "SEC_DEBT_RAW",
        "SEC_RISKS_RAW",
    }
    template = load_master_prompt(prompt_id)
    for k, v in inputs.items():
        if k in skip:
            continue
        template = template.replace(f"{{{{{k}}}}}", str(v if v is not None else "Not disclosed"))
    template = _PLACEHOLDER.sub("Not disclosed", template)
    return template
