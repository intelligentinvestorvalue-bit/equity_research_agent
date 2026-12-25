"""Runner for multi-Gem equity research execution with individual PDF and Word exports."""

from __future__ import annotations

import io
import logging
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from src.config import OUTPUT_DIR
from src.docx_export import markdown_to_docx_bytes
from src.gems import DEFAULT_GEM_MODEL, get_gem, list_gems
from src.job_control import check_cancelled
from src.llm_providers import current_llm_provider, generate, normalize_provider, select_best_google_model
from src.pdf_export import markdown_to_pdf_bytes
from src.quant_engine import fetch_fundamentals
from src.sec_clean import clean_sec_text
from src.sec_engine import fetch_10k_sections
from src.valuation import assumptions_from_fundamentals, run_dcf

logger = logging.getLogger(__name__)

ProgressCb = Callable[[str, str], None]
ThinkCb = Callable[[str, str], None]


def _noop_progress(stage: str, message: str) -> None:
    logger.info("[%s] %s", stage, message)


def _noop_think(kind: str, message: str) -> None:
    logger.info("think/%s: %s", kind, message)


def _collect_context_for_gems(ticker: str, company_name: str = "") -> dict[str, Any]:
    """Fetch live fundamentals, SEC excerpts, valuation metrics once for all Gems."""
    fund: dict[str, Any] = {}
    try:
        fund = fetch_fundamentals(ticker) or {}
    except Exception as exc:  # noqa: BLE001
        logger.warning("Could not fetch fundamentals for %s: %s", ticker, exc)

    resolved_company = company_name.strip() or fund.get("company_name") or ticker

    sec_business = ""
    sec_risks = ""
    try:
        sec_dict = fetch_10k_sections(ticker) or {}
        sec_business = clean_sec_text(sec_dict.get("item_1") or "")[:4000]
        sec_risks = clean_sec_text(sec_dict.get("item_1a") or "")[:3500]
    except Exception as exc:  # noqa: BLE001
        logger.warning("Could not fetch SEC 10-K sections for %s: %s", ticker, exc)

    valuation_summary = ""
    try:
        assump = assumptions_from_fundamentals(fund)
        val = run_dcf(fund, assump) or {}
        if val.get("ok"):
            scenarios = val.get("scenarios") or {}
            bear_p = (scenarios.get("bear") or {}).get("share_price")
            base_p = (scenarios.get("base") or {}).get("share_price")
            bull_p = (scenarios.get("bull") or {}).get("share_price")
            spot = val.get("spot_price") or fund.get("price")
            valuation_summary = (
                (f"- Spot Price: ${spot:.2f}\n" if spot is not None else "")
                + (f"- DCF Bear Case: ${bear_p:.2f}\n" if bear_p is not None else "")
                + (f"- DCF Base Case: ${base_p:.2f}\n" if base_p is not None else "")
                + (f"- DCF Bull Case: ${bull_p:.2f}\n" if bull_p is not None else "")
                + f"- WACC: {val.get('wacc', 0.0)*100:.1f}%\n"
            )
    except Exception as exc:  # noqa: BLE001
        logger.warning("Could not calculate DCF for %s: %s", ticker, exc)

    return {
        "ticker": ticker,
        "company_name": resolved_company,
        "fundamentals": fund,
        "sec_business": sec_business,
        "sec_risks": sec_risks,
        "valuation_summary": valuation_summary,
    }


