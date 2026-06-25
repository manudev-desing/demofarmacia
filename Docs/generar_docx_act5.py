#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Genera Informe_Actividad5_APA7.docx — informe APA 7 para Actividad 5.
Lee Docs/informe_act5_apa7.md, produce documento Word formateado.
"""
import os, re
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
MD_PATH = os.path.join(BASE_DIR, "informe_act5_apa7.md")
OUTPUT_PATH = os.path.join(BASE_DIR, "Informe_Actividad5_APA7.docx")
SCHEMA_PATH = os.path.join(ROOT_DIR, "backend", "schema.sql")
APP_PATH = os.path.join(ROOT_DIR, "backend", "app.py")

# APA 7 constants
FONT = "Times New Roman"
SZ = Pt(12)
CODE_SZ = Pt(9)
MARGIN = Cm(2.54)
FIRST_INDENT = Cm(1.27)
HANGING_INDENT = Cm(1.27)

doc = Document()

# ── Styles ────────────────────────────────────────────────────────────────
style = doc.styles["Normal"]
style.font.name = FONT
style.font.size = SZ
style.font.color.rgb = RGBColor(0, 0, 0)
pf = style.paragraph_format
pf.space_after = Pt(0)
pf.space_before = Pt(0)
pf.line_spacing = 2.0

for section in doc.sections:
    section.top_margin = MARGIN
    section.bottom_margin = MARGIN
    section.left_margin = MARGIN
    section.right_margin = MARGIN

# ── HELPER FUNCTIONS ──────────────────────────────────────────────────────

def _oxml_element(tag):
    return OxmlElement(tag)


def new_para(text="", bold=False, italic=False, align=None, font_size=None,
             first_indent=True, hanging=False, space_before=None, space_after=None):
    """Add paragraph with APA 7 formatting."""
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    pf_ = p.paragraph_format
    pf_.line_spacing = 2.0
    pf_.space_after = Pt(0)
    pf_.space_before = Pt(0)
    if space_before:
        pf_.space_before = space_before
    if space_after:
        pf_.space_after = space_after

    if hanging:
        pf_.left_indent = HANGING_INDENT
        pf_.first_line_indent = Cm(-1.27)
    elif first_indent:
        pf_.first_line_indent = FIRST_INDENT

    if text:
        run = p.add_run(text)
        run.font.name = FONT
        run.font.size = font_size or SZ
        run.font.color.rgb = RGBColor(0, 0, 0)
        run.bold = bold
        run.italic = italic
    return p


def rich_para(parts, first_indent=True, hanging=False, align=None):
    """Add paragraph with mixed formatting. parts = list of (text, bold, italic)."""
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    pf_ = p.paragraph_format
    pf_.line_spacing = 2.0
    pf_.space_after = Pt(0)
    pf_.space_before = Pt(0)

    if hanging:
        pf_.left_indent = HANGING_INDENT
        pf_.first_line_indent = Cm(-1.27)
    elif first_indent:
        pf_.first_line_indent = FIRST_INDENT

    for text, bold, italic in parts:
        run = p.add_run(text)
        run.font.name = FONT
        run.font.size = SZ
        run.font.color.rgb = RGBColor(0, 0, 0)
        run.bold = bold
        run.italic = italic
    return p


def heading(text, level=1):
    """APA 7 headings."""
    p = doc.add_paragraph()
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf_ = p.paragraph_format
    pf_.line_spacing = 2.0
    pf_.space_after = Pt(0)
    pf_.space_before = Pt(12)
    pf_.first_line_indent = Cm(0)

    run = p.add_run(text)
    run.font.name = FONT
    run.font.size = SZ
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.bold = True
    if level >= 3:
        run.italic = True
    if level == 1:
        run.bold = True
    return p


def page_break():
    doc.add_page_break()


def is_pipe_table(line):
    s = line.strip()
    return s.startswith("|") and s.endswith("|")


def parse_pipe_table(num, caption_text, lines):
    """Build APA 7 table from pipe-delimited lines."""
    rows = []
    for line in lines:
        line = line.strip()
        if line.startswith("|") and line.endswith("|"):
            cells = [c.strip() for c in line.split("|")[1:-1]]
            rows.append(cells)
    if len(rows) < 2:
        return

    # skip separator rows (---|---)
    data = [rows[0]]
    for r in rows[1:]:
        if not all(re.match(r"^[-:]+$", c) for c in r):
            data.append(r)

    cols = len(data[0])
    table = doc.add_table(rows=len(data), cols=cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # fill data
    for i, row in enumerate(data):
        for j, cell_text in enumerate(row):
            if j < cols:
                cell = table.cell(i, j)
                _clear_cell(cell)
                p = cell.paragraphs[0]
                p.paragraph_format.line_spacing = 1.15
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.space_before = Pt(2)
                run = p.add_run(cell_text)
                run.font.name = FONT
                run.font.size = Pt(10)
                run.font.color.rgb = RGBColor(0, 0, 0)
                if i == 0:
                    run.bold = True

    # APA 7 table borders: horizontal only, no vertical
    _apply_apa_table_borders(table)
    doc.add_paragraph()  # spacing after table


def _clear_cell(cell):
    """Remove default empty paragraph from cell."""
    for p in cell.paragraphs:
        p.clear()


def _apply_apa_table_borders(table):
    """APA 7 table: top, header-bottom, table-bottom lines only. No verticals."""
    tbl = table._tbl
    tblPr = tbl.tblPr
    if tblPr is None:
        tblPr = _oxml_element("w:tblPr")
        tbl.insert(0, tblPr)

    # Remove old borders
    existing = tblPr.find(qn("w:tblBorders"))
    if existing is not None:
        tblPr.remove(existing)

    # Disable all borders at table level + inside borders
    borders = _oxml_element("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = _oxml_element(f"w:{edge}")
        el.set(qn("w:val"), "none")
        el.set(qn("w:sz"), "0")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "auto")
        borders.append(el)
    tblPr.append(borders)

    # Add horizontal lines via cell borders
    nrows = len(table.rows)
    ncols = len(table.columns)
    for j in range(ncols):
        # top border on first row
        _set_cell_edge(table.cell(0, j), "top", sz=8)
        # bottom border on header row
        _set_cell_edge(table.cell(0, j), "bottom", sz=8)
        # bottom border on last row
        if nrows > 1:
            _set_cell_edge(table.cell(nrows - 1, j), "bottom", sz=8)


def _set_cell_edge(cell, edge, val="single", sz=4, color="000000"):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    borders_el = tcPr.find(qn("w:tcBorders"))
    if borders_el is None:
        borders_el = _oxml_element("w:tcBorders")
        tcPr.append(borders_el)
    # Remove existing edge
    for child in list(borders_el):
        if child.tag == qn(f"w:{edge}"):
            borders_el.remove(child)
    el = _oxml_element(f"w:{edge}")
    el.set(qn("w:val"), val)
    el.set(qn("w:sz"), str(sz))
    el.set(qn("w:space"), "0")
    el.set(qn("w:color"), color)
    borders_el.append(el)


def add_table_caption(num, title):
    """APA 7 table caption: Tabla X (bold) above title (italic)."""
    new_para(f"Tabla {num}", bold=True, align=None, first_indent=False)
    new_para(title, italic=True, align=None, first_indent=False)


def code_block(lines):
    """Add code block in monospace."""
    for line in lines:
        p = doc.add_paragraph()
        pf_ = p.paragraph_format
        pf_.line_spacing = 1.0
        pf_.space_after = Pt(0)
        pf_.space_before = Pt(0)
        pf_.left_indent = Cm(1.27)
        run = p.add_run(line if line else " ")
        run.font.name = "Courier New"
        run.font.size = CODE_SZ
        run.font.color.rgb = RGBColor(0, 0, 0)
    doc.add_paragraph()  # spacing after code block


def add_image(png_name, width_inches=5.5):
    """Insert centered PNG from Docs/ directory."""
    img_path = os.path.join(BASE_DIR, png_name)
    if os.path.exists(img_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf_ = p.paragraph_format
        pf_.line_spacing = 1.0
        pf_.first_line_indent = Cm(0)
        run = p.add_run()
        run.add_picture(img_path, width=Inches(width_inches))
        doc.add_paragraph()  # spacing
    else:
        new_para(f"[Imagen no encontrada: {png_name}]", italic=True,
                 align=WD_ALIGN_PARAGRAPH.CENTER, first_indent=False)


def add_figure_caption(num, title):
    """APA 7 figure caption: Figura X. Title (italic)."""
    new_para(f"Figura {num}. {title}", italic=True,
             align=WD_ALIGN_PARAGRAPH.LEFT, first_indent=False)


def add_bullet(text, level=0):
    """Add bullet list item."""
    p = doc.add_paragraph()
    pf_ = p.paragraph_format
    pf_.line_spacing = 2.0
    pf_.space_after = Pt(0)
    pf_.space_before = Pt(0)
    pf_.left_indent = Cm(1.27 + level * 0.63)
    pf_.first_line_indent = Cm(-0.63)
    run = p.add_run(f"\u2022 {text}")
    run.font.name = FONT
    run.font.size = SZ
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p


def add_numbered(text, number, level=0):
    """Add numbered list item."""
    p = doc.add_paragraph()
    pf_ = p.paragraph_format
    pf_.line_spacing = 2.0
    pf_.space_after = Pt(0)
    pf_.space_before = Pt(0)
    pf_.left_indent = Cm(1.27 + level * 0.63)
    pf_.first_line_indent = Cm(-0.63)
    run = p.add_run(f"{number}. {text}")
    run.font.name = FONT
    run.font.size = SZ
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p


# ── INLINE FORMATTING PARSER ─────────────────────────────────────────────

def parse_inline(text):
    """Parse inline bold (**...**) and italic (*...*) markers.
    Returns list of (text, bold, italic)."""
    parts = []
    # Bold: **text**
    pattern = re.compile(r"(\*\*(.+?)\*\*|\*(.+?)\*|(``````|`)(.+?)\4)")
    last = 0
    for m in pattern.finditer(text):
        if m.start() > last:
            parts.append((text[last:m.start()], False, False))
        if m.group(2) is not None:
            parts.append((m.group(2), True, False))  # **bold**
        elif m.group(3) is not None:
            parts.append((m.group(3), False, True))  # *italic*
        elif m.group(5) is not None:
            parts.append((m.group(5), False, False))  # code (no formatting in docx)
        last = m.end()
    if last < len(text):
        parts.append((text[last:], False, False))
    if not parts:
        parts.append((text, False, False))
    return parts


def parse_inline_to_text(text):
    """Strip markdown markers, return plain text."""
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    t = re.sub(r"\*(.+?)\*", r"\1", t)
    return t


# ── MARKDOWN PARSER ──────────────────────────────────────────────────────

class ParserState:
    NORMAL = 0
    IN_CODE = 1
    IN_TABLE = 2
    IN_HTML = 3


def parse_markdown(content):
    """Main markdown parser. Processes content line by line. Returns None."""
    lines = content.split("\n")
    i = 0
    state = ParserState.NORMAL
    table_buffer = []
    code_buffer = []
    in_references = False
    in_anexos = False

    # Track current major section for context
    current_h1 = ""

    def flush_table(buffer):
        """Flush accumulated table lines. Caption detected before flush."""
        if buffer:
            parse_pipe_table(None, "", buffer)

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # ── HTML blocks: page breaks, style paragraphs ──
        if stripped.startswith("<div") or stripped.startswith("<p style"):
            if "page-break-after: always" in stripped:
                page_break()
                i += 1
                # skip until closing tag
                while i < len(lines) and "</div>" not in lines[i] and "</p>" not in lines[i]:
                    i += 1
                i += 1
                continue
            else:
                # HTML paragraph with inline styles — skip (cover page handled manually)
                i += 1
                buf = [stripped]
                while i < len(lines) and "</div>" not in lines[i] and "</p>" not in lines[i]:
                    buf.append(lines[i])
                    i += 1
                i += 1  # skip closing tag
                continue

        if stripped.startswith("</div>") or stripped.startswith("</p>"):
            i += 1
            continue

        # ── Code blocks ──
        if stripped.startswith("```"):
            if state == ParserState.IN_CODE:
                # end code block
                state = ParserState.NORMAL
                code_block(code_buffer)
                code_buffer = []
                i += 1
                continue
            else:
                state = ParserState.IN_CODE
                i += 1
                continue

        if state == ParserState.IN_CODE:
            code_buffer.append(line)
            i += 1
            continue

        # ── Empty lines ──
        if not stripped:
            i += 1
            continue

        # ── Table detection ──
        if is_pipe_table(stripped):
            # Check for caption BEFORE first pipe line (scan backwards)
            if not table_buffer:
                num = None
                caption_text = ""
                for j in range(max(0, i - 4), i):
                    prev = lines[j].strip()
                    m = re.match(r"\*\*Tabla (\d+)\*\*", prev)
                    if m:
                        num = m.group(1)
                    # italic caption line (e.g., *Roles Scrum del Proyecto*)
                    if prev.startswith("*") and prev.endswith("*") and not prev.startswith("**"):
                        caption_text = prev.strip("*").strip()
                if num:
                    add_table_caption(num, caption_text)

            table_buffer.append(stripped)
            state = ParserState.IN_TABLE
            i += 1
            continue

        # End of table (non-pipe line after table)
        if state == ParserState.IN_TABLE and not is_pipe_table(stripped):
            flush_table(table_buffer)
            table_buffer = []
            state = ParserState.NORMAL
            # reprocess current line
            continue

        # ── Headings ──
        if stripped.startswith("# "):
            current_h1 = stripped[2:]
            in_references = "Referencias" in current_h1
            in_anexos = "Anexos" in current_h1
            heading(current_h1, level=1)
            i += 1
            continue

        if stripped.startswith("## "):
            heading(stripped[3:], level=2)
            i += 1
            continue

        if stripped.startswith("### "):
            heading(stripped[4:], level=3)
            i += 1
            continue

        if stripped.startswith("### "):
            heading(stripped[4:], level=3)
            i += 1
            continue

        if stripped.startswith("#### "):
            heading(stripped[5:], level=4)
            i += 1
            continue

        # ── Separator lines ──
        if re.match(r"^=+$", stripped) or (re.match(r"^-+$", stripped) and len(stripped) > 5):
            i += 1
            continue

        # ── Bullet lists ──
        if re.match(r"^[-*]\s", stripped):
            text = stripped[2:]
            text = parse_inline_to_text(text)
            add_bullet(text)
            i += 1
            continue

        # ── Numbered lists ──
        m = re.match(r"^(\d+)\.\s+(.*)", stripped)
        if m:
            text = m.group(2)
            text = parse_inline_to_text(text)
            add_numbered(text, int(m.group(1)))
            i += 1
            continue

        # ── Bold/italic markers as standalone markers → bold text ──
        m_bold = re.match(r"^\*\*(.+?)\*\*$", stripped)
        if m_bold:
            text = m_bold.group(1)
            # Check if it's a table caption identification (e.g., "Tabla X")
            if re.match(r"Tabla \d+", text):
                # already handled by table caption logic above
                i += 1
                continue
            new_para(text, bold=True, first_indent=False)
            i += 1
            continue

        # ── Italic standalone ──
        m_italic = re.match(r"^\*(.+?)\*$", stripped)
        if m_italic:
            text = m_italic.group(1)
            # Table note or caption
            if text.startswith("Nota.") or text.startswith("Tabla") or text.startswith("Roles") or text.startswith("Resumen") or text.startswith("Distribución") or text.startswith("Priorización") or text.startswith("Sprint") or text.startswith("Estructura") or text.startswith("Endpoints") or text.startswith("KPIs"):
                new_para(text, italic=True, first_indent=False)
            else:
                new_para(text, italic=True)
            i += 1
            continue

        # ── Mixed inline bold/italic ── (e.g., *Palabras clave:* ...)
        m_mixed = re.match(r"^\*(.+?)\*(.+)", stripped)
        if m_mixed:
            label = m_mixed.group(1)
            rest = m_mixed.group(2)
            if "Palabras clave" in label:
                parts = [(label, False, True), (rest, False, False)]
            else:
                parts = [(label, False, True)] + parse_inline(rest)
            rich_para(parts, first_indent=not in_references, hanging=in_references)
            i += 1
            continue

        # ── Bold start: **text... ──
        m_bold_start = re.match(r"^\*\*(.+?)\*\*(.+)", stripped)
        if m_bold_start:
            bold_text = m_bold_start.group(1)
            rest = m_bold_start.group(2)
            parts = [(bold_text, True, False)] + parse_inline(rest)
            if in_references:
                rich_para(parts, first_indent=False, hanging=True)
            elif current_h1 == "Anexos":
                rich_para(parts, first_indent=False)
            else:
                rich_para(parts)
            i += 1
            continue

        # ── Regular paragraph ──
        parts = parse_inline(stripped)
        if in_references:
            # APA 7 references: hanging indent
            rich_para(parts, first_indent=False, hanging=True)
        elif in_anexos or current_h1 == "Anexos":
            rich_para(parts, first_indent=False)
        else:
            rich_para(parts)
        i += 1

    # Flush any remaining table
    if table_buffer:
        flush_table(table_buffer)


# ── COVER PAGE ─────────────────────────────────────────────────────────────

def extract_html_cover_text():
    """Extract text lines from HTML cover block (<p> tags before first # heading)."""
    if not os.path.exists(MD_PATH):
        return []
    with open(MD_PATH, "r", encoding="utf-8") as f:
        lines = f.read().split("\n")
    texts = []
    for line in lines:
        s = line.strip()
        if s.startswith("# "):
            break
        m = re.search(r'<p[^>]*>(.*?)</p>', s)
        if m:
            inner = m.group(1)
            inner = re.sub(r'&nbsp;', '', inner).strip()
            if inner:
                texts.append(inner)
    return texts


def build_cover():
    """APA 7 student cover page built from HTML cover block."""
    cover_texts = extract_html_cover_text()

    # Vertical spacing to center content
    for _ in range(6):
        new_para("", first_indent=False)

    # Title (line 1)
    if len(cover_texts) >= 1:
        new_para(cover_texts[0],
                 bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, font_size=Pt(14))

    # Subtitle (line 2)
    if len(cover_texts) >= 2:
        new_para("", first_indent=False)
        new_para(cover_texts[1],
                 bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, font_size=Pt(12))

    for _ in range(4):
        new_para("", first_indent=False)

    # Authors (line 3)
    author_idx = 2
    if len(cover_texts) > author_idx:
        new_para(cover_texts[author_idx],
                 align=WD_ALIGN_PARAGRAPH.CENTER, first_indent=False)
        author_idx += 1

    for _ in range(3):
        new_para("", first_indent=False)

    # University, course, teacher, date (remaining lines)
    for i in range(author_idx, len(cover_texts)):
        new_para(cover_texts[i],
                 align=WD_ALIGN_PARAGRAPH.CENTER, first_indent=False)

    for _ in range(4):
        new_para("", first_indent=False)

    # ponytail: section break after cover for different-first-page header
    new_section = doc.add_section()
    new_section.top_margin = MARGIN
    new_section.bottom_margin = MARGIN
    new_section.left_margin = MARGIN
    new_section.right_margin = MARGIN
    new_section.different_first_page_header_footer = False

    # Header for all pages after cover
    header = new_section.header
    header.is_linked_to_previous = False
    hp = header.paragraphs[0]
    hp.paragraph_format.line_spacing = 1.0

    # Running head (left)
    run_l = hp.add_run("SISTEMA DE GESTIÓN FARMACÉUTICA")
    run_l.font.name = FONT
    run_l.font.size = Pt(12)
    run_l.font.color.rgb = RGBColor(0, 0, 0)

    # Right-aligned tab for page number
    hp.paragraph_format.tab_stops.add_tab_stop(
        Cm(16.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.SPACES)

    # Page number (right)
    run_t = hp.add_run("\t")
    run_t.font.name = FONT
    run_t.font.size = Pt(12)

    # PAGE field
    run_p = hp.add_run()
    run_p.font.name = FONT
    run_p.font.size = Pt(12)
    fld_begin = _oxml_element("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    run_p._r.append(fld_begin)
    instr = _oxml_element("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    run_p._r.append(instr)
    fld_end = _oxml_element("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run_p._r.append(fld_end)


# ── ANEXOS: IMAGES + CODE ────────────────────────────────────────────────

def add_anexos_extra():
    """Add PNG diagrams and source code samples after markdown Anexos section."""
    # --- Diagramas ---
    heading("Diagramas UML", level=2)

    fig_counter = [0]

    def add_diagram(png, caption, fig_num):
        fig_counter[0] = fig_num
        new_para("", first_indent=False)
        add_image(png)
        add_figure_caption(fig_num, caption)

    add_diagram("DER.png",
                "Diagrama Entidad-Relación del Sistema de Gestión Farmacéutica", 1)
    add_diagram("diagrama_casos_uso.png",
                "Diagrama de Casos de Uso del Sistema de Gestión Farmacéutica", 2)
    add_diagram("diagrama_clases.png",
                "Diagrama de Clases del Sistema de Gestión Farmacéutica", 3)

    # --- Esquema SQL completo ---
    heading("Esquema Completo de Base de Datos (schema.sql)", level=2)
    if os.path.exists(SCHEMA_PATH):
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            schema_lines = f.read().split("\n")
        # ponytail: schema.sql ~230 lines, manageable
        code_block(schema_lines)
    else:
        new_para("[schema.sql no encontrado]", italic=True, first_indent=False)

    # --- API key routes ---
    heading("Rutas Principales de la API (app.py)", level=2)
    if os.path.exists(APP_PATH):
        with open(APP_PATH, "r", encoding="utf-8") as f:
            app_lines = f.read().split("\n")

        # Extract key route: POST /api/ventas
        new_para("POST /api/ventas — Lógica de negocio de registro de venta:", bold=True, first_indent=False)
        code_block(app_lines[307:407])

        # Extract key route: GET /api/dashboard/kpis
        new_para("GET /api/dashboard/kpis — Indicadores del dashboard:", bold=True, first_indent=False)
        code_block(app_lines[527:560])

        # Extract auth login
        new_para("POST /api/login — Autenticación de usuarios:", bold=True, first_indent=False)
        code_block(app_lines[115:128])
    else:
        new_para("[app.py no encontrado]", italic=True, first_indent=False)


# ── MAIN ──────────────────────────────────────────────────────────────────

def main():
    print("=" * 60)
    print("Generando Informe_Actividad5_APA7.docx")
    print("=" * 60)

    # 1. Cover page from HTML block
    build_cover()

    # 2. Read markdown and parse (skip HTML cover lines, start at "# Resumen")
    if not os.path.exists(MD_PATH):
        print(f"ERROR: Markdown file not found: {MD_PATH}")
        return

    with open(MD_PATH, "r", encoding="utf-8") as f:
        full_md = f.read()

    # Split into lines, find "# Resumen"
    lines = full_md.split("\n")
    start_idx = 0
    for idx, line in enumerate(lines):
        if line.strip() == "# Resumen":
            start_idx = idx
            break

    if start_idx == 0:
        print("WARNING: '# Resumen' heading not found. Parsing from line 26.")
        start_idx = 26  # fallback: skip HTML cover

    body_content = "\n".join(lines[start_idx:])
    parse_markdown(body_content)

    # 3. Add extra anexos (images + source code)
    add_anexos_extra()

    # 4. Save
    doc.save(OUTPUT_PATH)
    size_kb = os.path.getsize(OUTPUT_PATH) / 1024
    print(f"\nDocumento generado: {OUTPUT_PATH}")
    print(f"Tamaño: {size_kb:.0f} KB")


if __name__ == "__main__":
    main()
