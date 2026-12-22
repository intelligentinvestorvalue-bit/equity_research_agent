"""Export research report markdown to a clean, printable PDF."""

from __future__ import annotations

import base64
import io
import re
from html import escape
from pathlib import Path
from typing import Any

import markdown
from xhtml2pdf import pisa

from src.config import OUTPUT_DIR
from src.docx_export import _parse_html_tables, _split_preserving_html_tables
from src.sync_store import CHARTS_DIR as SYNC_CHARTS_DIR

CHARTS_DIR = OUTPUT_DIR / "charts"

_PDF_CSS = """
@page {
  size: letter;
  margin: 0.75in 0.75in 0.85in 0.75in;
}
body {
  font-family: Helvetica, Arial, sans-serif;
  font-size: 9.5pt;
  line-height: 1.45;
  color: #1a1a1a;
}
.cover-header {
  border-bottom: 2pt solid #0d3d2a;
  padding-bottom: 8pt;
  margin-bottom: 14pt;
}
.cover-title {
  font-size: 21pt;
  font-weight: bold;
  color: #0d3d2a;
  margin: 0 0 4pt 0;
  letter-spacing: -0.3pt;
}
.cover-sub {
  font-size: 10pt;
  color: #4a5568;
  margin: 0 0 6pt 0;
}
.disclaimer {
  font-size: 8.5pt;
  color: #555555;
  font-style: italic;
  margin-bottom: 14pt;
  padding: 6pt 10pt;
  border-left: 3pt solid #1a5c38;
  background-color: #f7faf8;
}
h1 {
  font-size: 16pt;
  color: #0d3d2a;
  margin: 16pt 0 8pt 0;
  padding-bottom: 3pt;
  border-bottom: 1pt solid #d0d7d3;
  page-break-before: always;
}
h1:first-of-type, .cover-header + h1, .cover-title + h1, .disclaimer + h1 {
  page-break-before: avoid;
}
h2 {
  font-size: 12.5pt;
  color: #0d3d2a;
  margin: 13pt 0 6pt 0;
  page-break-after: avoid;
}
h3 {
  font-size: 10.5pt;
  color: #1a5c38;
  margin: 10pt 0 4pt 0;
  page-break-after: avoid;
}
h4, h5, h6 {
  font-size: 9.5pt;
  color: #2d3748;
  margin: 8pt 0 4pt 0;
  font-weight: bold;
}
p {
  margin: 0 0 7pt 0;
}
ul, ol {
  margin: 0 0 7pt 0;
  padding-left: 16pt;
}
li {
  margin-bottom: 3pt;
}
blockquote {
  border-left: 3pt solid #1a5c38;
  background-color: #f8faf9;
  margin: 8pt 0;
  padding: 5pt 10pt;
  color: #333333;
}
code {
  font-family: Courier, monospace;
  font-size: 8.5pt;
  background-color: #f2f4f3;
  padding: 1pt 3pt;
}
pre {
  font-family: Courier, monospace;
  font-size: 8pt;
  background-color: #f2f4f3;
  padding: 8pt;
  white-space: pre-wrap;
  word-wrap: break-word;
  page-break-inside: avoid;
}
table {
  border-collapse: collapse;
  width: 100%;
  font-size: 8.5pt;
  margin: 10pt 0 12pt 0;
  page-break-inside: avoid;
}
tr:nth-child(even) td {
  background-color: #f7faf8;
}
th, td {
  border: 1pt solid #c5d4cc;
  padding: 4.5pt 6pt;
  vertical-align: top;
  text-align: left;
}
th {
  background-color: #e8f0ec;
  color: #0d3d2a;
  font-weight: bold;
}
td.num, th.num {
  text-align: right;
}
hr {
  border: none;
  border-top: 1pt solid #cccccc;
  margin: 14pt 0;
}
.chart-box {
  text-align: center;
  margin: 12pt 0;
  page-break-inside: avoid;
}
img {
  max-width: 95%;
  max-height: 4.5in;
  height: auto;
  margin: 6pt auto;
  display: block;
  border: 1pt solid #d0d7d3;
  page-break-inside: avoid;
}
.chart-caption {
  font-size: 9pt;
  font-weight: bold;
  color: #0d3d2a;
  margin-top: 4pt;
}
.chart-section {
  font-size: 8.5pt;
  color: #666666;
  font-style: italic;
}
a {
  color: #1a5c38;
  text-decoration: none;
}
"""


