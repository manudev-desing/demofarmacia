#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Generador de presentacion Defensa Scrum - Farmacia Integracion del Norte
Universidad Privada Domingo Savio - Sistemas de Informacion II
12 slides, 16:9, tema medico/farmacia profesional.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ── Constants ──────────────────────────────────────────────────────────
PRIMARY    = RGBColor(0x1B, 0x3A, 0x5C)   # navy blue
ACCENT     = RGBColor(0x2C, 0x7D, 0xA0)   # teal
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_BG   = RGBColor(0xE8, 0xF1, 0xF5)   # light blue
DARK_TEXT   = RGBColor(0x1A, 0x1A, 0x1A)
GRAY_TEXT   = RGBColor(0x66, 0x66, 0x66)

FONT_NAME  = "Calibri"
SLIDE_W    = Inches(13.333)
SLIDE_H    = Inches(7.5)
MARGIN_L   = Inches(0.8)
MARGIN_R   = Inches(0.8)
MARGIN_TOP = Inches(1.5)   # below title bar
TITLE_TOP  = Inches(0.2)
TITLE_H    = Inches(1.1)
ACCENT_H   = Inches(0.07)
FOOTER_TOP = Inches(7.05)

FOOTER_TEXT = "UPSA - Sistemas de Informacion II - Junio 2026"

OUTPUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "Defensa_Scrum.pptx")

prs = Presentation()
prs.slide_width  = SLIDE_W
prs.slide_height = SLIDE_H

slide_num = [0]

# ── Helpers ─────────────────────────────────────────────────────────────

def _blank_slide():
    layout = prs.slide_layouts[6]  # blank
    return prs.slides.add_slide(layout)

def _set_slide_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def _add_title_bar(slide, title_text):
    """Navy title bar + teal accent line + white title text."""
    shp = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0), SLIDE_W, TITLE_H
    )
    shp.fill.solid()
    shp.fill.fore_color.rgb = PRIMARY
    shp.line.fill.background()

    ul = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), TITLE_H, SLIDE_W, ACCENT_H
    )
    ul.fill.solid()
    ul.fill.fore_color.rgb = ACCENT
    ul.line.fill.background()

    tf = shp.text_frame
    tf.word_wrap = True
    tf.margin_left = MARGIN_L
    tf.margin_right = MARGIN_R
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = FONT_NAME
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.LEFT

    # vertically center
    txBody = shp.text_frame._txBody
    bodyPr = txBody.find(qn('a:bodyPr'))
    bodyPr.set('anchor', 'ctr')

def _add_footer(slide):
    """Add UPSA footer with slide number."""
    tf_box = slide.shapes.add_textbox(
        MARGIN_L, FOOTER_TOP, Inches(11.5), Inches(0.35)
    )
    tf = tf_box.text_frame
    p = tf.paragraphs[0]
    run_f = p.add_run()
    run_f.text = FOOTER_TEXT
    run_f.font.name = FONT_NAME
    run_f.font.size = Pt(10)
    run_f.font.color.rgb = GRAY_TEXT

    run_n = p.add_run()
    run_n.text = "  |  " + str(slide_num[0])
    run_n.font.name = FONT_NAME
    run_n.font.size = Pt(10)
    run_n.font.color.rgb = GRAY_TEXT

    p.alignment = PP_ALIGN.LEFT

