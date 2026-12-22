"""Export research report markdown to a Word (.docx) document."""

from __future__ import annotations

import io
import re
from html.parser import HTMLParser
from typing import Any

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


def _set_cell_shading(cell: Any, hex_color: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), hex_color)
    shading.set(qn("w:val"), "clear")
    tc_pr.append(shading)


def _add_runs(paragraph: Any, text: str) -> None:
    """Add runs with **bold**, *italic*, `code`, and [links](url)."""
    if not text:
        return
    pattern = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\[[^\]]+\]\([^)]+\))")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            paragraph.add_run(text[pos : m.start()])
        token = m.group(0)
        if token.startswith("**") and token.endswith("**"):
            run = paragraph.add_run(token[2:-2])
            run.bold = True
        elif token.startswith("*") and token.endswith("*"):
            run = paragraph.add_run(token[1:-1])
            run.italic = True
        elif token.startswith("`") and token.endswith("`"):
            run = paragraph.add_run(token[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt(9)
        elif token.startswith("["):
            lm = re.match(r"\[([^\]]+)\]\(([^)]+)\)", token)
            if lm:
                run = paragraph.add_run(f"{lm.group(1)} ({lm.group(2)})")
                run.font.color.rgb = RGBColor(0x1A, 0x5C, 0x38)
            else:
                paragraph.add_run(token)
        else:
            paragraph.add_run(token)
        pos = m.end()
    if pos < len(text):
        paragraph.add_run(text[pos:])


class _HTMLTableParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tables: list[list[list[str]]] = []
        self._table: list[list[str]] | None = None
        self._row: list[str] | None = None
        self._cell: list[str] | None = None
        self._in_cell = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t == "table":
            self._table = []
        elif t == "tr" and self._table is not None:
            self._row = []
        elif t in {"td", "th"} and self._row is not None:
            self._cell = []
            self._in_cell = True

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in {"td", "th"} and self._row is not None and self._cell is not None:
            self._row.append(re.sub(r"\s+", " ", "".join(self._cell)).strip())
            self._cell = None
            self._in_cell = False
        elif t == "tr" and self._table is not None and self._row is not None:
            if any(c.strip() for c in self._row):
                self._table.append(self._row)
            self._row = None
        elif t == "table" and self._table is not None:
            if self._table:
                self.tables.append(self._table)
            self._table = None

    def handle_data(self, data: str) -> None:
        if self._in_cell and self._cell is not None:
            self._cell.append(data)


def _parse_html_tables(html: str) -> list[list[list[str]]]:
    parser = _HTMLTableParser()
    try:
        parser.feed(html)
        parser.close()
    except Exception:  # noqa: BLE001
        return []
    return parser.tables


def _add_table(doc: Document, rows: list[list[str]]) -> None:
    if not rows:
        return
    cols = max(len(r) for r in rows)
    table = doc.add_table(rows=len(rows), cols=cols)
    table.style = "Table Grid"
    for i, row in enumerate(rows):
        for j in range(cols):
            cell = table.cell(i, j)
            text = row[j] if j < len(row) else ""
            cell.text = ""
            p = cell.paragraphs[0]
            _add_runs(p, text)
            for run in p.runs:
                run.font.size = Pt(9)
            if i == 0:
                for run in p.runs:
                    run.bold = True
                _set_cell_shading(cell, "E8F0EC")
    doc.add_paragraph("")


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


def _split_preserving_html_tables(text: str) -> list[tuple[str, str]]:
    """
    Split markdown into ordered chunks: ('md', text) or ('html_table', html).
    Keeps HTML tables in place for Word conversion.
    """
    chunks: list[tuple[str, str]] = []
    pattern = re.compile(
        r"(?is)(?:<div[^>]*class=[\"']table-scroll[\"'][^>]*>\s*)?<table\b.*?</table>(?:\s*</div>)?"
    )
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            chunks.append(("md", text[pos : m.start()]))
        chunks.append(("html_table", m.group(0)))
        pos = m.end()
    if pos < len(text):
        chunks.append(("md", text[pos:]))
    return chunks or [("md", text)]


def _render_markdown_chunk(doc: Document, markdown: str) -> None:
    lines = markdown.replace("\r\n", "\n").split("\n")
    i = 0
    pipe_buf: list[str] = []

    def flush_pipe() -> None:
        nonlocal pipe_buf
        if not pipe_buf:
            return
        rows = _parse_pipe_table(pipe_buf)
        if rows:
            _add_table(doc, rows)
        else:
            for ln in pipe_buf:
                doc.add_paragraph(ln)
        pipe_buf = []

    while i < len(lines):
        ln = lines[i]
        stripped = ln.strip()

        if stripped.startswith("|"):
            pipe_buf.append(stripped)
            i += 1
            continue
        flush_pipe()

        if not stripped:
            i += 1
            continue

        if stripped.startswith("```"):
            code_lines: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            if i < len(lines):
                i += 1
            p = doc.add_paragraph("\n".join(code_lines))
            for run in p.runs:
                run.font.name = "Consolas"
                run.font.size = Pt(9)
            continue

        heading_m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if heading_m:
            level = min(len(heading_m.group(1)), 3)
            doc.add_heading(heading_m.group(2).strip(), level=level)
            i += 1
            continue

        if stripped.startswith(">"):
            quote = re.sub(r"^>\s?", "", stripped)
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.25)
            run = p.add_run(quote)
            run.italic = True
            run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
            i += 1
            continue

        if re.match(r"^[-*+]\s+", stripped):
            p = doc.add_paragraph(style="List Bullet")
            _add_runs(p, re.sub(r"^[-*+]\s+", "", stripped))
            i += 1
            continue

        if re.match(r"^\d+\.\s+", stripped):
            p = doc.add_paragraph(style="List Number")
            _add_runs(p, re.sub(r"^\d+\.\s+", "", stripped))
            i += 1
            continue

        if stripped in {"---", "***", "___"}:
            doc.add_paragraph("—" * 20)
            i += 1
            continue

        p = doc.add_paragraph()
        _add_runs(p, stripped)
        i += 1

    flush_pipe()


def markdown_to_docx_bytes(
    markdown: str,
    *,
    title: str | None = None,
    subtitle: str | None = None,
) -> bytes:
    """Convert research report markdown into a .docx byte stream."""
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)

    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    if title:
        doc.add_heading(title, level=0)
    if subtitle:
        p = doc.add_paragraph()
        run = p.add_run(subtitle)
        run.italic = True
        run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    for kind, chunk in _split_preserving_html_tables(markdown or ""):
        if kind == "html_table":
            for rows in _parse_html_tables(chunk):
                _add_table(doc, rows)
        else:
            _render_markdown_chunk(doc, chunk)

    buf = io.BytesIO()
    doc.save(buf)
    return buf.getvalue()


def report_docx_filename(ticker: str, template: str | None, job_id: str) -> str:
    safe_t = re.sub(r"[^A-Za-z0-9._-]+", "", (ticker or "REPORT").upper())[:12] or "REPORT"
    safe_tpl = re.sub(r"[^A-Za-z0-9._-]+", "", (template or "job"))[:24] or "job"
    return f"{safe_t}_{safe_tpl}_{job_id[:8]}_report.docx"