def _build_gem_user_prompt(
    context: dict[str, Any],
    goal: str = "",
) -> str:
    """Format the comprehensive financial dossier for the Gem to analyze."""
    ticker = context["ticker"]
    company = context["company_name"]
    fund = context.get("fundamentals") or {}
    sec_biz = context.get("sec_business") or "No SEC business description available."
    sec_risk = context.get("sec_risks") or "No SEC risk factors available."
    val_sum = context.get("valuation_summary") or "Valuation model pending."

    price = fund.get("price") or fund.get("current_price") or "N/A"
    rev = fund.get("revenue")
    rev_str = f"${rev:,.0f}" if isinstance(rev, (int, float)) else str(rev or "N/A")
    fcf = fund.get("free_cash_flow")
    fcf_str = f"${fcf:,.0f}" if isinstance(fcf, (int, float)) else str(fcf or "N/A")
    op_margin = fund.get("operating_margin")
    op_margin_str = f"{op_margin*100:.1f}%" if isinstance(op_margin, (int, float)) else "N/A"
    cap_struct = fund.get("capital_structure") or {}
    debt = cap_struct.get("funded_debt") or cap_struct.get("total_debt") or "N/A"
    cash = cap_struct.get("cash") or "N/A"
    debt_str = f"${debt:,.0f}" if isinstance(debt, (int, float)) else str(debt)
    cash_str = f"${cash:,.0f}" if isinstance(cash, (int, float)) else str(cash)

    prompt = f"""# Comprehensive Research Request for {ticker} ({company})

## Target Overview:
- **Ticker**: {ticker}
- **Company Name**: {company}
- **Current Share Price**: ${price if isinstance(price, (int, float)) else price}
- **Revenue (TTM)**: {rev_str}
- **Free Cash Flow (TTM)**: {fcf_str}
- **Operating Margin**: {op_margin_str}
- **Funded Debt**: {debt_str}
- **Cash & Cash Equivalents**: {cash_str}

## Valuation Model Summary:
{val_sum}

## SEC 10-K Business Excerpt:
{sec_biz}

## SEC 10-K Key Risk Disclosures:
{sec_risk}

## User Research Objectives & Focus:
{goal.strip() or f"Execute your complete, institutional analytical mandate for {ticker} ({company}). Provide high-conviction analysis, structured data tables, precise valuation targets, and clear falsification criteria."}

Please generate your complete, institutional-grade research report now following your specialized methodology and persona.
"""
    return prompt


def _cancellable_sleep(seconds: int) -> None:
    for _ in range(max(0, seconds)):
        check_cancelled()
        time.sleep(1)


def _write_reports_zip(job_output_dir: Path, ticker: str, reports: list[dict[str, Any]]) -> None:
    """Build or refresh the combined ZIP archive for all generated reports."""
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        for r in reports:
            for ext in ["md", "pdf", "docx"]:
                fname = f"{ticker}_{r['id']}.{ext}"
                fpath = job_output_dir / fname
                if fpath.is_file():
                    zf.write(fpath, arcname=fname)

    zip_path = job_output_dir / f"{ticker}_all_gem_reports.zip"
    zip_path.write_bytes(zip_buffer.getvalue())