def report_pdf_filename(ticker: str, template: str | None, job_id: str) -> str:
    safe_t = re.sub(r"[^A-Za-z0-9._-]+", "", (ticker or "REPORT").upper())[:12] or "REPORT"
    safe_tpl = re.sub(r"[^A-Za-z0-9._-]+", "", (template or "job"))[:24] or "job"
    return f"{safe_t}_{safe_tpl}_{job_id[:8]}_report.pdf"


def _resolve_chart_path(url_or_path: str) -> Path | None:
    raw = (url_or_path or "").strip()
    if not raw:
        return None
    if raw.startswith("/charts/"):
        name = raw.split("/charts/", 1)[-1].split("?", 1)[0]
        for base in (CHARTS_DIR, SYNC_CHARTS_DIR):
            candidate = base / name
            if candidate.is_file():
                return candidate
        return None
    path = Path(raw)
    if path.is_file():
        return path
    return None


def _img_data_uri(path: Path) -> str:
    data = path.read_bytes()
    b64 = base64.b64encode(data).decode("ascii")
    suffix = path.suffix.lower()
    mime = "image/png" if suffix == ".png" else "image/jpeg" if suffix in {".jpg", ".jpeg"} else "image/png"
    return f"data:{mime};base64,{b64}"


def _html_table(rows: list[list[str]]) -> str:
    if not rows:
        return ""
    col_count = len(rows[0]) if rows else 0
    numeric_wide = col_count >= 5
    out = ['<table class="fin-table">']
    for i, row in enumerate(rows):
        tag = "th" if i == 0 else "td"
        out.append("<tr>")
        for col_idx, cell in enumerate(row):
            cls_attr = ' class="num"' if col_idx > 0 and numeric_wide else ''
            out.append(f"<{tag}{cls_attr}>{escape(cell)}</{tag}>")
        out.append("</tr>")
    out.append("</table>")
    return "".join(out)


def _parse_pipe_table(lines: list[str]) -> list[list[str]] | None:
    if len(lines) < 2:
        return None
    rows: list[list[str]] = []
    for i, ln in enumerate(lines):
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if i == 1 and all(re.fullmatch(r":?-{2,}:?", c or "") for c in cells):
            continue
        rows.append(cells)
    return rows or None


def _markdown_chunk_to_html(text: str) -> str:
    return markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "sane_lists", "nl2br"],
        output_format="html5",
    )


def _markdown_body_to_html(markdown_text: str) -> str:
    chunks: list[str] = []
    for kind, chunk in _split_preserving_html_tables(markdown_text or ""):
        if kind == "html_table":
            for rows in _parse_html_tables(chunk):
                chunks.append(_html_table(rows))
        else:
            chunks.append(_markdown_chunk_to_html(chunk))
    return "\n".join(chunks)


def _rewrite_img_src(html: str) -> str:
    def repl(match: re.Match[str]) -> str:
        before, src, after = match.group(1), match.group(2), match.group(3)
        path = _resolve_chart_path(src)
        if path:
            return f'{before}{_img_data_uri(path)}{after}'
        return match.group(0)

    return re.sub(r'(<img\b[^>]*\bsrc=")([^"]+)("[^>]*>)', repl, html, flags=re.I)


