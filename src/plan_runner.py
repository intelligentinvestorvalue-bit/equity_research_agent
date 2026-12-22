"""Execute an approved ResearchPlan using registered tools (Phase 2)."""

from __future__ import annotations

import json
import logging
import re
from datetime import datetime, timezone
from typing import Any, Callable

from src.chart_engine import charts_markdown, generate_research_charts
from src.config import OUTPUT_DIR
from src.critique import critique_report
from src.evidence import EvidenceStore
from src.plan_schema import ResearchPlan
from src.quant_engine import format_fundamentals_markdown
from src.research_loop import run_research_loop
from src.thinking import ThinkCb, _noop_think
from src.tools import TOOL_REGISTRY, ToolContext
from src.valuation import format_valuation_markdown
from src.web_engine import format_web_markdown

logger = logging.getLogger(__name__)

ProgressCb = Callable[[str, str], None]


def _noop(stage: str, message: str) -> None:
    logger.info("[%s] %s", stage, message)


def _format_report(plan: ResearchPlan, ctx: ToolContext) -> str:
    fund = ctx.fundamentals or {}
    opts = ctx.options or {}
    ev_by_title = {it.title: it.id for it in ctx.evidence.items()}

    def cite(*titles: str) -> str:
        ids = [ev_by_title[t] for t in titles if t in ev_by_title]
        return f" [{', '.join(ids)}]" if ids else ""

    lines = [
        f"# {plan.ticker} — Planned Research Report",
        "",
        "> Not investment advice. Local research draft only.",
        "",
        f"**Goal:** {plan.goal}",
        f"**Mode:** {plan.mode}",
        f"**Template:** {getattr(plan, 'template', '')}",
        f"**Planner:** {plan.planner_mode}",
        "",
        "## Plan executed",
        "",
    ]
    for sec in plan.enabled_sections():
        lines.append(f"- **{sec.title}** (`{sec.id}`): {', '.join(sec.tools)}")
        if sec.notes:
            lines.append(f"  - {sec.notes}")
    lines.append("")

    if ctx.fundamentals is not None:
        fund_md = format_fundamentals_markdown(
            fund,
            heading="## Fundamentals" + cite(f"{plan.ticker} fundamentals"),
        )
        lines.append(fund_md.rstrip())
        lines.append("")

    # Charts inserted after fundamentals / before valuation when available
    charts_md = getattr(ctx, "_charts_markdown", "") or ""
    if charts_md:
        lines.append(charts_md.rstrip())
        lines.append("")

    if ctx.valuation is not None:
        val_md = format_valuation_markdown(ctx.valuation)
        # Attach citation if present
        cite_bit = cite(f"{plan.ticker} DCF valuation")
        if cite_bit:
            val_md = val_md.replace(
                "## DCF valuation (base / bull / bear)",
                "## DCF valuation (base / bull / bear)" + cite_bit,
                1,
            )
        lines.append(val_md.rstrip())
        lines.append("")

    if ctx.multiples is not None:
        from src.multiples import format_multiples_markdown

        mult_md = ctx.multiples.get("report_markdown") or format_multiples_markdown(ctx.multiples)
        cite_bit = cite(f"{plan.ticker} EV/EBITDA valuation")
        if cite_bit:
            mult_md = mult_md.replace(
                "## Valuation — EV/EBITDA scenarios",
                "## Valuation — EV/EBITDA scenarios" + cite_bit,
                1,
            )
        lines.append(mult_md.rstrip())
        lines.append("")

    if ctx.scenario_ranges is not None:
        from src.scenario_ranges import format_scenario_ranges_markdown

        scen_md = ctx.scenario_ranges.get("report_markdown") or format_scenario_ranges_markdown(
            ctx.scenario_ranges
        )
        cite_bit = cite(f"{plan.ticker} scenario price ranges")
        if cite_bit:
            scen_md = scen_md.replace(
                "## Scenario price ranges (headwinds & tailwinds)",
                "## Scenario price ranges (headwinds & tailwinds)" + cite_bit,
                1,
            )
        lines.append(scen_md.rstrip())
        lines.append("")

    if ctx.altman is not None:
        from src.altman import format_altman_markdown

        alt_md = ctx.altman.get("report_markdown") or format_altman_markdown(ctx.altman)
        cite_bit = cite(f"{plan.ticker} Altman Z-score")
        if cite_bit:
            alt_md = alt_md.replace(
                "## Altman Z-score (medium-term bankruptcy risk)",
                "## Altman Z-score (medium-term bankruptcy risk)" + cite_bit,
                1,
            )
        lines.append(alt_md.rstrip())
        lines.append("")

    if ctx.peers is not None:
        from src.peers import format_peer_comps_markdown

        peer_md = ctx.peers.get("report_markdown") or format_peer_comps_markdown(ctx.peers)
        lines.append(peer_md.rstrip())
        lines.append("")

    if ctx.earnings is not None:
        from src.quant_engine import format_earnings_markdown

        earn_md = ctx.earnings.get("report_markdown") or format_earnings_markdown(ctx.earnings)
        lines.append(earn_md.rstrip())
        lines.append("")

    if ctx.filings_extra is not None:
        from src.sec_engine import format_recent_filings_markdown

        fil_md = ctx.filings_extra.get("report_markdown") or format_recent_filings_markdown(
            ctx.filings_extra
        )
        lines.append(fil_md.rstrip())
        lines.append("")

    if ctx.drivers is not None:
        from src.drivers import format_drivers_markdown

        drv_md = ctx.drivers.get("report_markdown") or format_drivers_markdown(ctx.drivers)
        lines.append(drv_md.rstrip())
        lines.append("")

    if getattr(ctx, "associate", None) is not None and ctx.associate.get("markdown"):
        from src.associate_engine import format_associate_markdown

        # Skip standalone associate dump when the single-pass memo already covers it.
        if not (ctx.memo and ctx.memo.get("markdown")):
            assoc_md = ctx.associate.get("report_markdown") or format_associate_markdown(ctx.associate)
            lines.append(assoc_md.rstrip())
            lines.append("")

    if ctx.memo is not None and ctx.memo.get("markdown"):
        lines.append(ctx.memo["markdown"].rstrip())
        lines.append("")

    if ctx.web is not None:
        # Prefer per-section reports when multiple web passes ran
        if ctx.web_reports:
            for wr in ctx.web_reports:
                sid = wr.get("section_id") or "web"
                lines.append(f"## Web research — {sid}")
                lines.append("")
                body = wr.get("report_markdown") or format_web_markdown(
                    wr, wr.get("summary_markdown") or ""
                )
                # Drop duplicate top heading from format_web_markdown
                body = body.replace("## Web / news research\n\n", "", 1)
                lines.append(body.rstrip())
                lines.append("")
        else:
            web_md = ctx.web.get("report_markdown") or format_web_markdown(
                ctx.web, (ctx.web_summary or {}).get("markdown") or ""
            )
            lines.append(web_md.rstrip())
            lines.append("")

    if ctx.options is not None:
        def _pct(v: Any) -> str:
            try:
                return f"{float(v) * 100:.1f}%" if v is not None else "—"
            except (TypeError, ValueError):
                return "—"

        lines += [
            "## Put opportunities (heuristic)" + cite(f"{plan.ticker} put screen"),
            f"- Expiration: {opts.get('expiration')} (DTE {opts.get('dte')})",
            f"- Candidates: {len(opts.get('candidates') or [])}",
            f"- ATM IV (est.): {_pct(opts.get('current_iv'))}",
            f"- IV rank: {_pct(opts.get('iv_rank'))} ({opts.get('iv_samples') or 0} local samples)",
            f"- HV rank (20d realized): {_pct(opts.get('hv_rank'))}",
            "",
        ]
        for c in (opts.get("candidates") or [])[:10]:
            lines.append(
                f"- Strike {c.get('strike')}: premium {c.get('premium_mid')}, "
                f"ann. return {c.get('annualized_return')}, IV {c.get('iv')}"
            )
        if opts.get("note"):
            lines += ["", f"_Note: {opts.get('note')}_"]
        if opts.get("error"):
            lines += ["", f"**Options error:** {opts['error']}"]
        lines.append("")

    if ctx.sections is not None:
        meta = ctx.sections.get("meta") or {}
        filing_date = meta.get("filing_date") or meta.get("reportDate") or "—"
        form = meta.get("form") or meta.get("form_type") or "10-K"
        accession = meta.get("accession_number") or meta.get("accession") or "—"
        company_meta = meta.get("companyName") or meta.get("entityName") or "—"
        ok = bool(ctx.sections.get("extraction_ok"))
        c1 = int(ctx.sections.get("item_1_chars") or 0)
        c1a = int(ctx.sections.get("item_1a_chars") or 0)
        c7 = int(ctx.sections.get("item_7_chars") or 0)
        lines += [
            "## SEC filing" + cite(f"{plan.ticker} 10-K"),
            f"- Filing: {form} dated {filing_date} for {company_meta}",
            f"- Accession: {accession}",
            f"- Local extraction: {'succeeded' if ok else 'failed or incomplete'} "
            f"(Item 1: {c1:,} chars; Item 1A: {c1a:,} chars; Item 7: {c7:,} chars)",
            "",
        ]
        if not ok or min(c1, c1a, c7) == 0:
            lines.append(
                "- Note: one or more Item sections were empty locally; qualitative blocks may use "
                "**[Web SEC Fallback]** synthesis tagged as such."
            )
            lines.append("")

    # Standalone business overview when memo did not run (or as qualitative companion)
    if ctx.nlp_business and not (ctx.memo and ctx.memo.get("markdown")):
        biz = (ctx.nlp_business.get("markdown") or "").strip()
        if biz and "No Item 1 Business text extracted" not in biz and "No text extracted" not in biz:
            src = (
                "_Source: **[Web SEC Fallback]** after local Item 1 extraction failed._"
                if ctx.nlp_business.get("fallback")
                else "_Source: latest 10-K Item 1 (Business), summarized locally._"
            )
            lines += [
                "## Company setup & business model",
                "",
                re.sub(r"^###\s+Item 1[^\n]*\n+", "", biz, count=1, flags=re.I).strip(),
                "",
                src,
                "",
            ]

    if (ctx.nlp_business or ctx.nlp_1a or ctx.nlp_7) and not (ctx.memo and ctx.memo.get("markdown")):
        from src.nlp_engine import sanitize_public_markdown

        memo_md = ((ctx.memo or {}).get("markdown") or "")
        if "## SEC Qualitative Analysis" in memo_md:
            pass  # already in institutional memo spine
        else:
            lines += ["## SEC Qualitative Analysis (Items 1, 1A, & 7)", ""]
            if ctx.nlp_business:
                md = sanitize_public_markdown((ctx.nlp_business.get("markdown") or "").strip())
                if md and "No text extracted" not in md and "No Item 1 Business text extracted" not in md:
                    lines.append(md)
                    lines.append("")
            if ctx.nlp_1a:
                md = sanitize_public_markdown((ctx.nlp_1a.get("markdown") or "").strip())
                if md and "No text extracted" not in md:
                    lines.append(md)
                    lines.append("")
            if ctx.nlp_7:
                md = sanitize_public_markdown((ctx.nlp_7.get("markdown") or "").strip())
                if md and "No text extracted" not in md:
                    lines.append(md)
                    lines.append("")

    if ctx.errors:
        lines += ["## Run warnings", ""]
        for err in ctx.errors:
            lines.append(f"- {err}")
        lines.append("")

    loop = getattr(ctx, "loop_result", None) or {}
    steps = loop.get("steps") or []
    if steps:
        lines += ["## Research loop (think → act)", ""]
        for i, step in enumerate(steps, start=1):
            lines.append(f"{i}. _{step.get('mode', 'heuristic')}_ — {step.get('thought', '')}")
            for a in step.get("actions") or []:
                lines.append(
                    f"   - act `{a.get('tool')}`: {a.get('reason') or ''} "
                    f"{('· ' + ', '.join(a.get('queries') or [])) if a.get('queries') else ''}"
                )
        lines.append("")

    lines.append(ctx.evidence.citations_markdown())
    return "\n".join(lines)


