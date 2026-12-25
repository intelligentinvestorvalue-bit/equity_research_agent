"""Email service for dispatching individual PDF equity research reports via SMTP."""

from __future__ import annotations

import logging
import smtplib
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import Any

from src.config import settings

logger = logging.getLogger(__name__)


def send_gem_pdf_reports(
    ticker: str,
    *,
    company_name: str = "",
    job_id: str = "",
    gem_reports: list[dict[str, Any]] | None = None,
    pdf_files: list[tuple[str, bytes]] | None = None,
    recipient: str | None = None,
    model_name: str = "",
    batch_note: str = "",
) -> dict[str, Any]:
    """
    Sends all generated research Gem reports as individual PDF attachments to the designated recipient.
    Does not compress them into a ZIP - attaches each individual PDF directly.
    """
    to_email = (recipient or settings.report_recipient_email or "intelligentinvestorvalue@gmail.com").strip()
    from_email = (settings.smtp_user or to_email).strip()
    smtp_host = settings.smtp_host or "smtp.gmail.com"
    smtp_port = settings.smtp_port or 587
    smtp_pass = (settings.smtp_password or "").replace(" ", "").strip()

    gem_reports = gem_reports or []
    pdf_files = pdf_files or []
    resolved_company = company_name.strip() or ticker

    if not pdf_files:
        msg = f"No PDF files available to email for {ticker}"
        logger.warning(msg)
        return {"sent": False, "reason": msg, "recipient": to_email, "pdf_count": 0, "attached_files": []}

    if not settings.email_pdf_reports_enabled:
        msg = "Email PDF dispatch is disabled via EMAIL_PDF_REPORTS_ENABLED=0"
        logger.info(msg)
        return {"sent": False, "reason": msg, "recipient": to_email, "pdf_count": len(pdf_files), "attached_files": [f[0] for f in pdf_files]}

    if not smtp_pass:
        msg = (
            f"SMTP password not configured in .env (SMTP_PASSWORD). "
            f"To send PDFs automatically to {to_email}, add your Gmail App Password to .env: SMTP_PASSWORD=xxxx-xxxx-xxxx-xxxx"
        )
        logger.warning(msg)
        return {
            "sent": False,
            "reason": "SMTP_PASSWORD not configured",
            "message": msg,
            "recipient": to_email,
            "pdf_count": len(pdf_files),
            "attached_files": [f[0] for f in pdf_files],
        }

    # Construct Multipart Email
    note_suffix = f" ({batch_note.strip()})" if batch_note and batch_note.strip() else ""
    subject = f"📊 Equity Research Desk: {ticker} ({resolved_company}) — {len(pdf_files)} Gem Reports [PDF]{note_suffix}"

    msg = MIMEMultipart("mixed")
    msg["Subject"] = subject
    msg["From"] = f"Equity Research Agent <{from_email}>"
    msg["To"] = to_email

    # Alternative part for text/html body
    body_part = MIMEMultipart("alternative")

    # HTML Body
    report_rows = ""
    for idx, (fname, raw_bytes) in enumerate(pdf_files, start=1):
        kb_size = len(raw_bytes) / 1024.0
        report_rows += f"""
        <tr>
            <td style="padding: 8px 12px; border-bottom: 1px solid #e0e0e0; font-weight: 600;">{idx}. {fname}</td>
            <td style="padding: 8px 12px; border-bottom: 1px solid #e0e0e0; color: #666; text-align: right;">{kb_size:.1f} KB</td>
            <td style="padding: 8px 12px; border-bottom: 1px solid #e0e0e0; color: #2e7d32; text-align: center;">✓ Attached</td>
        </tr>
        """

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head><meta charset="utf-8" /></head>
    <body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; line-height: 1.5; color: #222; max-width: 680px; margin: 0 auto; padding: 20px;">
        <div style="background: linear-gradient(135deg, #13241b 0%, #1e3a2c 100%); color: #fff; padding: 24px; border-radius: 8px; margin-bottom: 20px;">
            <h1 style="margin: 0 0 6px 0; font-size: 22px; font-weight: 700; color: #6ee7b7;">Institutional Equity Research Desk</h1>
            <p style="margin: 0; font-size: 15px; color: #d1fae5;">{ticker} — {resolved_company} · {len(pdf_files)} Specialized Gem Reports{f' · {batch_note.strip()}' if batch_note and batch_note.strip() else ''}</p>
            {f'<p style="margin: 6px 0 0 0; font-size: 12px; color: #a7f3d0;">Engine: {model_name}</p>' if model_name else ''}
        </div>

        <p style="font-size: 15px;">Hello,</p>
        <p style="font-size: 14px; color: #444;">
            Your institutional research run for <strong>{ticker} ({resolved_company})</strong> has completed successfully.
            All <strong>{len(pdf_files)} individual PDF reports</strong> have been generated and are attached directly to this email for reading, archiving, or sharing across devices:
        </p>

        <table style="width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 13px; background: #fafafa; border: 1px solid #e0e0e0; border-radius: 6px; overflow: hidden;">
            <thead>
                <tr style="background: #f0f0f0; text-align: left; color: #555;">
                    <th style="padding: 10px 12px; border-bottom: 2px solid #ddd;">Document (Individual PDF)</th>
                    <th style="padding: 10px 12px; border-bottom: 2px solid #ddd; text-align: right;">Size</th>
                    <th style="padding: 10px 12px; border-bottom: 2px solid #ddd; text-align: center;">Status</th>
                </tr>
            </thead>
            <tbody>
                {report_rows}
            </tbody>
        </table>

        <div style="background: #e8f5e9; border-left: 4px solid #4caf50; padding: 12px 16px; margin: 20px 0; font-size: 13px; color: #1b5e20; border-radius: 0 4px 4px 0;">
            <strong>Note:</strong> Each report is attached as an individual, uncompressed PDF so you can open or preview them directly on your phone or computer without needing to extract a ZIP file.
        </div>

        <p style="font-size: 12px; color: #888; margin-top: 30px; border-top: 1px solid #eee; padding-top: 12px;">
            Generated by Equity Research Agent · Autonomous Multi-Desk System
        </p>
    </body>
    </html>
    """

    plain_content = (
        f"Equity Research Desk: {ticker} ({resolved_company})\n\n"
        f"All {len(pdf_files)} specialized Gem reports have completed and are attached as individual PDFs:\n"
        + "\n".join(f"- {fname} ({len(raw)/1024:.1f} KB)" for fname, raw in pdf_files)
        + "\n\nGenerated by Equity Research Agent."
    )

    body_part.attach(MIMEText(plain_content, "plain", "utf-8"))
    body_part.attach(MIMEText(html_content, "html", "utf-8"))
    msg.attach(body_part)

    # Attach each individual PDF
    attached_names = []
    for fname, raw_bytes in pdf_files:
        part = MIMEApplication(raw_bytes, _subtype="pdf")
        part.add_header("Content-Disposition", "attachment", filename=fname)
        msg.attach(part)
        attached_names.append(fname)

    # Dispatch via SMTP
    try:
        logger.info("Connecting to SMTP %s:%d to send %d PDF(s) to %s", smtp_host, smtp_port, len(pdf_files), to_email)
        if smtp_port == 465:
            server = smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=30.0)
        else:
            server = smtplib.SMTP(smtp_host, smtp_port, timeout=30.0)
            server.ehlo()
            server.starttls()
            server.ehlo()

        if smtp_pass:
            server.login(from_email, smtp_pass)

        server.send_message(msg)
        server.quit()

        success_msg = f"Successfully emailed {len(attached_names)} individual PDF(s) to {to_email}"
        logger.info(success_msg)
        return {
            "sent": True,
            "message": success_msg,
            "recipient": to_email,
            "pdf_count": len(attached_names),
            "attached_files": attached_names,
        }
    except Exception as exc:  # noqa: BLE001
        err_msg = f"Failed sending PDF email to {to_email}: {exc}"
        logger.exception(err_msg)
        return {
            "sent": False,
            "error": str(exc),
            "message": err_msg,
            "recipient": to_email,
            "pdf_count": len(pdf_files),
            "attached_files": attached_names,
        }