def run_gem_research(
    ticker: str,
    *,
    company_name: str = "",
    selected_gem_ids: list[str] | None = None,
    goal: str = "",
    job_id: str,
    llm_provider: str | None = None,
    model: str | None = None,
    progress: ProgressCb | None = None,
    think: ThinkCb | None = None,
    on_partial_result: Callable[[dict[str, Any]], None] | None = None,
    max_rounds: int = 10,
    existing_completed_reports: dict[str, dict[str, Any]] | None = None,
    already_emailed_ids: set[str] | None = None,
) -> dict[str, Any]:
    """
    Executes deep research for each selected Gem using a single reusable browser
    session per round (fresh isolated tab per Gem). After each round, emails all
    newly completed PDFs immediately and retries any failed Gems in a brand-new
    fresh session until all selected Gems are solved (or cancelled / max_rounds).
    """
    progress = progress or _noop_progress
    think = think or _noop_think

    ticker = ticker.upper().strip()
    chosen_model = (model or "").strip()
    is_web = (
        chosen_model == "gemini-web-pro"
        or llm_provider == "gemini_web"
        or (not chosen_model and not llm_provider and DEFAULT_GEM_MODEL == "gemini-web-pro")
    )
    if is_web:
        provider = "gemini_web"
        effective_model_default = "gemini-web-pro"
    else:
        provider = normalize_provider(llm_provider or current_llm_provider())
        if provider == "google":
            if chosen_model.lower() in {"", "auto", "best", "google-auto"}:
                chosen_model = select_best_google_model(task="investment_analysis")
            effective_model_default = chosen_model
        else:
            effective_model_default = "llama3"

    # Available gems
    all_available = {g.id: g for g in list_gems(include_master=True)}
    requested_ids = selected_gem_ids or [
        "fundamental_deep_dive",
        "growth_tech_investor",
        "quality_compounder",
        "forensic_accounting_bear",
        "management_catalyst",
        "options_flows_execution",
    ]

    active_gems = [all_available[gid] for gid in requested_ids if gid in all_available]
    if not active_gems:
        raise ValueError("No valid Gems selected for research run.")

    job_output_dir = OUTPUT_DIR / "gems" / job_id
    job_output_dir.mkdir(parents=True, exist_ok=True)

    # Seed any already-completed reports (when retrying only failed Gems on an existing job)
    completed_reports: dict[str, dict[str, Any]] = {}
    for gid, rep in (existing_completed_reports or {}).items():
        if isinstance(rep, dict) and rep.get("status") == "completed":
            completed_reports[gid] = dict(rep)

    emailed_gem_ids: set[str] = set(already_emailed_ids or set())
    pending_gems = [g for g in active_gems if g.id not in completed_reports]

    think(
        "think",
        f"Initializing multi-Gem research for {ticker}: {len(pending_gems)} Gem(s) to solve "
        f"({len(completed_reports)}/{len(active_gems)} already complete) using {chosen_model or 'default models'}.",
    )
    progress("starting", f"Collecting financial data & SEC filings for {ticker}…")

    context = _collect_context_for_gems(ticker, company_name)
    resolved_company = context["company_name"]
    user_prompt = _build_gem_user_prompt(context, goal)

    attempts: dict[str, int] = {gem.id: 0 for gem in active_gems}
    last_errors: dict[str, str] = {}
    last_models: dict[str, str] = {}
    email_batches_sent = 0
    total_emailed_files: list[str] = []
    email_status: dict[str, Any] = {
        "sent": bool(emailed_gem_ids),
        "pdf_count": len(emailed_gem_ids),
        "batches_sent": 0,
        "emailed_gem_ids": sorted(emailed_gem_ids),
        "attached_files": [],
        "recipient": "",
        "reason": "Pending completion",
    }

    def _ordered_reports() -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
        succ = [
            completed_reports[g.id]
            for g in active_gems
            if g.id in completed_reports and completed_reports[g.id]["status"] == "completed"
        ]
        fail = [
            completed_reports[g.id]
            for g in active_gems
            if g.id in completed_reports and completed_reports[g.id]["status"] != "completed"
        ]
        return succ, fail, succ + fail

    def _resolved_model() -> str:
        _, _, ordered = _ordered_reports()
        if ordered and ordered[0].get("model"):
            return str(ordered[0]["model"])
        return chosen_model or effective_model_default

    def _emit_partial(current_round: int = 0) -> None:
        if not on_partial_result:
            return
        succ, _, ordered = _ordered_reports()
        try:
            on_partial_result(
                {
                    "kind": "gems",
                    "ticker": ticker,
                    "company_name": resolved_company,
                    "job_id": job_id,
                    "llm_provider": provider,
                    "model": _resolved_model(),
                    "goal": goal,
                    "gem_reports": ordered,
                    "all_zip_url": f"/gems/{job_id}/all-reports.zip",
                    "report_count": len(ordered),
                    "completed_count": len(succ),
                    "total_gems": len(active_gems),
                    "current_round": current_round,
                    "emailed_gem_ids": sorted(emailed_gem_ids),
                    "email_status": email_status,
                }
            )
        except Exception as exc:  # noqa: BLE001
            logger.debug("Partial result callback failed: %s", exc)

    def _dispatch_newly_completed_emails(round_num: int, newly_completed_ids: list[str], remaining_count: int) -> None:
        nonlocal email_batches_sent, email_status
        to_send_reports: list[dict[str, Any]] = []
        pdf_files_batch: list[tuple[str, bytes]] = []
        for gid in newly_completed_ids:
            if gid in emailed_gem_ids:
                continue
            rep = completed_reports.get(gid)
            if not rep or rep.get("status") != "completed":
                continue
            p_path = job_output_dir / f"{ticker}_{gid}.pdf"
            if p_path.is_file():
                to_send_reports.append(rep)
                pdf_files_batch.append((f"{ticker}_{gid}.pdf", p_path.read_bytes()))

        if not pdf_files_batch:
            return

        from src.email_service import send_gem_pdf_reports

        solved_total = sum(1 for r in completed_reports.values() if r.get("status") == "completed")
        if remaining_count > 0:
            batch_note = f"Round {round_num} · {solved_total}/{len(active_gems)} Solved · Retrying {remaining_count} Fresh"
        elif email_batches_sent > 0 or round_num > 1:
            batch_note = f"Final Round {round_num} · All {solved_total}/{len(active_gems)} Solved"
        else:
            batch_note = ""

        think(
            "act",
            f"Emailing {len(pdf_files_batch)} newly solved PDF report(s) from Round {round_num} "
            f"({solved_total}/{len(active_gems)} total solved)…",
        )
        batch_res = send_gem_pdf_reports(
            ticker=ticker,
            company_name=resolved_company,
            job_id=job_id,
            gem_reports=to_send_reports,
            pdf_files=pdf_files_batch,
            model_name=_resolved_model(),
            batch_note=batch_note,
        )
        if batch_res.get("sent"):
            email_batches_sent += 1
            for rep in to_send_reports:
                emailed_gem_ids.add(rep["id"])
            total_emailed_files.extend(batch_res.get("attached_files") or [])
            email_status = {
                "sent": True,
                "recipient": batch_res.get("recipient", ""),
                "pdf_count": len(emailed_gem_ids),
                "batches_sent": email_batches_sent,
                "emailed_gem_ids": sorted(emailed_gem_ids),
                "attached_files": list(total_emailed_files),
                "message": (
                    f"Emailed {len(emailed_gem_ids)}/{len(active_gems)} completed PDF(s) across {email_batches_sent} batch(es)"
                ),
            }
            think(
                "think",
                f"Email batch #{email_batches_sent} sent ({len(pdf_files_batch)} new PDF(s); "
                f"{len(emailed_gem_ids)}/{len(active_gems)} emailed total) to {batch_res.get('recipient')}.",
            )
        else:
            # Preserve prior sent status if an earlier batch succeeded; otherwise surface failure/config note
            if not emailed_gem_ids:
                email_status = dict(batch_res)
                email_status["emailed_gem_ids"] = []
                email_status["batches_sent"] = 0
            else:
                email_status["last_batch_error"] = batch_res.get("error") or batch_res.get("reason")
            think("think", f"Email dispatch note: {batch_res.get('message') or batch_res.get('reason')}")

    _emit_partial(current_round=0)

    round_num = 0
    max_rounds = max(1, int(max_rounds))
    auth_error: Exception | None = None

    while pending_gems and round_num < max_rounds:
        check_cancelled()
        round_num += 1
        newly_completed_ids: list[str] = []
        failed_this_round: list[Any] = []

        think(
            "act",
            f"=== Fresh Round {round_num}/{max_rounds}: solving {len(pending_gems)} Gem(s) "
            f"({len(completed_reports)}/{len(active_gems)} completed so far) ===",
        )
        progress(
            "gem",
            f"Round {round_num}: running {len(pending_gems)} remaining Gem(s) ({len(completed_reports)}/{len(active_gems)} solved)…",
        )

        web_session: Any = None
        try:
            if is_web or provider == "gemini_web":
                from src.gemini_web_engine import GeminiWebSession

                think("act", f"Opening fresh single Chrome session for Round {round_num} ({len(pending_gems)} Gem(s))…")
                web_session = GeminiWebSession(headless=True)
                web_session.__enter__()

            for idx, gem in enumerate(pending_gems, start=1):
                check_cancelled()
                attempts[gem.id] += 1
                curr_attempt = attempts[gem.id]

                if is_web:
                    effective_model = "gemini-web-pro"
                elif provider == "ollama":
                    effective_model = "llama3"
                else:
                    gem_model = gem.default_model if gem.default_model != "gemini-web-pro" else ""
                    effective_model = chosen_model or gem_model or effective_model_default

                round_tag = f"Round {round_num} · {idx}/{len(pending_gems)}"
                think("act", f"[{round_tag}] Running {gem.name} ({gem.short_title}) via {effective_model}…")
                progress("gem", f"[{round_tag}] Running {gem.name}…")

                report_md = ""
                error_msg: str | None = None
                selected_web_model: list[str] = []
                try:
                    if effective_model == "gemini-web-pro" or provider == "gemini_web":
                        report_md = web_session.run_gem(
                            prompt=user_prompt,
                            system_instruction=gem.system_instruction,
                            gem_id=gem.id,
                            gem_name=gem.name,
                            progress=progress,
                            think=think,
                            on_model_selected=lambda lbl: selected_web_model.append(lbl),
                        )
                    else:
                        report_md = generate(
                            prompt=user_prompt,
                            provider=provider,
                            system_instruction=gem.system_instruction,
                            model=effective_model,
                        )
                except Exception as exc:  # noqa: BLE001
                    from src.job_control import JobCancelled
                    from src.gemini_web_engine import GeminiWebAuthError

                    if isinstance(exc, JobCancelled):
                        raise
                    if isinstance(exc, GeminiWebAuthError):
                        auth_error = exc
                        error_msg = str(exc)
                        last_errors[gem.id] = error_msg
                        failed_this_round.append(gem)
                        break
                    logger.exception("Gem %s failed on Round %s for %s", gem.id, round_num, ticker)
                    error_msg = str(exc)

                display_model = (
                    f"gemini-web-pro ({selected_web_model[-1]})"
                    if selected_web_model
                    else effective_model
                )
                last_models[gem.id] = display_model

                if not error_msg and report_md and len(report_md.strip()) > 500:
                    doc_title = f"{ticker} — {gem.name}"
                    doc_sub = f"Specialized Gem Report · {resolved_company} · {display_model}"

                    # 1. Save Markdown
                    (job_output_dir / f"{ticker}_{gem.id}.md").write_text(report_md, encoding="utf-8")

                    # 2. Generate PDF
                    pdf_bytes = b""
                    try:
                        pdf_bytes = markdown_to_pdf_bytes(report_md, title=doc_title, subtitle=doc_sub)
                        (job_output_dir / f"{ticker}_{gem.id}.pdf").write_bytes(pdf_bytes)
                    except Exception as exc:  # noqa: BLE001
                        logger.warning("PDF generation failed for %s: %s", gem.id, exc)

                    # 3. Generate Word Document
                    docx_bytes = b""
                    try:
                        docx_bytes = markdown_to_docx_bytes(report_md, title=doc_title, subtitle=doc_sub)
                        (job_output_dir / f"{ticker}_{gem.id}.docx").write_bytes(docx_bytes)
                    except Exception as exc:  # noqa: BLE001
                        logger.warning("Word generation failed for %s: %s", gem.id, exc)

                    completed_reports[gem.id] = {
                        "id": gem.id,
                        "name": gem.name,
                        "short_title": gem.short_title,
                        "icon": gem.icon,
                        "tagline": gem.tagline,
                        "model": display_model,
                        "report_markdown": report_md,
                        "pdf_url": f"/gems/{job_id}/results/{gem.id}.pdf",
                        "docx_url": f"/gems/{job_id}/results/{gem.id}.docx",
                        "md_url": f"/gems/{job_id}/results/{gem.id}.md",
                        "pdf_bytes_len": len(pdf_bytes),
                        "docx_bytes_len": len(docx_bytes),
                        "error": None,
                        "status": "completed",
                        "attempts": curr_attempt,
                    }
                    newly_completed_ids.append(gem.id)
                    think(
                        "think",
                        f"[OK] {gem.name} completed in Round {round_num} via {display_model} "
                        f"({len(completed_reports)}/{len(active_gems)} solved).",
                    )
                    _, _, ordered_now = _ordered_reports()
                    _write_reports_zip(job_output_dir, ticker, ordered_now)
                    _emit_partial(current_round=round_num)
                else:
                    last_errors[gem.id] = error_msg or "Insufficient report content returned."
                    failed_this_round.append(gem)
                    think(
                        "think",
                        f"Gem '{gem.name}' failed in Round {round_num} ({last_errors[gem.id]}). "
                        "Will retry in a fresh browser session after this round.",
                    )
                    # Brief 5s pause between Gems after an error so we don't hammer Gemini immediately
                    if idx < len(pending_gems):
                        _cancellable_sleep(5)
        finally:
            if web_session is not None:
                try:
                    web_session.close()
                except Exception:
                    pass
                think("act", f"Closed Chrome session cleanly after Round {round_num}.")

        if auth_error is not None:
            raise auth_error

        # Immediately email all newly solved Gems from this round (no duplicates!)
        if newly_completed_ids:
            _dispatch_newly_completed_emails(round_num, newly_completed_ids, len(failed_this_round))
            _emit_partial(current_round=round_num)

        pending_gems = failed_this_round
        if not pending_gems:
            think("think", f"All {len(active_gems)}/{len(active_gems)} Gem(s) solved!")
            break

        if round_num < max_rounds:
            cooldown_s = 15 if newly_completed_ids else 30
            think(
                "think",
                f"Round {round_num} complete ({len(completed_reports)}/{len(active_gems)} solved, "
                f"{len(pending_gems)} remaining). Cooling off {cooldown_s}s before launching fresh Round {round_num + 1}…",
            )
            progress(
                "retrying",
                f"{len(completed_reports)}/{len(active_gems)} solved · Starting fresh Round {round_num + 1} for {len(pending_gems)} failed Gem(s) in {cooldown_s}s…",
            )
            _cancellable_sleep(cooldown_s)

    # Record failure stubs only for any Gems still unsolved after all fresh rounds
    for gem in pending_gems:
        err_detail = last_errors.get(gem.id) or "Failed across all fresh retry rounds."
        disp_m = last_models.get(gem.id) or (chosen_model or effective_model_default)
        think("think", f"[FAILED] {gem.name} remained unsolved after {round_num} fresh round(s): {err_detail}")
        failed_report_md = f"# {gem.name}\n\n*Analysis failed after {round_num} fresh round(s): {err_detail}*"
        doc_title = f"{ticker} — {gem.name}"
        doc_sub = f"Specialized Gem Report · {resolved_company} · {disp_m}"

        (job_output_dir / f"{ticker}_{gem.id}.md").write_text(failed_report_md, encoding="utf-8")

        pdf_bytes = b""
        try:
            pdf_bytes = markdown_to_pdf_bytes(failed_report_md, title=doc_title, subtitle=doc_sub)
            (job_output_dir / f"{ticker}_{gem.id}.pdf").write_bytes(pdf_bytes)
        except Exception as exc:  # noqa: BLE001
            logger.warning("PDF generation failed for %s: %s", gem.id, exc)

        docx_bytes = b""
        try:
            docx_bytes = markdown_to_docx_bytes(failed_report_md, title=doc_title, subtitle=doc_sub)
            (job_output_dir / f"{ticker}_{gem.id}.docx").write_bytes(docx_bytes)
        except Exception as exc:  # noqa: BLE001
            logger.warning("Word generation failed for %s: %s", gem.id, exc)

        completed_reports[gem.id] = {
            "id": gem.id,
            "name": gem.name,
            "short_title": gem.short_title,
            "icon": gem.icon,
            "tagline": gem.tagline,
            "model": disp_m,
            "report_markdown": failed_report_md,
            "pdf_url": f"/gems/{job_id}/results/{gem.id}.pdf",
            "docx_url": f"/gems/{job_id}/results/{gem.id}.docx",
            "md_url": f"/gems/{job_id}/results/{gem.id}.md",
            "pdf_bytes_len": len(pdf_bytes),
            "docx_bytes_len": len(docx_bytes),
            "error": err_detail,
            "status": "failed",
            "attempts": attempts.get(gem.id, round_num),
        }

    success_reports, failed_reports, gem_reports = _ordered_reports()
    _write_reports_zip(job_output_dir, ticker, gem_reports)

    # Final safeguard: if any completed report wasn't emailed yet, dispatch it now
    unsent_ids = [r["id"] for r in success_reports if r["id"] not in emailed_gem_ids]
    if unsent_ids:
        _dispatch_newly_completed_emails(max(round_num, 1), unsent_ids, len(failed_reports))
    elif not success_reports:
        email_status = {
            "sent": False,
            "reason": "No completed PDFs to email",
            "pdf_count": 0,
            "batches_sent": 0,
            "emailed_gem_ids": [],
        }

    resolved_model_label = _resolved_model()
    think("think", f"Completed research for {len(success_reports)}/{len(gem_reports)} Gem(s) in {round_num} round(s).")
    progress("done", f"Completed {len(success_reports)}/{len(gem_reports)} Gem reports for {ticker}")

    now = datetime.now(timezone.utc).isoformat()
    return {
        "kind": "gems",
        "ticker": ticker,
        "company_name": resolved_company,
        "job_id": job_id,
        "llm_provider": provider,
        "model": resolved_model_label,
        "created_at": now,
        "goal": goal,
        "gem_reports": gem_reports,
        "all_zip_url": f"/gems/{job_id}/all-reports.zip",
        "report_count": len(gem_reports),
        "completed_count": len(success_reports),
        "total_gems": len(active_gems),
        "rounds_executed": round_num,
        "emailed_gem_ids": sorted(emailed_gem_ids),
        "email_status": email_status,
    }