def run_planned_research(
    plan: ResearchPlan,
    progress: ProgressCb | None = None,
    think: ThinkCb | None = None,
    llm_provider: str = "ollama",
) -> dict[str, Any]:
    from src.llm_providers import normalize_provider, set_llm_provider, reset_llm_provider

    progress = progress or _noop
    think = think or _noop_think
    ticker = plan.ticker.upper().strip()
    started = datetime.now(timezone.utc).isoformat()
    evidence = EvidenceStore()
    plan_queries: list[str] = []
    for sec in plan.enabled_sections():
        plan_queries.extend(sec.queries or [])
    provider = normalize_provider(llm_provider)
    token = set_llm_provider(provider)
    try:
        if provider == "google":
            from src.llm_providers import google_available

            if not google_available():
                progress(
                    "warn",
                    "Google AI selected but GOOGLE_AI_API_KEY / GEMINI_API_KEY is missing — "
                    "narrative sections will use sanitized rule-based prose (no Ollama fallback).",
                )
        return _run_planned_research_inner(
            plan,
            progress=progress,
            think=think,
            ticker=ticker,
            started=started,
            evidence=evidence,
            plan_queries=plan_queries,
            provider=provider,
        )
    finally:
        reset_llm_provider(token)


def _run_planned_research_inner(
    plan: ResearchPlan,
    *,
    progress: ProgressCb,
    think: ThinkCb,
    ticker: str,
    started: str,
    evidence: EvidenceStore,
    plan_queries: list[str],
    provider: str,
) -> dict[str, Any]:
    ctx = ToolContext(
        ticker=ticker,
        evidence=evidence,
        progress=progress,
        plan_assumptions=plan.assumptions.model_dump() if plan.assumptions else None,
        plan_multiples=plan.multiples.model_dump() if getattr(plan, "multiples", None) else None,
        plan_goal=plan.goal or "",
        plan_queries=plan_queries,
        llm_provider=provider,
    )

    think(
        "think",
        f"Executing approved plan for {ticker} ({plan.template}) via LLM provider `{provider}`.",
    )

    ctx.single_pass_memo = any(
        "draft_memo_sections" in (s.tools or []) for s in plan.enabled_sections()
    )
    ctx.plan_template = getattr(plan, "template", "") or ""

    # Run tools section-by-section so search_web can use per-section queries
    from src.job_control import JobCancelled, check_cancelled

    seen: set[str] = set()
    for sec in plan.enabled_sections():
        check_cancelled()
        progress("plan", f"Section: {sec.title}")
        think("act", f"Running section `{sec.id}`: {sec.title}")
        ctx.active_section_id = sec.id
        ctx.active_section_queries = list(sec.queries or [])
        for name in sec.tools:
            check_cancelled()
            # Dedupe non-web tools; allow search_web multiple times
            if name != "search_web" and name in seen:
                continue
            if name != "search_web":
                seen.add(name)
            fn = TOOL_REGISTRY.get(name)
            if not fn:
                ctx.errors.append(f"unknown tool: {name}")
                continue
            try:
                fn(ctx)
            except JobCancelled:
                raise
            except Exception as exc:  # noqa: BLE001
                logger.exception("Tool %s failed", name)
                ctx.errors.append(f"{name}: {exc}")
                think("gap", f"Tool `{name}` failed: {exc}")
    ctx.active_section_id = None
    ctx.active_section_queries = []

    # Iterative gap-fill (Gemini-style think → act)
    check_cancelled()
    loop_result = run_research_loop(plan, ctx, progress=progress, think=think)
    ctx.loop_result = loop_result  # type: ignore[attr-defined]

    check_cancelled()
    progress("charts", "Rendering charts")
    think("act", "Building revenue/FCF, valuation, and peer charts.")
    charts_meta = generate_research_charts(
        ticker,
        ctx.fundamentals,
        ctx.valuation,
        multiples=ctx.multiples,
        peers=ctx.peers,
        scenario_ranges=ctx.scenario_ranges,
        name_tag=getattr(plan, "template", "") or "",
    )
    ctx._charts_markdown = charts_markdown(charts_meta)  # type: ignore[attr-defined]
    think("think", f"Generated {len(charts_meta.get('charts') or [])} chart(s).")

    quant = {
        "fundamentals": ctx.fundamentals,
        "options": ctx.options,
        "earnings": ctx.earnings,
        "peers": {
            "peers": (ctx.peers or {}).get("peers"),
            "rows": (ctx.peers or {}).get("rows"),
            "notes": (ctx.peers or {}).get("notes"),
        }
        if ctx.peers
        else None,
        "drivers": ctx.drivers,
    }
    financials_path = OUTPUT_DIR / f"{ticker}_financials.json"
    financials_path.write_text(
        json.dumps(
            {
                "ticker": ticker,
                "mode": plan.mode,
                "generated_at": started,
                "plan": plan.to_public_dict(),
                "quant": quant,
                "valuation": ctx.valuation,
                "multiples": ctx.multiples,
                "scenario_ranges": {
                    "ok": (ctx.scenario_ranges or {}).get("ok"),
                    "expected_mid": (ctx.scenario_ranges or {}).get("expected_mid"),
                    "scenarios": {
                        k: {
                            "price_low": ((ctx.scenario_ranges or {}).get("scenarios") or {}).get(k, {}).get("price_low"),
                            "price_mid": ((ctx.scenario_ranges or {}).get("scenarios") or {}).get(k, {}).get("price_mid"),
                            "price_high": ((ctx.scenario_ranges or {}).get("scenarios") or {}).get(k, {}).get("price_high"),
                            "probability": ((ctx.scenario_ranges or {}).get("scenarios") or {}).get(k, {}).get("probability"),
                        }
                        for k in ("bear", "base", "bull")
                    },
                    "headwind_count": len((ctx.scenario_ranges or {}).get("headwinds") or []),
                    "tailwind_count": len((ctx.scenario_ranges or {}).get("tailwinds") or []),
                }
                if ctx.scenario_ranges
                else None,
                "memo": {"mode": (ctx.memo or {}).get("mode")} if ctx.memo else None,
                "loop": loop_result,
                "charts": charts_meta,
                "web": {
                    "queries": (ctx.web or {}).get("queries"),
                    "hit_count": (ctx.web or {}).get("hit_count"),
                    "fetched_ok": (ctx.web or {}).get("fetched_ok"),
                    "hits": (ctx.web or {}).get("hits"),
                }
                if ctx.web
                else None,
            },
            indent=2,
            default=str,
        ),
        encoding="utf-8",
    )

    md = _format_report(plan, ctx)
    progress("critique", "Self-critique pass")
    from src.job_control import check_cancelled

    check_cancelled()
    think("think", "Reviewing draft for unsupported claims and fragile assumptions.")
    critique = critique_report(md, plan, ctx)
    md = critique.get("final_markdown") or md
    think(
        "done" if not critique.get("issues") else "gap",
        f"Self-critique ({critique.get('mode')}): {critique.get('issue_count', 0)} issue(s) flagged.",
    )
    report_path = OUTPUT_DIR / f"{ticker}_analysis_report.md"
    report_path.write_text(md, encoding="utf-8")

    # Persist critique alongside financials payload
    try:
        payload = json.loads(financials_path.read_text(encoding="utf-8"))
        payload["critique"] = {
            "mode": critique.get("mode"),
            "issues": critique.get("issues"),
            "issue_count": critique.get("issue_count"),
        }
        financials_path.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")
    except Exception:  # noqa: BLE001
        logger.debug("Could not append critique to financials JSON", exc_info=True)

    sections_meta = None
    if ctx.sections is not None:
        sections_meta = {
            "meta": ctx.sections.get("meta"),
            "item_1_chars": ctx.sections.get("item_1_chars"),
            "item_1a_chars": ctx.sections.get("item_1a_chars"),
            "item_7_chars": ctx.sections.get("item_7_chars"),
            "extraction_ok": ctx.sections.get("extraction_ok"),
            "error": ctx.sections.get("error"),
        }

    nlp_out = None
    if ctx.nlp_business or ctx.nlp_1a or ctx.nlp_7:
        nlp_out = {
            "business_mode": (ctx.nlp_business or {}).get("mode"),
            "item_1a_mode": (ctx.nlp_1a or {}).get("mode"),
            "item_7_mode": (ctx.nlp_7 or {}).get("mode"),
            "ollama_up": nlp_engine_flag(),
            "provider": provider,
        }

    progress("done", "Planned research complete")
    think("done", "Research run finished.")
    return {
        "ticker": ticker,
        "mode": plan.mode,
        "llm_provider": provider,
        "generated_at": started,
        "plan": plan.to_public_dict(),
        "quant": quant,
        "valuation": ctx.valuation,
        "multiples": {
            "ok": (ctx.multiples or {}).get("ok"),
            "scenarios": (ctx.multiples or {}).get("scenarios"),
        }
        if ctx.multiples
        else None,
        "loop": loop_result,
        "critique": {
            "mode": critique.get("mode"),
            "issues": critique.get("issues"),
            "issue_count": critique.get("issue_count"),
        },
        "charts": charts_meta,
        "web": {
            "queries": (ctx.web or {}).get("queries"),
            "hit_count": (ctx.web or {}).get("hit_count"),
            "fetched_ok": (ctx.web or {}).get("fetched_ok"),
            "summary_mode": (ctx.web_summary or {}).get("mode"),
        }
        if ctx.web
        else None,
        "financials_path": str(financials_path),
        "sections": sections_meta,
        "nlp": nlp_out,
        "evidence": evidence.to_list(),
        "report_path": str(report_path),
        "report_markdown": md,
    }


def nlp_engine_flag() -> bool:
    from src.llm_providers import provider_available

    return provider_available()
