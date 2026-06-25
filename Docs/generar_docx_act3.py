#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Genera informe APA 7 standalone para Actividad 3 — solo diagramas de secuencia, actividad y despliegue."""

import os, re
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SECTIONS_DIR = os.path.join(BASE_DIR, "sections")
OUTPUT_PATH = os.path.join(BASE_DIR, "Informe_Actividad3_UML.docx")

FONT_NAME = "Times New Roman"
FONT_SIZE = 12
MARGIN = Cm(2.54)
BIG_IMG_W = Inches(7.0)

# ── Section order ──────────────────────────────────────────────────────
SECTION_ORDER = [
    "act3_00_portada.md",
    "act3_00_resumen.md",
    "act3_01_introduccion.md",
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

# ── Diagram map (fig numbers reset for standalone doc) ─────────────────
DIAGRAM_MAP = {
    "09_secuencia": ("diagrama_secuencia_venta.png", 1,
        "Diagrama de secuencia del caso de uso Registrar Venta (CU01)."),
    "10_secuencia": ("diagrama_secuencia_inventario.png", 2,
        "Diagrama de secuencia del caso de uso Gestionar Inventario (CU03)."),
    "11_secuencia": ("diagrama_secuencia_compras.png", 3,
        "Diagrama de secuencia del caso de uso Gestionar Compras (CU08)."),
    "12_actividad": ("diagrama_actividad_venta.png", 4,
        "Diagrama de actividad del proceso de venta con verificacion de stock y vencimiento."),
    "13_actividad": ("diagrama_actividad_compra.png", 5,
        "Diagrama de actividad del proceso de compra y recepcion de productos."),
    "14_despliegue": ("diagrama_despliegue.png", 6,
        "Diagrama de despliegue de la infraestructura tecnologica propuesta."),
}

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
pf.line_spacing = 2.0

# ── Helpers ─────────────────────────────────────────────────────────────
def add_paragraph(text, bold=False, italic=False, alignment=None, font_size=None):
    p = doc.add_paragraph()
    if alignment: p.alignment = alignment
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(font_size or FONT_SIZE)
    run.bold = bold
    run.italic = italic
    p.paragraph_format.line_spacing = 2.0
    return p

def add_heading_text(text, level=1):
    p = doc.add_paragraph()
    if level == 1: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(FONT_SIZE)
    run.bold = True
    if level == 3: run.italic = True
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.space_before = Pt(12)
    return p

def add_image(image_path, width=BIG_IMG_W):
    full = os.path.join(BASE_DIR, image_path)
    if os.path.exists(full):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(full, width=width)
        p.paragraph_format.line_spacing = 1.0

def add_figure_caption(number, title):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"Figura {number}. ")
    run.font.name = FONT_NAME; run.font.size = Pt(FONT_SIZE); run.italic = True
    run2 = p.add_run(title)
    run2.font.name = FONT_NAME; run2.font.size = Pt(FONT_SIZE); run2.italic = True
    p.paragraph_format.line_spacing = 2.0

def add_table_caption(number, title):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(f"Tabla {number}")
    run.font.name = FONT_NAME; run.font.size = Pt(FONT_SIZE); run.bold = True
    p.paragraph_format.line_spacing = 2.0
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run2 = p2.add_run(title)
    run2.font.name = FONT_NAME; run2.font.size = Pt(FONT_SIZE); run2.italic = True
    p2.paragraph_format.line_spacing = 2.0

def add_markdown_table(lines):
    if not lines: return
    rows = []
    for line in lines:
        line = line.strip()
        if line.startswith("|") and line.endswith("|"):
            cells = [c.strip() for c in line.split("|")[1:-1]]
            rows.append(cells)
    if len(rows) < 2: return
    data_rows = [rows[0]]
    for r in rows[1:]:
        if not all(re.match(r"^[-:]+$", c) for c in r):
            data_rows.append(r)
    if len(data_rows) < 1: return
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
                if i == 0: run.bold = True
                p.paragraph_format.line_spacing = 1.15
    doc.add_paragraph()

def is_table_line(line):
    return line.strip().startswith("|") and line.strip().endswith("|")

def process_section(filename):
    filepath = os.path.join(SECTIONS_DIR, filename)
    if not os.path.exists(filepath):
        print(f"  SKIP: {filename}")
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
        if not line.strip() and not in_code_block and not in_html and not in_table:
            i += 1; continue

        if line.strip().startswith("<div") or line.strip().startswith("<p style"):
            in_html = True; i += 1; continue
        if in_html and ("</div>" in line or "</p>" in line):
            in_html = False; i += 1; continue
        if in_html:
            i += 1; continue

        if line.strip().startswith("```"):
            if in_code_block:
                in_code_block = False; i += 1; continue
            else:
                in_code_block = True
                if "plantuml" in line:
                    for key, (png, fnum, cap) in DIAGRAM_MAP.items():
                        if key in filename:
                            add_image(png, BIG_IMG_W)
                            add_figure_caption(fnum, cap)
                            break
                i += 1; continue
        if in_code_block:
            i += 1; continue

        if is_table_line(line):
            table_buffer.append(line)
            in_table = True; i += 1; continue
        elif in_table:
            in_table = False
            table_num = None; table_title = ""
            for j in range(max(0, i - len(table_buffer) - 5), i):
                prev = lines[j] if j < len(lines) else ""
                m = re.match(r"\*\*Tabla (\d+)\*\*", prev.strip())
                if m: table_num = m.group(1)
                if prev.strip().startswith("*") and prev.strip().endswith("*") and table_num:
                    table_title = prev.strip().strip("*")
            if table_num:
                add_table_caption(table_num, table_title)
            add_markdown_table(table_buffer)
            table_buffer = []; continue

        stripped = line.strip()
        if stripped.startswith("# "):
            add_heading_text(stripped[2:], level=1)
        elif stripped.startswith("## "):
            add_heading_text(stripped[3:], level=2)
        elif stripped.startswith("### "):
            add_heading_text(stripped[4:], level=3)
        elif stripped.startswith("\\newpage"):
            doc.add_page_break()
        elif stripped:
            parts = re.split(r'(\*\*.*?\*\*)', stripped)
            p = doc.add_paragraph()
            p.paragraph_format.line_spacing = 2.0
            for part in parts:
                if part.startswith("**") and part.endswith("**"):
                    run = p.add_run(part[2:-2]); run.bold = True
                else:
                    run = p.add_run(part)
                run.font.name = FONT_NAME; run.font.size = Pt(FONT_SIZE)
        i += 1

# ── Generate ────────────────────────────────────────────────────────────
print("=" * 60)
print("Generating Actividad 3 standalone APA 7 report")
print("=" * 60)

for filename in SECTION_ORDER:
    process_section(filename)

doc.save(OUTPUT_PATH)
print(f"\nSaved: {OUTPUT_PATH}")
print(f"File size: {os.path.getsize(OUTPUT_PATH) / 1024:.0f} KB")