def _bullet_frame(slide, left, top, width, height, items,
                  font_size=Pt(20), spacing=Pt(10)):
    """Add text box with bullet items."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    tf.auto_size = None

    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.space_after = spacing
        p.level = 0
        p.alignment = PP_ALIGN.LEFT

        if isinstance(item, tuple):
            # (bold_prefix, normal_suffix)
            run_b = p.add_run()
            run_b.text = "\u2022  " + item[0]
            run_b.font.name = FONT_NAME
            run_b.font.size = font_size
            run_b.font.bold = True
            run_b.font.color.rgb = DARK_TEXT

            run_n = p.add_run()
            run_n.text = item[1]
            run_n.font.name = FONT_NAME
            run_n.font.size = font_size
            run_n.font.bold = False
            run_n.font.color.rgb = DARK_TEXT
        else:
            run = p.add_run()
            run.text = "\u2022  " + item
            run.font.name = FONT_NAME
            run.font.size = font_size
            run.font.color.rgb = DARK_TEXT

    return txBox

def _section_heading(slide, text, left, top, width=None, font_size=Pt(20)):
    """Teal section heading."""
    if width is None:
        width = Inches(5.6)
    txBox = slide.shapes.add_textbox(left, top, width, Inches(0.45))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = text
    p.font.name = FONT_NAME
    p.font.size = font_size
    p.font.bold = True
    p.font.color.rgb = ACCENT
    p.alignment = PP_ALIGN.LEFT

def _add_slide(title, bg_color, content_builder):
    """Template: blank slide, background, title bar, footer, content."""
    slide_num[0] += 1
    slide = _blank_slide()
    _set_slide_bg(slide, bg_color)
    _add_title_bar(slide, title)
    _add_footer(slide)
    content_builder(slide)
    return slide


# ══════════════════════════════════════════════════════════════════════════
# SLIDES
# ══════════════════════════════════════════════════════════════════════════

# ── SLIDE 1: PORTADA ────────────────────────────────────────────────────
s = _blank_slide()
_set_slide_bg(s, WHITE)

# Full-slide navy backdrop
cover_bg = s.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, SLIDE_H
)
cover_bg.fill.solid()
cover_bg.fill.fore_color.rgb = PRIMARY
cover_bg.line.fill.background()

# Teal stripe at bottom
stripe = s.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(0), Inches(6.3), SLIDE_W, Inches(1.2)
)
stripe.fill.solid()
stripe.fill.fore_color.rgb = ACCENT
stripe.line.fill.background()

# Title
tf = s.shapes.add_textbox(Inches(1.0), Inches(0.8), Inches(11.3), Inches(2.5))
tf.text_frame.word_wrap = True
p = tf.text_frame.paragraphs[0]
p.text = "Sistema de Gestion para\nFarmacia Integracion del Norte"
p.font.name = FONT_NAME
p.font.size = Pt(40)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

# Subtitle
tf2 = s.shapes.add_textbox(Inches(1.0), Inches(2.9), Inches(11.3), Inches(1.2))
tf2.text_frame.word_wrap = True
p2 = tf2.text_frame.paragraphs[0]
p2.text = "Defensa del Proyecto - Metodologia Scrum"
p2.font.name = FONT_NAME
p2.font.size = Pt(24)
p2.font.bold = False
p2.font.color.rgb = ACCENT
p2.alignment = PP_ALIGN.CENTER

# Separator
sep = s.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(4.5), Inches(4.0), Inches(4.33), Pt(2)
)
sep.fill.solid()
sep.fill.fore_color.rgb = ACCENT
sep.line.fill.background()

# Info lines
info_lines = [
    ("Integrantes: Delsy Noelia Cuellar Chung y Freddy Emmanuel Ponce", False),
    ("Sistemas de Informacion II", True),
    ("Docente: Requena Llorentty Jimmy Nataniel", False),
    ("Universidad Privada Domingo Savio", True),
    ("Santa Cruz de la Sierra, Junio 2026", False),
]
y_start = Inches(4.3)
for i, (text, is_bold) in enumerate(info_lines):
    tb = s.shapes.add_textbox(Inches(2.0), y_start + Inches(i * 0.4),
                               Inches(9.3), Inches(0.4))
    p_i = tb.text_frame.paragraphs[0]
    p_i.text = text
    p_i.font.name = FONT_NAME
    p_i.font.size = Pt(17)
    p_i.font.bold = is_bold
    p_i.font.color.rgb = WHITE
    p_i.alignment = PP_ALIGN.CENTER

slide_num[0] = 1
_add_footer(s)


# ── SLIDE 2: PROBLEMA ───────────────────────────────────────────────────
def _s2(slide):
    items = [
        "Registros manuales en libros fisicos sin respaldo digital",
        "Perdida de control de inventario: desconocimiento de stock real",
        "Vencimientos no alertados sistematicamente: deteccion aleatoria",
        "Toma de decisiones basada en experiencia, no en datos",
        "Procesos ineficientes: busquedas manuales, calculos repetitivos",
        "Riesgo de perdidas economicas y desorden administrativo",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.0),
                  items, font_size=Pt(20), spacing=Pt(12))

_add_slide("Problema Identificado", LIGHT_BG, _s2)


# ── SLIDE 3: OBJETIVOS ──────────────────────────────────────────────────
def _s3(slide):
    items = [
        "Aplicar Scrum completo: roles, ceremonias, artefactos, 3 sprints",
        "Desarrollar software funcional con frontend + backend + base de datos",
        "Implementar dashboard con KPIs y alertas de vencimiento",
        "Validar con pruebas automatizadas (pytest, 100% pass)",
        "Documentar proceso Scrum: 8 artefactos tecnicos y de gestion",
        "Demostrar competencias en Sistemas de Informacion II",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.0),
                  items, font_size=Pt(20), spacing=Pt(12))

_add_slide("Objetivos del Proyecto", WHITE, _s3)


# ── SLIDE 4: ROLES SCRUM ────────────────────────────────────────────────
def _s4(slide):
    rows, cols = 4, 3
    tbl_left = MARGIN_L
    tbl_top = MARGIN_TOP
    tbl_w = Inches(11.7)
    tbl_h = Inches(3.6)

    table_shape = slide.shapes.add_table(rows, cols, tbl_left, tbl_top, tbl_w, tbl_h)
    table = table_shape.table

    table.columns[0].width = int(Inches(3.0))
    table.columns[1].width = int(Inches(3.4))
    table.columns[2].width = int(Inches(5.3))

    headers = ["Rol Scrum", "Responsable", "Responsabilidades"]
    data = [
        ["Product Owner",
         "Delsy Noelia Cuellar Chung",
         "Definir y priorizar el Product Backlog, validar entregables, representar al cliente (docente)"],
        ["Scrum Master",
         "Freddy Emmanuel Ponce",
         "Facilitar ceremonias, eliminar impedimentos, asegurar practicas Scrum, gestionar repositorio y CI/CD"],
        ["Development Team",
         "Ambos (Delsy + Freddy)",
         "Desarrollo full-stack: Delsy enfasis Frontend, Freddy enfasis Backend. Ambos desarrollan, prueban y despliegan"],
    ]

    # Header row
    for c in range(cols):
        cell = table.cell(0, c)
        cell.text = ""
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        run = p.add_run()
        run.text = headers[c]
        run.font.name = FONT_NAME
        run.font.size = Pt(17)
        run.font.bold = True
        run.font.color.rgb = WHITE
        # header bg
        tcPr = cell._tc.get_or_add_tcPr()
        solidFill = tcPr.makeelement(qn('a:solidFill'), {})
        srgbClr = solidFill.makeelement(qn('a:srgbClr'), {'val': '1B3A5C'})
        solidFill.append(srgbClr)
        tcPr.append(solidFill)
        cell.margin_left = Inches(0.15)
        cell.margin_right = Inches(0.15)
        cell.margin_top = Inches(0.08)
        cell.margin_bottom = Inches(0.08)

    # Data rows
    for r in range(1, rows):
        for c in range(cols):
            cell = table.cell(r, c)
            cell.text = ""
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            run = p.add_run()
            run.text = data[r-1][c]
            run.font.name = FONT_NAME
            run.font.size = Pt(15)
            run.font.bold = (c == 0)
            run.font.color.rgb = DARK_TEXT
            # alternate row bg
            tcPr = cell._tc.get_or_add_tcPr()
            solidFill = tcPr.makeelement(qn('a:solidFill'), {})
            bg_val = 'E8F1F5' if r % 2 == 1 else 'FFFFFF'
            srgbClr = solidFill.makeelement(qn('a:srgbClr'), {'val': bg_val})
            solidFill.append(srgbClr)
            tcPr.append(solidFill)
            cell.margin_left = Inches(0.15)
            cell.margin_right = Inches(0.15)
            cell.margin_top = Inches(0.06)
            cell.margin_bottom = Inches(0.06)

    # Left: Role note
    note_box = slide.shapes.add_textbox(MARGIN_L, tbl_top + tbl_h + Inches(0.3),
                                         Inches(5.3), Inches(2.2))
    note_tf = note_box.text_frame
    note_tf.word_wrap = True
    p_note = note_tf.paragraphs[0]
    p_note.text = "Nota: Ambos miembros trabajan como Development Team full-stack. La especializacion (Frontend/Backend) refleja enfasis, no exclusion."
    p_note.font.name = FONT_NAME
    p_note.font.size = Pt(11)
    p_note.font.color.rgb = GRAY_TEXT
    p_note.alignment = PP_ALIGN.LEFT

    # Vertical separator
    vsep = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(6.4), tbl_top + tbl_h + Inches(0.3), Pt(2), Inches(2.2)
    )
    vsep.fill.solid()
    vsep.fill.fore_color.rgb = ACCENT
    vsep.line.fill.background()

    # Right: 4 SM Value Areas
    _section_heading(slide, "Scrum Master — 4 Areas de Valor", Inches(6.7),
                     tbl_top + tbl_h + Inches(0.3), width=Inches(5.3), font_size=Pt(14))
    sm_items = [
        ("Servicio al Product Owner: ", "Gestion del Product Backlog, definicion de objetivos claros, facilitar empirismo en priorizacion."),
        ("Servicio al Development Team: ", "Coaching en autogestion, eliminacion de impedimentos, facilitacion de eventos Scrum."),
        ("Servicio a la Organizacion: ", "Liderar adopcion de Scrum, colaboracion con stakeholders, eliminar barreras organizacionales."),
        ("Liderazgo como Servicio: ", "Ensenar practicas agiles, promover mejora continua, proteger al equipo de interferencias."),
    ]
    _bullet_frame(slide, Inches(6.7), tbl_top + tbl_h + Inches(0.85),
                  Inches(5.3), Inches(1.7), sm_items, font_size=Pt(11), spacing=Pt(4))

_add_slide("Roles Scrum", WHITE, _s4)


# ── SLIDE 5: DEFINITION OF DONE ─────────────────────────────────────────
def _s5_dod(slide):
    """8 DoD criteria in 2-column layout."""
    _section_heading(slide, "Definition of Done — 8 Criterios Verificables", MARGIN_L, MARGIN_TOP,
                     width=Inches(11.5), font_size=Pt(22))

    dod_criteria = [
        ("1. Codigo versionado en GitHub: ", "Commit descriptivo, branch mergeada a main."),
        ("2. Pruebas unitarias pasando: ", "Minimo 3 test cases por endpoint. pytest todo verde."),
        ("3. Codigo revisado por companero: ", "PR creado, revisado y aprobado. Sin self-merge."),
        ("4. Demo al Product Owner: ", "Funcionalidad demostrada en vivo. PO da sign-off explicito."),
        ("5. Documentacion actualizada: ", "Endpoints documentados. README actualizado si cambio."),
        ("6. Criterios de aceptacion cumplidos: ", "Todos los criterios de la historia verificados."),
        ("7. Sin errores de linter/formato: ", "Estilo de codigo consistente. Sin warnings."),
        ("8. Datos de prueba coherentes: ", "Seed data refleja escenarios realistas de farmacia."),
    ]

    # Left column (criteria 1-4)
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP + Inches(0.65), Inches(5.6), Inches(4.2),
                  dod_criteria[:4], font_size=Pt(15), spacing=Pt(10))

    # Vertical separator
    vsep = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(6.65), MARGIN_TOP + Inches(0.5), Pt(2), Inches(4.5)
    )
    vsep.fill.solid()
    vsep.fill.fore_color.rgb = ACCENT
    vsep.line.fill.background()

    # Right column (criteria 5-8)
    _bullet_frame(slide, Inches(6.9), MARGIN_TOP + Inches(0.65), Inches(5.6), Inches(4.2),
                  dod_criteria[4:], font_size=Pt(15), spacing=Pt(10))

    # Verification process note at bottom
    note_box = slide.shapes.add_textbox(MARGIN_L, Inches(5.8), Inches(11.5), Inches(1.0))
    note_tf = note_box.text_frame
    note_tf.word_wrap = True
    p = note_tf.paragraphs[0]
    p.text = "Proceso: Developer implementa → Reviewer aprueba PR → PO valida demo → Historia marcada Done en Trello."
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.italic = True
    p.font.color.rgb = GRAY_TEXT
    p.alignment = PP_ALIGN.LEFT

_add_slide("Definition of Done", WHITE, _s5_dod)


# ── SLIDE 6: PRODUCT BACKLOG ────────────────────────────────────────────
def _s5(slide):
    # MoSCoW sections in two columns
    left_x = MARGIN_L
    right_x = Inches(7.0)
    col_w = Inches(5.5)

    # Left column: Must Have + Should Have
    _section_heading(slide, "Must Have (7 historias)", left_x, MARGIN_TOP)
    must_items = [
        "Login y autenticacion de usuarios",
        "Registrar venta con productos",
        "Consultar medicamento por nombre",
        "Gestionar inventario completo",
        "Generar alerta de vencimiento",
        "Dashboard con KPIs basicos",
        "Registrar entrada de productos",
    ]
    _bullet_frame(slide, left_x, MARGIN_TOP + Inches(0.55), col_w, Inches(2.6),
                  must_items, font_size=Pt(14), spacing=Pt(3))

    _section_heading(slide, "Should Have (6 historias)", left_x,
                     MARGIN_TOP + Inches(3.1))
    should_items = [
        "Reporte de stock minimo",
        "Reporte de ventas",
        "Gestion de compras",
        "Gestion de usuarios",
        "Catalogo de productos",
        "Gestion de proveedores",
    ]
    _bullet_frame(slide, left_x, MARGIN_TOP + Inches(3.65), col_w, Inches(2.2),
                  should_items, font_size=Pt(14), spacing=Pt(3))

    # Right column: Could Have + Won't Have
    _section_heading(slide, "Could Have (5 historias)", right_x, MARGIN_TOP)
    could_items = [
        "Registrar sustancia controlada",
        "Gestion de clientes",
        "Gestion de categorias",
        "Reportes avanzados / filtros",
        "Exportacion de datos CSV/Excel",
    ]
    _bullet_frame(slide, right_x, MARGIN_TOP + Inches(0.55), col_w, Inches(2.2),
                  could_items, font_size=Pt(14), spacing=Pt(3))

    _section_heading(slide, "Won't Have (5 historias)", right_x,
                     MARGIN_TOP + Inches(3.1))
    wont_items = [
        "Facturacion electronica (SIN)",
        "Soporte para lector de codigo de barras",
        "Aplicacion movil nativa",
        "Soporte multi-sucursal",
        "Analitica avanzada / ML",
    ]
    _bullet_frame(slide, right_x, MARGIN_TOP + Inches(3.65), col_w, Inches(2.2),
                  wont_items, font_size=Pt(14), spacing=Pt(3))

    # Total note at bottom
    txBox = slide.shapes.add_textbox(MARGIN_L, Inches(6.4), Inches(11.5), Inches(0.45))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "Total: 25 historias de usuario  |  MVP: Must Have (7)  |  Cobertura activa: 69% del backlog"
    p.font.name = FONT_NAME
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT
    p.alignment = PP_ALIGN.LEFT

_add_slide("Product Backlog - MoSCoW", LIGHT_BG, _s5)


# ── SLIDE 6: PLANNING POKER ─────────────────────────────────────────────
def _s6(slide):
    items = [
        "Secuencia Fibonacci (1, 2, 3, 5, 8, 13, 21) - herramienta planningpoker.live",
        "Story Points totales: 110 SP en 25 historias de usuario",
        "4 divergencias resueltas mediante discusion y re-votacion",
        ("Distribucion por sprint: ", "Sprint 1 = 26 SP | Sprint 2 = 42 SP | Sprint 3 = 42 SP"),
        "Velocidad esperada: 25-35 SP por sprint (equipo de 2 personas)",
        "Regla del equipo: estimacion consensuada, 1 SP = 1-2 horas de trabajo real",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.0),
                  items, font_size=Pt(19), spacing=Pt(12))

_add_slide("Planning Poker - Estimacion", WHITE, _s6)


# ── SLIDE 7: SPRINT 1 ───────────────────────────────────────────────────
def _s7(slide):
    items = [
        ("HU-22 Login: ", "Autenticacion con roles, sesiones, bloqueo por intentos (3 SP, 12h)"),
        ("HU-04 Consultar Medicamento: ", "Busqueda incremental, ficha de producto, stock y precio (2 SP, 13h)"),
        ("HU-24 Catalogo: ", "CRUD completo de productos con validaciones (5 SP, 18h)"),
        ("HU-01 Registrar Venta: ", "Seleccion de productos, calculo de total, descuento de stock (8 SP, 20h)"),
        ("HU-23 Dashboard: ", "KPIs basicos, alertas de vencimiento, graficos Chart.js (8 SP, 15h)"),
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(4.5),
                  items, font_size=Pt(17), spacing=Pt(10))

    # Summary box
    txBox = slide.shapes.add_textbox(MARGIN_L, Inches(5.5), Inches(11.5), Inches(1.2))
    tf = txBox.text_frame
    tf.word_wrap = True

    p1 = tf.paragraphs[0]
    p1.text = "Sprint 1: 26 SP | ~78 horas | 5 historias Must Have | Duracion: 2 semanas"
    p1.font.name = FONT_NAME
    p1.font.size = Pt(18)
    p1.font.bold = True
    p1.font.color.rgb = ACCENT
    p1.alignment = PP_ALIGN.LEFT

    p2 = tf.add_paragraph()
    p2.text = "Objetivo: Implementar nucleo del sistema (auth, catalogo, ventas, dashboard con alertas)"
    p2.font.name = FONT_NAME
    p2.font.size = Pt(16)
    p2.font.color.rgb = DARK_TEXT
    p2.alignment = PP_ALIGN.LEFT

    p3 = tf.add_paragraph()
    p3.text = "Seguimiento: Tablero Trello con columnas To Do / In Progress / Done y etiquetas por tipo de tarea (Backend, Frontend, DB, Test)"
    p3.font.name = FONT_NAME
    p3.font.size = Pt(14)
    p3.font.color.rgb = GRAY_TEXT
    p3.alignment = PP_ALIGN.LEFT

    p4 = tf.add_paragraph()
    p4.text = "Tareas tecnicas desglosadas en <4h cada una (37 tareas en Trello: 1-4h c/u). Ver Sprint Backlog."
    p4.font.name = FONT_NAME
    p4.font.size = Pt(13)
    p4.font.color.rgb = GRAY_TEXT
    p4.alignment = PP_ALIGN.LEFT

_add_slide("Sprint 1 - Nucleo del Sistema", LIGHT_BG, _s7)


# ── SLIDE 8: CRONOGRAMA DE SPRINTS ──────────────────────────────────────
def _s8_cronograma(slide):
    """Gantt-style 3-sprint timeline."""
    sprints = [
        ("Sprint 1 — Fundaciones",
         "Sem 1-2",
         "Auth, catalogo, ventas basicas, dashboard inicial. 26 SP / 78h.",
         ACCENT),  # teal (lighter)
        ("Sprint 2 — Inventario y Reportes",
         "Sem 3-4",
         "Inventario completo, alertas, compras, reportes, Chart.js. 42 SP.",
         RGBColor(0x1B, 0x5A, 0x7C)),  # medium teal
        ("Sprint 3 — Controlados y Refinamiento",
         "Sem 5-6",
         "Sustancias controladas, gestion usuarios, UI refinamiento, pruebas finales. 42 SP.",
         PRIMARY),  # navy (darkest)
    ]

    bar_top = MARGIN_TOP
    bar_h = Inches(1.4)
    bar_gap = Inches(0.15)
    bar_w = Inches(11.7)

    for i, (title, weeks, desc, color) in enumerate(sprints):
        y = bar_top + i * (bar_h + bar_gap)

        # Sprint bar background
        bar = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, MARGIN_L, y, bar_w, bar_h
        )
        bar.fill.solid()
        bar.fill.fore_color.rgb = color
        bar.line.fill.background()

        # Title inside bar
        tb = slide.shapes.add_textbox(MARGIN_L + Inches(0.3), y + Inches(0.1),
                                       Inches(5.5), Inches(0.5))
        p_title = tb.text_frame.paragraphs[0]
        p_title.text = title
        p_title.font.name = FONT_NAME
        p_title.font.size = Pt(18)
        p_title.font.bold = True
        p_title.font.color.rgb = WHITE

        # Weeks badge (right side)
        wk_badge = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(11.0), y + Inches(0.15), Inches(1.3), Inches(0.4)
        )
        wk_badge.fill.solid()
        wk_badge.fill.fore_color.rgb = WHITE
        wk_badge.line.fill.background()
        wk_tf = wk_badge.text_frame
        wk_p = wk_tf.paragraphs[0]
        wk_p.text = weeks
        wk_p.font.name = FONT_NAME
        wk_p.font.size = Pt(11)
        wk_p.font.bold = True
        wk_p.font.color.rgb = color
        wk_p.alignment = PP_ALIGN.CENTER

        # Description
        desc_box = slide.shapes.add_textbox(MARGIN_L + Inches(0.3), y + Inches(0.6),
                                             Inches(10.5), Inches(0.6))
        desc_p = desc_box.text_frame.paragraphs[0]
        desc_p.text = desc
        desc_p.font.name = FONT_NAME
        desc_p.font.size = Pt(14)
        desc_p.font.color.rgb = WHITE

    # Footer note
    note_box = slide.shapes.add_textbox(MARGIN_L, Inches(6.3), Inches(11.5), Inches(0.5))
    note_p = note_box.text_frame.paragraphs[0]
    note_p.text = "Sprints de 2 semanas cada uno. Total: 6 semanas, 110 SP, 25 historias de usuario. Fuente: Acta de Constitucion."
    note_p.font.name = FONT_NAME
    note_p.font.size = Pt(12)
    note_p.font.italic = True
    note_p.font.color.rgb = GRAY_TEXT
    note_p.alignment = PP_ALIGN.LEFT

_add_slide("Cronograma de Sprints", WHITE, _s8_cronograma)


# ── SLIDE 9: ARQUITECTURA ───────────────────────────────────────────────
def _s8(slide):
    items = [
        ("Backend: ", "Python + Flask (microframework), endpoints REST JSON"),
        ("Base de datos: ", "SQLite (sin servidor, portatil, ideal para PyME)"),
        ("Frontend: ", "HTML5 + CSS3 + JavaScript vanilla + Chart.js para graficos"),
        ("Estructura DB: ", "12 tablas (usuarios, medicamentos, ventas, detalle_venta, proveedores, compras, entradas, categorias, clientes, controlados, ajustes_stock, alertas)"),
        ("API: ", "24 endpoints REST documentados (CRUD, busqueda, reportes, dashboard)"),
        ("Autenticacion: ", "Session-based con werkzeug.security + decorador @login_required"),
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.0),
                  items, font_size=Pt(18), spacing=Pt(10))

_add_slide("Arquitectura del Sistema", WHITE, _s8)


# ── SLIDE 9: DASHBOARD ──────────────────────────────────────────────────
def _s9(slide):
    items = [
        "8 KPIs en tiempo real: ventas del dia, ventas del mes, total productos, stock bajo, alertas activas, top 5 productos, grafico de ventas 7 dias, productos proximos a vencer",
        "Alertas de vencimiento: notificacion visual de productos vencidos y por vencer (proximos 30 dias)",
        "Graficos con Chart.js: barras (top productos), linea (tendencia de ventas), doughnut (categorias)",
        "5 vistas principales: Dashboard general, Inventario, Ventas, Compras, Alertas",
        "Diseno responsive: operable en desktop y tablet (uso en mostrador de farmacia)",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.0),
                  items, font_size=Pt(19), spacing=Pt(12))

_add_slide("Dashboard y KPIs", LIGHT_BG, _s9)


# ── SLIDE 10: PRUEBAS ───────────────────────────────────────────────────
def _s10(slide):
    items = [
        "Framework: pytest con cliente de prueba de Flask (test_app.py)",
        "20 tests ejecutados - 20 PASS - 0 FAIL - 0 ERROR",
        "Cobertura: autenticacion (login/logout/proteccion de rutas), CRUD productos, busqueda, ventas con descuento de stock, validacion de stock negativo, dashboard KPIs",
        "Validacion de reglas de negocio: no permitir stock negativo, sustancias controladas requieren datos obligatorios, bloqueo tras 3 intentos fallidos de login",
        "Metodologia: TDD parcial - pruebas escritas junto al codigo, ejecucion automatica pre-commit",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.0),
                  items, font_size=Pt(19), spacing=Pt(12))

_add_slide("Pruebas - 20/20 PASS", WHITE, _s10)


# ── SLIDE 11: ODS + EJES TRANSVERSALES ──────────────────────────────────
def _s11(slide):
    # Two columns
    left_x = MARGIN_L
    right_x = Inches(6.8)
    col_w = Inches(5.6)

    # Left: ODS
    _section_heading(slide, "Objetivos de Desarrollo Sostenible", left_x, MARGIN_TOP)
    ods_items = [
        ("ODS 8 - Trabajo Decente y Crecimiento Economico: ",
         "Digitalizacion de PyME farmaceutica promueve productividad y formalizacion"),
        ("ODS 9 - Industria, Innovacion e Infraestructura: ",
         "Tecnologia accesible (Flask+SQLite) como motor de innovacion en pequenas empresas"),
        ("ODS 17 - Alianzas para Lograr los Objetivos: ",
         "Colaboracion universidad-empresa: UPSA + Farmacia Integracion del Norte"),
    ]
    _bullet_frame(slide, left_x, MARGIN_TOP + Inches(0.55), col_w, Inches(3.2),
                  ods_items, font_size=Pt(13), spacing=Pt(6))

    # Right: Ejes Transversales
    _section_heading(slide, "Ejes Transversales UPSA", right_x, MARGIN_TOP)
    ejes_items = [
        ("Emprendedurismo responsable: ",
         "Solucion de bajo costo para PyME real. Escalable y sostenible. Enfoque en retorno social y economico."),
        ("Inteligencia Artificial: ",
         "Uso de IA generativa como asistente en el desarrollo (generacion de codigo base, revision, documentacion). No reemplaza criterio del desarrollador."),
        ("Investigacion + Accion: ",
         "Entrevista diagnostica real a la farmacia. Sistema construido sobre necesidades concretas, no supuestos."),
    ]
    _bullet_frame(slide, right_x, MARGIN_TOP + Inches(0.55), col_w, Inches(3.2),
                  ejes_items, font_size=Pt(13), spacing=Pt(6))

    # Separator
    vsep = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(6.55), MARGIN_TOP, Pt(2), Inches(5.0)
    )
    vsep.fill.solid()
    vsep.fill.fore_color.rgb = ACCENT
    vsep.line.fill.background()

    # Bottom note
    txBox = slide.shapes.add_textbox(MARGIN_L, Inches(5.6), Inches(11.5), Inches(0.9))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "El proyecto integra objetivos globales (ODS) con la mision institucional de UPSA: formar profesionales que resuelvan problemas reales con tecnologia y responsabilidad social."
    p.font.name = FONT_NAME
    p.font.size = Pt(14)
    p.font.italic = True
    p.font.color.rgb = GRAY_TEXT
    p.alignment = PP_ALIGN.LEFT

_add_slide("ODS y Ejes Transversales", LIGHT_BG, _s11)


# ── SLIDE 14: RUBRICA DE EVALUACION ─────────────────────────────────────
def _s14_rubrica(slide):
    """Maps project artifacts to evaluation rubric criteria."""
    _section_heading(slide, "Cumplimiento de Rubrica de Evaluacion", MARGIN_L, MARGIN_TOP,
                     width=Inches(11.5), font_size=Pt(22))

    criteria = [
        ("Product Backlog (3.0 pts): ", "25 HU con MoSCoW (Slide 6). 110 SP con Planning Poker documentado (Slide 7). Cumple: 20+ HU, estimaciones, priorizacion completa."),
        ("Sprint Backlog y Sprint 1 (2.5 pts): ", "Sprint 1: 26 SP, 5 historias Must Have, tareas <4h en Trello (Slide 8). Tablero Trello configurado con flujo To Do / In Progress / Done."),
        ("Definition of Done y Roles (2.0 pts): ", "8 criterios DoD verificables (Slide 5). Roles formalmente asignados y documentados (Slide 4)."),
        ("Acta de Constitucion (1.5 pts): ", "Acta completa con vision clara, usuarios objetivo, funcionalidades. Cronograma de 3 sprints viable (Slide 9)."),
        ("Informe APA 7 y Defensa (1.0 pts): ", "Informe APA 7 riguroso entregado por separado. Defensa con capturas de pantalla del sistema funcional y tablero Trello."),
    ]

    y = MARGIN_TOP + Inches(0.6)
    for i, (prefix, suffix) in enumerate(criteria):
        txBox = slide.shapes.add_textbox(MARGIN_L, y, Inches(11.5), Inches(0.95))
        tf = txBox.text_frame
        tf.word_wrap = True

        # Criterion name + points (bold, teal)
        p1 = tf.paragraphs[0]
        p1.space_after = Pt(2)
        run_b = p1.add_run()
        run_b.text = "\u2022  " + prefix
        run_b.font.name = FONT_NAME
        run_b.font.size = Pt(15)
        run_b.font.bold = True
        run_b.font.color.rgb = ACCENT

        # Evidence description (normal, dark)
        p2 = tf.add_paragraph()
        p2.space_after = Pt(2)
        run_n = p2.add_run()
        run_n.text = "     " + suffix
        run_n.font.name = FONT_NAME
        run_n.font.size = Pt(13)
        run_n.font.color.rgb = DARK_TEXT

        y += Inches(1.05)

    # Total score badge
    total_bg = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.5), Inches(6.15), Inches(4.33), Inches(0.55)
    )
    total_bg.fill.solid()
    total_bg.fill.fore_color.rgb = PRIMARY
    total_bg.line.fill.background()

    total_tb = slide.shapes.add_textbox(Inches(4.5), Inches(6.15), Inches(4.33), Inches(0.55))
    total_tf = total_tb.text_frame
    total_tf.word_wrap = True
    total_p = total_tf.paragraphs[0]
    total_p.text = "Puntaje Maximo Objetivo: 10 / 10"
    total_p.font.name = FONT_NAME
    total_p.font.size = Pt(20)
    total_p.font.bold = True
    total_p.font.color.rgb = WHITE
    total_p.alignment = PP_ALIGN.CENTER

_add_slide("Rubrica de Evaluacion", LIGHT_BG, _s14_rubrica)


# ── SLIDE 14: CONCLUSIONES Y Q&A ────────────────────────────────────────
def _s12(slide):
    items = [
        "Scrum aplicado integralmente: 3 sprints, 25 HU, 110 SP, 8 artefactos documentados",
        "Software funcional entregado: autenticacion, inventario, ventas, compras, dashboard con KPIs",
        "Calidad validada: 20/20 tests automatizados PASS, reglas de negocio verificadas",
        "Tecnologia accesible: Flask + SQLite + vanilla JS, sin costos de licencia, portable",
        "Alineado con ODS 8, 9, 17 y ejes transversales UPSA",
        "Proyecto demuestra competencias en Sistemas de Informacion II: analisis, diseno, desarrollo, pruebas, documentacion",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(4.0),
                  items, font_size=Pt(19), spacing=Pt(10))

    # Q&A box
    qa_box = slide.shapes.add_textbox(MARGIN_L, Inches(5.6), Inches(11.5), Inches(1.0))
    tf = qa_box.text_frame
    tf.word_wrap = True

    p1 = tf.paragraphs[0]
    p1.text = "Preguntas y Respuestas"
    p1.font.name = FONT_NAME
    p1.font.size = Pt(28)
    p1.font.bold = True
    p1.font.color.rgb = ACCENT
    p1.alignment = PP_ALIGN.CENTER

    p2 = tf.add_paragraph()
    p2.text = "Gracias por su atencion"
    p2.font.name = FONT_NAME
    p2.font.size = Pt(20)
    p2.font.color.rgb = PRIMARY
    p2.alignment = PP_ALIGN.CENTER

_add_slide("Conclusiones y Q&A", WHITE, _s12)


# ── Save ─────────────────────────────────────────────────────────────────
prs.save(OUTPUT_PATH)
print(f"Presentacion generada exitosamente: {OUTPUT_PATH}")
print(f"Total slides: {len(prs.slides)}")