def _collect_charts_from_result(result: dict[str, Any] | None) -> list[dict[str, Any]]:
    result = result or {}
    charts: list[dict[str, Any]] = []
    if result.get("kind") == "pack":
        for child in result.get("template_reports") or []:
            label = child.get("label") or child.get("id") or "Template"
            for chart in child.get("charts") or []:
                charts.append({**chart, "section": label})
    else:
        for chart in ((result.get("charts") or {}).get("charts") or []):
            charts.append(dict(chart))
    return charts


def enrich_markdown_for_pdf(markdown_text: str, result: dict[str, Any] | None = None) -> str:
    """Ensure chart PNGs referenced in the job payload are included in the PDF body."""
    md = (markdown_text or "").strip()
    if not md:
        return md
    appendix: list[str] = []
    for chart in _collect_charts_from_result(result):
        url = chart.get("url") or ""
        path = chart.get("path") or ""
        resolved = _resolve_chart_path(url) or (_resolve_chart_path(path) if path else None)
        if not resolved:
            continue
        ref = url or str(resolved)
        if ref in md or str(resolved) in md:
            continue
        title = chart.get("title") or "Chart"
        appendix.append(f"### {title}")
        section = chart.get("section")
        if section:
            appendix.append(f"*{section}*")
        appendix.append(f"![{title}]({url or resolved.as_posix()})")
        appendix.append("")
    if not appendix:
        return md
    return md + "\n\n---\n\n## Charts\n\n" + "\n".join(appendix)


def markdown_to_pdf_bytes(
    markdown_text: str,
    *,
    title: str | None = None,
    subtitle: str | None = None,
    result: dict[str, Any] | None = None,
) -> bytes:
    """Convert research report markdown into a PDF byte stream."""
    md = enrich_markdown_for_pdf(markdown_text, result)
    body = _rewrite_img_src(_markdown_body_to_html(md))
    doc_title = escape(title or "Research report")
    doc_sub = escape(subtitle or "Local research draft · Not investment advice")
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <title>{doc_title}</title>
  <style>{_PDF_CSS}</style>
</head>
<body>
  <div class="cover-header">
    <div class="cover-title">{doc_title}</div>
    <div class="cover-sub">{doc_sub}</div>
  </div>
  <div class="disclaimer">Not investment advice. Generated locally for research workflow only.</div>
  {body}
</body>
</html>"""
    buf = io.BytesIO()
    status = pisa.CreatePDF(html, dest=buf, encoding="utf-8")
    if status.err:
        raise RuntimeError(f"PDF generation failed ({status.err} error(s))")
    return buf.getvalue()


def markdown_to_pdf_bytes_for_template(
    result: dict[str, Any] | None,
    template_id: str,
    *,
    ticker: str,
    job_id: str,
) -> bytes:
    """Extract markdown & charts for a specific template from a job result and generate PDF bytes."""
    result = result or {}
    md = ""
    charts: list[dict[str, Any]] = []
    template_label = template_id

    from src.plan_templates import TEMPLATES

    template_label = (TEMPLATES.get(template_id) or {}).get("label") or template_id

    if result.get("kind") == "pack":
        for child in result.get("template_reports") or []:
            if child.get("id") == template_id:
                md = child.get("report_markdown") or ""
                charts = child.get("charts") or []
                template_label = child.get("label") or template_label
                break
    elif (result.get("template") or "") == template_id or template_id in ("all", "auto", "default"):
        md = result.get("report_markdown") or ""
        charts = ((result.get("charts") or {}).get("charts") or [])
    else:
        md = result.get("report_markdown") or ""
        charts = ((result.get("charts") or {}).get("charts") or [])

    if not md and result.get("report_markdown"):
        md = result.get("report_markdown") or ""

    title = f"{ticker.upper()} — {template_label}"
    subtitle = f"Research Template: {template_label} · Job {job_id[:8]} · Generated locally · Not investment advice"

    synth_result = {"charts": {"charts": charts}} if charts else None
    return markdown_to_pdf_bytes(md, title=title, subtitle=subtitle, result=synth_result)
