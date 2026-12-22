"""Tests for sub-template PDF export and disposition options."""

from __future__ import annotations

from fastapi.testclient import TestClient

from app.api import app
from src.jobs import Job, job_store
from src.pdf_export import markdown_to_pdf_bytes_for_template, report_pdf_filename


PACK_RESULT = {
    "kind": "pack",
    "report_markdown": "# Full Pack Report\n\nCombined content of all templates.",
    "template_reports": [
        {
            "id": "equity",
            "label": "Equity analyst (MD note)",
            "status": "completed",
            "report_markdown": "# Equity Analyst MD Note\n\n| Metric | Value |\n| --- | --- |\n| Target Price | $85.00 |\n\n- Recommendation: BUY",
            "charts": [
                {
                    "title": "DCF Scenarios",
                    "url": "/charts/FBIN_equity_dcf_scenarios.png",
                }
            ],
        },
        {
            "id": "valuation",
            "label": "Valuation",
            "status": "completed",
            "report_markdown": "# Valuation Summary\n\n- DCF Base Case: $82.50\n- EV/EBITDA Base Case: $79.00",
            "charts": [],
        },
    ],
}


def test_markdown_to_pdf_bytes_for_template_pack() -> None:
    data = markdown_to_pdf_bytes_for_template(
        PACK_RESULT,
        "equity",
        ticker="FBIN",
        job_id="job12345678",
    )
    assert data.startswith(b"%PDF")
    assert len(data) > 1000


def test_markdown_to_pdf_bytes_for_template_valuation() -> None:
    data = markdown_to_pdf_bytes_for_template(
        PACK_RESULT,
        "valuation",
        ticker="FBIN",
        job_id="job12345678",
    )
    assert data.startswith(b"%PDF")
    assert len(data) > 1000


def test_api_job_report_pdf_disposition() -> None:
    job = job_store.create(
        ticker="AAPL",
        mode="test",
        template="all",
    )
    job_store.update(job.id, status="completed", result=PACK_RESULT)

    client = TestClient(app)

    # Test full report PDF inline
    resp = client.get(f"/jobs/{job.id}/report.pdf?disposition=inline")
    assert resp.status_code == 200
    assert resp.headers["content-type"] == "application/pdf"
    assert "inline" in resp.headers["content-disposition"]

    # Test sub-template PDF inline
    resp_sub = client.get(f"/jobs/{job.id}/templates/equity/report.pdf?disposition=inline")
    assert resp_sub.status_code == 200
    assert resp_sub.headers["content-type"] == "application/pdf"
    assert "inline" in resp_sub.headers["content-disposition"]

    # Test sub-template PDF attachment
    resp_att = client.get(f"/jobs/{job.id}/templates/valuation/report.pdf")
    assert resp_att.status_code == 200
    assert resp_att.headers["content-type"] == "application/pdf"
    assert "attachment" in resp_att.headers["content-disposition"]
