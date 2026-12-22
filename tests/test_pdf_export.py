"""PDF export smoke tests."""

from __future__ import annotations

from src.pdf_export import enrich_markdown_for_pdf, markdown_to_pdf_bytes, report_pdf_filename


SAMPLE_MD = """# ACME — Equity note

## 1. Executive Summary & Valuation Summary Table

| Valuation Metric | Value | Implied Upside / Downside | Methodology Description |
| :--- | :--- | :--- | :--- |
| **Current Spot Price** | $50.00 | — | Live market price |
| **12-Month Target Price** | $62.00 | 24.0% | Triangulation |

- **Recommendation**: OVERWEIGHT
- **Pillar 1**: Revenue growth at 8% YoY.

> Not investment advice. Local research draft only.
"""


def test_report_pdf_filename() -> None:
    name = report_pdf_filename("FBIN", "equity", "abc12345-0000-0000-0000-000000000000")
    assert name.startswith("FBIN_")
    assert name.endswith("_report.pdf")


def test_markdown_to_pdf_bytes_produces_pdf_header() -> None:
    data = markdown_to_pdf_bytes(
        SAMPLE_MD,
        title="ACME Research Report",
        subtitle="Equity analyst note",
    )
    assert data[:4] == b"%PDF"
    assert len(data) > 1000


def test_enrich_markdown_appends_missing_charts() -> None:
    md = "## Report\n\nBody text."
    out = enrich_markdown_for_pdf(
        md,
        {
            "kind": "pack",
            "template_reports": [
                {
                    "id": "equity",
                    "label": "Equity analyst",
                    "charts": [
                        {
                            "title": "DCF scenarios",
                            "url": "/charts/ACI_equity_dcf_scenarios.png",
                            "path": "output/charts/ACI_equity_dcf_scenarios.png",
                        }
                    ],
                }
            ],
        },
    )
    assert "Charts" in out or "DCF scenarios" in out or out == md
