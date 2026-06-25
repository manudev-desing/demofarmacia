#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Genera el informe APA 7 en formato .docx a partir de las secciones Markdown.
Incluye imagenes PNG de los diagramas UML renderizados.
"""
import os
import re
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SECTIONS_DIR = os.path.join(BASE_DIR, "sections")
OUTPUT_PATH = os.path.join(BASE_DIR, "Informe_UML_APA7.docx")
USECASE_PNG = os.path.join(BASE_DIR, "diagrama_casos_uso.png")
CLASS_PNG = os.path.join(BASE_DIR, "diagrama_clases.png")
SEQ_VENTA_PNG = os.path.join(BASE_DIR, "diagrama_secuencia_venta.png")
SEQ_INV_PNG = os.path.join(BASE_DIR, "diagrama_secuencia_inventario.png")
SEQ_COMPRAS_PNG = os.path.join(BASE_DIR, "diagrama_secuencia_compras.png")
ACT_VENTA_PNG = os.path.join(BASE_DIR, "diagrama_actividad_venta.png")
ACT_COMPRA_PNG = os.path.join(BASE_DIR, "diagrama_actividad_compra.png")
DEPLOY_PNG = os.path.join(BASE_DIR, "diagrama_despliegue.png")

# Map section filename keywords → (png_path, fig_num, caption)
DIAGRAM_MAP = {
    "casos_uso": (USECASE_PNG, 1, "Diagrama de casos de uso del Sistema de Gestion Farmaceutica."),
    "clases": (CLASS_PNG, 2, "Diagrama de clases del Sistema de Gestion Farmaceutica."),
    "09_secuencia": (SEQ_VENTA_PNG, 3, "Diagrama de secuencia del caso de uso Registrar Venta (CU01), incluyendo las extensiones para alerta de vencimiento (CU05) y sustancia controlada (CU10)."),
    "10_secuencia": (SEQ_INV_PNG, 4, "Diagrama de secuencia del caso de uso Gestionar Inventario (CU03), con la inclusion obligatoria de Generar Alerta de Vencimiento (CU05)."),
    "11_secuencia": (SEQ_COMPRAS_PNG, 5, "Diagrama de secuencia del caso de uso Gestionar Compras (CU08), incluyendo la generacion del reporte de stock minimo (CU07)."),
    "12_actividad": (ACT_VENTA_PNG, 6, "Diagrama de actividad del proceso de venta, incluyendo verificaciones de stock, fecha de vencimiento y sustancias controladas."),
    "13_actividad": (ACT_COMPRA_PNG, 7, "Diagrama de actividad del proceso de compra y recepcion de productos, con verificacion de conformidad de la mercancia recibida."),
    "14_despliegue": (DEPLOY_PNG, 8, "Diagrama de despliegue de la infraestructura tecnologica propuesta para el sistema de gestion farmaceutica."),
}

FONT_NAME = "Times New Roman"
FONT_SIZE = 12
MARGIN = Cm(2.54)  # 1 inch

SECTION_ORDER = [
    "00_portada.md",
    "00_resumen.md",
    "01_introduccion.md",
    "02_marco_teorico.md",
    "03_casos_uso.md",
    "04_clases.md",
    "05_trazabilidad.md",
    "06_drawio.md",
    "09_secuencia_registrar_venta.md",
    "10_secuencia_gestionar_inventario.md",
    "11_secuencia_gestionar_compras.md",
    "12_actividad_proceso_venta.md",
    "13_actividad_proceso_compra.md",
    "14_despliegue.md",
    "15_trazabilidad_completa.md",
    "16_eje_transversal_ods17.md",
    "07_conclusiones.md",
    "08_referencias.md",
]

doc = Document()

# ── Page setup ──────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin = MARGIN
    section.bottom_margin = MARGIN
    section.left_margin = MARGIN
    section.right_margin = MARGIN

style = doc.styles["Normal"]
font = style.font
font.name = FONT_NAME
font.size = Pt(FONT_SIZE)
pf = style.paragraph_format
pf.space_after = Pt(0)
pf.space_before = Pt(0)
pf.line_spacing = 2.0  # Double space


def add_paragraph(text, bold=False, italic=False, alignment=None, font_size=None):
    """Add a normal paragraph."""
    p = doc.add_paragraph()
    if alignment:
        p.alignment = alignment
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(font_size or FONT_SIZE)
    run.bold = bold
    run.italic = italic
    p.paragraph_format.line_spacing = 2.0
    return p


def add_heading_text(text, level=1):
    """Add APA 7 heading."""
    p = doc.add_paragraph()
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(FONT_SIZE)
    run.bold = True
    if level == 3:
        run.italic = True
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.space_before = Pt(12)
    return p


def add_page_break():
    doc.add_page_break()


def add_image(image_path, width_inches=6.2):
    """Add centered image."""
    if os.path.exists(image_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(image_path, width=Inches(width_inches))
        p.paragraph_format.line_spacing = 1.0
    else:
        add_paragraph(f"[Imagen no encontrada: {image_path}]", italic=True,
                      alignment=WD_ALIGN_PARAGRAPH.CENTER)


def add_figure_caption(number, title):
    """Add APA 7 figure caption: Figura X. Title (italic)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"Figura {number}. ")
    run.font.name = FONT_NAME
    run.font.size = Pt(FONT_SIZE)
    run.italic = True
    run2 = p.add_run(title)
    run2.font.name = FONT_NAME
    run2.font.size = Pt(FONT_SIZE)
    run2.italic = True
    p.paragraph_format.line_spacing = 2.0


