"""Unit tests for sending individual PDF equity research reports via email."""

from __future__ import annotations

from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from app.api import app
from src.email_service import send_gem_pdf_reports
from src.jobs import job_store


def test_send_gem_pdf_reports_no_pdfs() -> None:
    res = send_gem_pdf_reports(
        ticker="AAPL",
        company_name="Apple Inc.",
        pdf_files=[],
    )
    assert res["sent"] is False
    assert res["pdf_count"] == 0
    assert "No PDF files" in res["reason"]


def test_send_gem_pdf_reports_missing_password(monkeypatch) -> None:
    from src.config import settings

    monkeypatch.setattr(settings, "smtp_password", "")
    monkeypatch.setattr(settings, "report_recipient_email", "intelligentinvestorvalue@gmail.com")

    pdf_mock = [("AAPL_fundamental.pdf", b"%PDF-1.4 test fundamental content")]
    res = send_gem_pdf_reports(
        ticker="AAPL",
        company_name="Apple Inc.",
        pdf_files=pdf_mock,
    )
    assert res["sent"] is False
    assert res["reason"] == "SMTP_PASSWORD not configured"
    assert res["recipient"] == "intelligentinvestorvalue@gmail.com"
    assert res["pdf_count"] == 1


def test_send_gem_pdf_reports_success_attaches_individual_pdfs(monkeypatch) -> None:
    from src.config import settings

    monkeypatch.setattr(settings, "smtp_password", "test-app-password")
    monkeypatch.setattr(settings, "smtp_user", "sender@example.com")
    monkeypatch.setattr(settings, "report_recipient_email", "intelligentinvestorvalue@gmail.com")

    pdf_mock = [
        ("AAPL_fundamental_deep_dive.pdf", b"%PDF-1.4 fundamental content"),
        ("AAPL_growth_tech_investor.pdf", b"%PDF-1.4 growth content"),
        ("AAPL_forensic_accounting_bear.pdf", b"%PDF-1.4 forensic content"),
    ]

    mock_smtp_instance = MagicMock()

    with patch("smtplib.SMTP", return_value=mock_smtp_instance) as mock_smtp_class:
        res = send_gem_pdf_reports(
            ticker="AAPL",
            company_name="Apple Inc.",
            pdf_files=pdf_mock,
            model_name="deep-research-pro-preview-12-2025",
        )

        assert res["sent"] is True
        assert res["recipient"] == "intelligentinvestorvalue@gmail.com"
        assert res["pdf_count"] == 3
        assert len(res["attached_files"]) == 3

        mock_smtp_class.assert_called_once_with("smtp.gmail.com", 587, timeout=30.0)
        mock_smtp_instance.starttls.assert_called_once()
        mock_smtp_instance.login.assert_called_once_with("sender@example.com", "test-app-password")
        mock_smtp_instance.send_message.assert_called_once()

        # Inspect sent email structure
        sent_msg = mock_smtp_instance.send_message.call_args[0][0]
        assert sent_msg["To"] == "intelligentinvestorvalue@gmail.com"
        assert "AAPL (Apple Inc.)" in sent_msg["Subject"]
        assert "3 Gem Reports [PDF]" in sent_msg["Subject"]

        # Verify individual PDF attachments (not a zip!)
        payload_parts = sent_msg.get_payload()
        # Find all MIMEApplication attachments
        pdf_attachments = [p for p in payload_parts if p.get_content_type() == "application/pdf"]
        assert len(pdf_attachments) == 3
        attachment_names = [p.get_filename() for p in pdf_attachments]
        assert "AAPL_fundamental_deep_dive.pdf" in attachment_names
        assert "AAPL_growth_tech_investor.pdf" in attachment_names
        assert "AAPL_forensic_accounting_bear.pdf" in attachment_names


def test_api_email_gem_reports_endpoint(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr("src.config.OUTPUT_DIR", tmp_path)
    monkeypatch.setattr("app.api.OUTPUT_DIR", tmp_path)

    # Create dummy job
    job = job_store.create(
        ticker="MSFT",
        mode="gems",
        goal="Test email endpoint",
        template="gems",
    )

    # Setup dummy completed result with PDF files in tmp_path
    job_dir = tmp_path / "gems" / job.id
    job_dir.mkdir(parents=True, exist_ok=True)
    pdf_file = job_dir / "MSFT_fundamental_deep_dive.pdf"
    pdf_file.write_bytes(b"%PDF-1.4 dummy pdf content")

    job_store.update(
        job.id,
        status="completed",
        stage="done",
        result={
            "kind": "gems",
            "ticker": "MSFT",
            "company_name": "Microsoft Corp.",
            "gem_reports": [{"id": "fundamental_deep_dive", "name": "Fundamental"}],
        },
    )

    client = TestClient(app)

    with patch("src.email_service.send_gem_pdf_reports") as mock_send:
        mock_send.return_value = {
            "sent": True,
            "recipient": "intelligentinvestorvalue@gmail.com",
            "pdf_count": 1,
            "attached_files": ["MSFT_fundamental_deep_dive.pdf"],
        }

        resp = client.post(f"/gems/{job.id}/email", headers={"Accept": "application/json"})
        assert resp.status_code == 200
        data = resp.json()
        assert data["sent"] is True
        assert data["recipient"] == "intelligentinvestorvalue@gmail.com"
        assert data["pdf_count"] == 1
