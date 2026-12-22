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
) -> dict[str, Any]:
    """
    Executes deep research for each selected Gem.
    Saves individual markdown, PDF, and Word documents for each Gem, plus a combined ZIP.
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

    think("think", f"Initializing multi-Gem research for {ticker} across {len(active_gems)} specialized Gem(s) using {chosen_model or 'default models'}.")
    progress("starting", f"Collecting financial data & SEC filings for {ticker}…")

    context = _collect_context_for_gems(ticker, company_name)
    resolved_company = context["company_name"]
    user_prompt = _build_gem_user_prompt(context, goal)

    job_output_dir = OUTPUT_DIR / "gems" / job_id
    job_output_dir.mkdir(parents=True, exist_ok=True)

    MAX_ATTEMPTS = 3
    attempts: dict[str, int] = {gem.id: 0 for gem in active_gems}
    completed_reports: dict[str, dict[str, Any]] = {}
    queue = list(active_gems)

    def _emit_partial() -> None:
        if not on_partial_result:
            return
        succ = [completed_reports[g.id] for g in active_gems if g.id in completed_reports and completed_reports[g.id]["status"] == "completed"]
        fail = [completed_reports[g.id] for g in active_gems if g.id in completed_reports and completed_reports[g.id]["status"] != "completed"]
        ordered = succ + fail
        resolved_m = (
            ordered[0]["model"]
            if ordered and ordered[0].get("model")
            else (chosen_model or effective_model_default)
        )
        try:
            on_partial_result(
                {
                    "kind": "gems",
                    "ticker": ticker,
                    "company_name": resolved_company,
                    "job_id": job_id,
                    "llm_provider": provider,
                    "model": resolved_m,
                    "goal": goal,
                    "gem_reports": ordered,
                    "all_zip_url": f"/gems/{job_id}/all-reports.zip",
                    "report_count": len(ordered),
                    "completed_count": len(succ),
                    "total_gems": len(active_gems),
                }
            )
        except Exception as exc:  # noqa: BLE001
            logger.debug("Partial result callback failed: %s", exc)

    _emit_partial()

    while queue:
        check_cancelled()
        gem = queue.pop(0)
        attempts[gem.id] += 1
        curr_attempt = attempts[gem.id]

        if is_web:
            effective_model = "gemini-web-pro"
        elif provider == "ollama":
            effective_model = "llama3"
        else:
            gem_model = gem.default_model if gem.default_model != "gemini-web-pro" else ""
            effective_model = chosen_model or gem_model or effective_model_default

        attempt_str = f"Attempt {curr_attempt}/{MAX_ATTEMPTS}" if curr_attempt > 1 else "Starting"
        think("act", f"[{attempt_str}] Running {gem.name} ({gem.short_title}) via {effective_model}…")
        progress("gem", f"Running {gem.name} ({effective_model}) [{attempt_str}]…")

        report_md = ""
        error_msg: str | None = None
        selected_web_model: list[str] = []
        try:
            if effective_model == "gemini-web-pro" or provider == "gemini_web":
                from src.gemini_web_engine import run_gem_on_web

                report_md = run_gem_on_web(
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

            if isinstance(exc, JobCancelled):
                raise
            logger.exception("Gem %s failed on attempt %s/%s for %s", gem.id, curr_attempt, MAX_ATTEMPTS, ticker)
            error_msg = str(exc)

        display_model = (
            f"gemini-web-pro ({selected_web_model[-1]})"
            if selected_web_model
            else effective_model
        )

        # Check if research succeeded with real substantive content
        if not error_msg and report_md and len(report_md.strip()) > 500:
            doc_title = f"{ticker} — {gem.name}"
            doc_sub = f"Specialized Gem Report · {resolved_company} · {display_model}"

            # 1. Save Markdown
            md_filename = f"{ticker}_{gem.id}.md"
            md_path = job_output_dir / md_filename
            md_path.write_text(report_md, encoding="utf-8")

            # 2. Generate PDF
            pdf_bytes = b""
            pdf_filename = f"{ticker}_{gem.id}.pdf"
            try:
                pdf_bytes = markdown_to_pdf_bytes(report_md, title=doc_title, subtitle=doc_sub)
                (job_output_dir / pdf_filename).write_bytes(pdf_bytes)
            except Exception as exc:  # noqa: BLE001
                logger.warning("PDF generation failed for %s: %s", gem.id, exc)

            # 3. Generate Word Document
            docx_bytes = b""
            docx_filename = f"{ticker}_{gem.id}.docx"
            try:
                docx_bytes = markdown_to_docx_bytes(report_md, title=doc_title, subtitle=doc_sub)
                (job_output_dir / docx_filename).write_bytes(docx_bytes)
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
            think("think", f"[OK] {gem.name} successfully completed on attempt {curr_attempt}/{MAX_ATTEMPTS} via {display_model}.")
            _emit_partial()
        else:
            # Handle failure with retry deferral (cancellable cooldown)
            if curr_attempt < MAX_ATTEMPTS:
                queue.append(gem)
                if queue and queue[0].id != gem.id:
                    think("think", f"Gem '{gem.name}' encountered an error on attempt {curr_attempt}/{MAX_ATTEMPTS} ({error_msg}). Deferring to retry queue to try another Gem first. Cooling off 20s…")
                    progress("retrying", f"Deferred {gem.name} to retry queue. Continuing with next Gem…")
                    cooldown_s = 20
                else:
                    think("think", f"Gem '{gem.name}' failed on attempt {curr_attempt}/{MAX_ATTEMPTS} ({error_msg}). Cooling off 35s before retry attempt {curr_attempt + 1}/{MAX_ATTEMPTS}…")
                    progress("cooling_off", f"Cooling off 35s before retrying {gem.name}…")
                    cooldown_s = 35
                for _ in range(cooldown_s):
                    check_cancelled()
                    time.sleep(1)
            else:
                # All 3 attempts exhausted: record as failed report
                think("think", f"[FAILED] {gem.name} failed after {MAX_ATTEMPTS} attempts: {error_msg}. Adding failed report to results.")
                failed_report_md = f"# {gem.name}\n\n*Analysis failed after {MAX_ATTEMPTS} attempts: {error_msg}*"
                doc_title = f"{ticker} — {gem.name}"
                doc_sub = f"Specialized Gem Report · {resolved_company} · {display_model}"

                md_filename = f"{ticker}_{gem.id}.md"
                md_path = job_output_dir / md_filename
                md_path.write_text(failed_report_md, encoding="utf-8")

                pdf_bytes = b""
                pdf_filename = f"{ticker}_{gem.id}.pdf"
                try:
                    pdf_bytes = markdown_to_pdf_bytes(failed_report_md, title=doc_title, subtitle=doc_sub)
                    (job_output_dir / pdf_filename).write_bytes(pdf_bytes)
                except Exception as exc:  # noqa: BLE001
                    logger.warning("PDF generation failed for %s: %s", gem.id, exc)

                docx_bytes = b""
                docx_filename = f"{ticker}_{gem.id}.docx"
                try:
                    docx_bytes = markdown_to_docx_bytes(failed_report_md, title=doc_title, subtitle=doc_sub)
                    (job_output_dir / docx_filename).write_bytes(docx_bytes)
                except Exception as exc:  # noqa: BLE001
                    logger.warning("Word generation failed for %s: %s", gem.id, exc)

                completed_reports[gem.id] = {
                    "id": gem.id,
                    "name": gem.name,
                    "short_title": gem.short_title,
                    "icon": gem.icon,
                    "tagline": gem.tagline,
                    "model": effective_model,
                    "report_markdown": failed_report_md,
                    "pdf_url": f"/gems/{job_id}/results/{gem.id}.pdf",
                    "docx_url": f"/gems/{job_id}/results/{gem.id}.docx",
                    "md_url": f"/gems/{job_id}/results/{gem.id}.md",
                    "pdf_bytes_len": len(pdf_bytes),
                    "docx_bytes_len": len(docx_bytes),
                    "error": error_msg,
                    "status": "failed",
                    "attempts": curr_attempt,
                }
                _emit_partial()

    # Order reports: successful reports first, followed by any failed reports added at the end
    success_reports = [completed_reports[g.id] for g in active_gems if g.id in completed_reports and completed_reports[g.id]["status"] == "completed"]
    failed_reports = [completed_reports[g.id] for g in active_gems if g.id in completed_reports and completed_reports[g.id]["status"] != "completed"]
    gem_reports = success_reports + failed_reports

    # Save the combined ZIP archive containing all generated reports
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        for r in gem_reports:
            for ext in ["md", "pdf", "docx"]:
                fname = f"{ticker}_{r['id']}.{ext}"
                fpath = job_output_dir / fname
                if fpath.is_file():
                    zf.write(fpath, arcname=fname)

    zip_bytes = zip_buffer.getvalue()
    zip_path = job_output_dir / f"{ticker}_all_gem_reports.zip"
    zip_path.write_bytes(zip_bytes)

    # Dispatch all successful individual PDFs to configured recipient
    pdf_files_to_email: list[tuple[str, bytes]] = []
    for r in success_reports:
        p_path = job_output_dir / f"{ticker}_{r['id']}.pdf"
        if p_path.is_file():
            pdf_files_to_email.append((f"{ticker}_{r['id']}.pdf", p_path.read_bytes()))

    resolved_model_label = (
        gem_reports[0]["model"]
        if gem_reports and gem_reports[0].get("model")
        else (chosen_model or effective_model_default)
    )

    email_status: dict[str, Any] = {
        "sent": False,
        "reason": "No completed PDFs to email" if not success_reports else "No PDFs generated",
    }
    if pdf_files_to_email:
        from src.email_service import send_gem_pdf_reports

        think("act", f"Dispatching {len(pdf_files_to_email)} individual PDF report(s) to intelligentinvestorvalue@gmail.com…")
        email_status = send_gem_pdf_reports(
            ticker=ticker,
            company_name=resolved_company,
            job_id=job_id,
            gem_reports=success_reports,
            pdf_files=pdf_files_to_email,
            model_name=resolved_model_label,
        )
        if email_status.get("sent"):
            think("think", f"Email successfully sent with {len(pdf_files_to_email)} individual PDF attachment(s) to {email_status.get('recipient')}.")
        else:
            think("think", f"Email dispatch note: {email_status.get('message') or email_status.get('reason')}")

    think("think", f"Completed research for {len(success_reports)}/{len(gem_reports)} Gem(s). Individual PDFs and Word files ready.")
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
        "email_status": email_status,
    }