def add_table_caption(number, title):
    """Add APA 7 table caption: Tabla X (bold) + title (italic) on next line."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(f"Tabla {number}")
    run.font.name = FONT_NAME
    run.font.size = Pt(FONT_SIZE)
    run.bold = True
    p.paragraph_format.line_spacing = 2.0

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run2 = p2.add_run(title)
    run2.font.name = FONT_NAME
    run2.font.size = Pt(FONT_SIZE)
    run2.italic = True
    p2.paragraph_format.line_spacing = 2.0


def add_markdown_table(lines):
    """Add a table from markdown pipe table lines."""
    if not lines:
        return
    rows = []
    for line in lines:
        line = line.strip()
        if line.startswith("|") and line.endswith("|"):
            cells = [c.strip() for c in line.split("|")[1:-1]]
            rows.append(cells)

    if len(rows) < 2:
        return

    # Skip separator row (e.g., |---|---|)
    data_rows = [rows[0]]
    for r in rows[1:]:
        if not all(re.match(r"^[-:]+$", c) for c in r):
            data_rows.append(r)

    if len(data_rows) < 1:
        return

    ncols = len(data_rows[0])
    nrows = len(data_rows)
    table = doc.add_table(rows=nrows, cols=ncols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for i, row_data in enumerate(data_rows):
        for j, cell_text in enumerate(row_data):
            if j < ncols:
                cell = table.cell(i, j)
                cell.text = ""
                p = cell.paragraphs[0]
                run = p.add_run(cell_text)
                run.font.name = FONT_NAME
                run.font.size = Pt(10)
                if i == 0:
                    run.bold = True
                p.paragraph_format.line_spacing = 1.15

    doc.add_paragraph()  # spacing after table


def is_table_line(line):
    return line.strip().startswith("|") and line.strip().endswith("|")


def process_section(filename):
    """Process a single section markdown file."""
    filepath = os.path.join(SECTIONS_DIR, filename)
    if not os.path.exists(filepath):
        print(f"  SKIP: {filename} (not found)")
        return

    print(f"  Processing: {filename}")
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    lines = content.split("\n")
    i = 0
    in_code_block = False
    in_html = False
    table_buffer = []
    in_table = False

    while i < len(lines):
        line = lines[i]

        # Skip empty lines
        if not line.strip() and not in_code_block and not in_html and not in_table:
            i += 1
            continue

        # HTML div/page-break handling
        if line.strip().startswith("<div") or line.strip().startswith("<p style"):
            in_html = True
            i += 1
            continue
        if in_html and ("</div>" in line or "</p>" in line):
            in_html = False
            # Check if it's a page break
            if "page-break-after" in line or "page-break-after" in lines[i-1] if i > 0 else False:
                # add_page_break()
                pass
            i += 1
            continue
        if in_html:
            i += 1
            continue

        # Code blocks
        if line.strip().startswith("``````") or line.strip().startswith("```"):
            if in_code_block:
                in_code_block = False
                i += 1
                continue
            else:
                in_code_block = True
                # Check if plantuml code block
                if "plantuml" in line:
                    # Match filename against diagram map keys
                    for key, (png_path, fig_num, caption) in DIAGRAM_MAP.items():
                        if key in filename:
                            add_image(png_path)
                            add_figure_caption(fig_num, caption)
                            break
                i += 1
                continue
        if in_code_block:
            i += 1
            continue

        # Table detection
        if is_table_line(line):
            table_buffer.append(line)
            in_table = True
            i += 1
            continue
        elif in_table:
            # End of table
            in_table = False
            # Check previous lines for table caption
            table_num = None
            table_title = ""
            for j in range(max(0, i - len(table_buffer) - 5), i):
                prev = lines[j] if j < len(lines) else ""
                m = re.match(r"\*\*Tabla (\d+)\*\*", prev.strip())
                if m:
                    table_num = m.group(1)
                if prev.strip().startswith("*") and prev.strip().endswith("*") and table_num:
                    table_title = prev.strip().strip("*")

            # Only add labeled tables (skip example tables in drawio section)
            if table_num:
                add_table_caption(table_num, table_title)
            add_markdown_table(table_buffer)
            table_buffer = []
            continue

        # Headings
        stripped = line.strip()
        if stripped.startswith("# "):
            add_heading_text(stripped[2:], level=1)
        elif stripped.startswith("## "):
            add_heading_text(stripped[3:], level=2)
        elif stripped.startswith("### "):
            add_heading_text(stripped[4:], level=3)
        elif stripped.startswith("#### "):
            add_heading_text(stripped[5:], level=3)
        elif stripped.startswith("- ") or stripped.startswith("* "):
            # Bullet list
            text = stripped[2:]
            # Handle bold markers
            text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
            p = doc.add_paragraph()
            p.style = doc.styles["List Bullet"]
            run = p.add_run(text)
            run.font.name = FONT_NAME
            run.font.size = Pt(FONT_SIZE)
            p.paragraph_format.line_spacing = 2.0
        elif re.match(r"^\d+\.\s", stripped):
            # Numbered list
            text = re.sub(r"^\d+\.\s", "", stripped)
            text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
            p = doc.add_paragraph()
            p.style = doc.styles["List Number"]
            run = p.add_run(text)
            run.font.name = FONT_NAME
            run.font.size = Pt(FONT_SIZE)
            p.paragraph_format.line_spacing = 2.0
        elif stripped.startswith("\\newpage"):
            add_page_break()
        elif stripped.startswith("=") or stripped.startswith("-") and len(stripped) > 5:
            # Underline-style heading (from drawio section) - skip separator lines
            pass
        elif stripped:
            # Regular paragraph with possible bold/italic markers
            text = stripped
            # Handle bold: **text**
            parts = re.split(r'(\*\*.*?\*\*)', text)
            p = doc.add_paragraph()
            p.paragraph_format.line_spacing = 2.0
            for part in parts:
                if part.startswith("**") and part.endswith("**"):
                    run = p.add_run(part[2:-2])
                    run.bold = True
                else:
                    run = p.add_run(part)
                run.font.name = FONT_NAME
                run.font.size = Pt(FONT_SIZE)

        i += 1


# ── Generate document ───────────────────────────────────────────────────
print("=" * 60)
print("Generating APA 7 .docx report")
print("=" * 60)

for filename in SECTION_ORDER:
    process_section(filename)

# Save
doc.save(OUTPUT_PATH)
print(f"\nSaved: {OUTPUT_PATH}")
print(f"File size: {os.path.getsize(OUTPUT_PATH) / 1024:.0f} KB")
