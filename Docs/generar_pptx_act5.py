#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Generador de presentacion Defensa Actividad 5 - Sprint 1
Farmacia Integracion del Norte - UPSA - Sistemas de Informacion II
10 slides, 16:9, tema navy/teal profesional.
Solo contenido Sprint 1. ODS 9 + 16. Sostenibilidad. Tecnologias emergentes e IA.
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
SUST_GREEN  = RGBColor(0x2E, 0x7D, 0x32)   # sustainability green
COMPL_GREEN = RGBColor(0x2E, 0x7D, 0x32)   # completed status
ALERT_RED    = RGBColor(0xC6, 0x28, 0x28)   # expiry alert red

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

FOOTER_TEXT = "UPSA - Sistemas de Informacion II - Actividad 5 - Junio 2026"

OUTPUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "Defensa_Actividad5.pptx")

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

def _set_cell_bg(cell, hex_color):
    """Set solid background color on a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    solidFill = tcPr.makeelement(qn('a:solidFill'), {})
    srgbClr = solidFill.makeelement(qn('a:srgbClr'), {'val': hex_color})
    solidFill.append(srgbClr)
    tcPr.append(solidFill)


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
p2.text = "Actividad 5 — Defensa Sprint 1"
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


# ── SLIDE 3: OBJETIVOS SPRINT 1 ─────────────────────────────────────────
def _s3(slide):
    items = [
        ("Objetivo Sprint 1: ", "Construir el nucleo del sistema — autenticacion, catalogo de productos, registro de ventas con validacion de stock y control de sustancias controladas, dashboard con KPIs."),
        "Entregar software funcional con frontend SPA + backend REST API + base de datos SQLite.",
        "Validar con pruebas automatizadas: 20/20 tests PASS con pytest, reglas de negocio verificadas.",
        ("Sostenibilidad: ", "Reducir desperdicio farmaceutico mediante alertas de vencimiento automatizadas (rojo <= 7 dias, amarillo <= 30 dias)."),
        "Demostrar competencias en Sistemas de Informacion II: analisis, diseno, desarrollo, pruebas bajo metodologia Scrum.",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.0),
                  items, font_size=Pt(19), spacing=Pt(14))

_add_slide("Objetivos del Sprint 1", WHITE, _s3)


# ── SLIDE 4: EQUIPO SCRUM ───────────────────────────────────────────────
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

    headers = ["Rol Scrum", "Responsable", "Responsabilidades en Sprint 1"]
    data = [
        ["Product Owner",
         "Delsy Noelia Cuellar Chung",
         "Priorizar Sprint Backlog, validar entregables (demo semanal), representar necesidades de la farmacia"],
        ["Scrum Master",
         "Freddy Emmanuel Ponce",
         "Facilitar daily standups, eliminar impedimentos tecnicos, asegurar Definition of Done, gestionar repositorio GitHub"],
        ["Development Team",
         "Ambos (Delsy + Freddy)",
         "Desarrollo full-stack Sprint 1: Delsy (Frontend, Dashboard, Chart.js). Freddy (Backend, API, DB, Auth). Ambos prueban y despliegan"],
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
        _set_cell_bg(cell, '1B3A5C')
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
            bg_val = 'E8F1F5' if r % 2 == 1 else 'FFFFFF'
            _set_cell_bg(cell, bg_val)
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

    # Right: Ceremonias Sprint 1
    _section_heading(slide, "Ceremonias Scrum — Sprint 1", Inches(6.7),
                     tbl_top + tbl_h + Inches(0.3), width=Inches(5.3), font_size=Pt(14))
    cer_items = [
        ("Sprint Planning: ", "Seleccion de 5 HU Must Have del Product Backlog. Definicion de Sprint Goal."),
        ("Daily Standup: ", "Reuniones diarias de 15 min. Sincronizacion de avances y bloqueos."),
        ("Sprint Review: ", "Demo del sistema funcional al PO/docente. Retroalimentacion para Sprint 2."),
        ("Sprint Retrospective: ", "Reflexion sobre el proceso. Identificacion de mejoras para siguiente sprint."),
    ]
    _bullet_frame(slide, Inches(6.7), tbl_top + tbl_h + Inches(0.85),
                  Inches(5.3), Inches(1.7), cer_items, font_size=Pt(11), spacing=Pt(4))

_add_slide("Equipo Scrum — Sprint 1", WHITE, _s4)


# ── SLIDE 5: SPRINT 1 BACKLOG (TABLE) ───────────────────────────────────
def _s5_backlog(slide):
    """Sprint 1 backlog as table: US-ID, Nombre, SP, Horas, Asignado, Estado."""
    _section_heading(slide, "Sprint 1 Backlog — 5 Historias Must Have", MARGIN_L, MARGIN_TOP,
                     width=Inches(11.5), font_size=Pt(22))

    rows, cols = 6, 6
    tbl_left = MARGIN_L
    tbl_top = MARGIN_TOP + Inches(0.6)
    tbl_w = Inches(11.7)
    tbl_h = Inches(3.4)

    table_shape = slide.shapes.add_table(rows, cols, tbl_left, tbl_top, tbl_w, tbl_h)
    table = table_shape.table

    # Column widths
    col_widths = [Inches(1.3), Inches(3.8), Inches(1.0), Inches(1.0), Inches(1.3), Inches(3.3)]
    for i, w in enumerate(col_widths):
        table.columns[i].width = int(w)

    headers = ["ID", "Historia de Usuario", "SP", "Horas", "Asignado", "Estado"]
    data = [
        ["US-001", "Login y Autenticacion (roles, sesiones, bloqueo por intentos fallidos)", "3", "12h", "Freddy", "COMPLETADO"],
        ["US-002", "Consultar Medicamentos (busqueda incremental, ficha con stock y precio)", "2", "13h", "Delsy", "COMPLETADO"],
        ["US-003", "CRUD Productos / Catalogo (alta, baja, modificacion, validaciones)", "5", "16h", "Freddy", "COMPLETADO"],
        ["US-004", "Registrar Venta (seleccion productos, calculo total, descuento de stock, validacion stock negativo)", "8", "19h", "Freddy", "COMPLETADO"],
        ["US-005", "Dashboard + Alertas Vencimiento (8 KPIs, graficos Chart.js, alertas rojo/amarillo)", "8", "18h", "Delsy", "COMPLETADO"],
    ]

    # Header row
    for c in range(cols):
        cell = table.cell(0, c)
        cell.text = ""
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER if c != 1 else PP_ALIGN.LEFT
        run = p.add_run()
        run.text = headers[c]
        run.font.name = FONT_NAME
        run.font.size = Pt(15)
        run.font.bold = True
        run.font.color.rgb = WHITE
        _set_cell_bg(cell, '1B3A5C')
        cell.margin_left = Inches(0.1)
        cell.margin_right = Inches(0.1)
        cell.margin_top = Inches(0.06)
        cell.margin_bottom = Inches(0.06)

    # Data rows
    for r in range(1, rows):
        for c in range(cols):
            cell = table.cell(r, c)
            cell.text = ""
            p = cell.text_frame.paragraphs[0]
            # Center all columns except description (col 1)
            if c == 1:
                p.alignment = PP_ALIGN.LEFT
            else:
                p.alignment = PP_ALIGN.CENTER
            run = p.add_run()
            run.text = data[r-1][c]
            run.font.name = FONT_NAME
            run.font.size = Pt(13)
            # Estado column: green bold
            if c == 5:
                run.font.bold = True
                run.font.color.rgb = COMPL_GREEN
            elif c == 0:
                run.font.bold = True
                run.font.color.rgb = ACCENT
            else:
                run.font.bold = False
                run.font.color.rgb = DARK_TEXT
            # Alternate row bg
            bg_val = 'E8F1F5' if r % 2 == 1 else 'FFFFFF'
            _set_cell_bg(cell, bg_val)
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.05)
            cell.margin_bottom = Inches(0.05)

    # Totals row
    y_tot = tbl_top + tbl_h + Inches(0.25)
    total_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        MARGIN_L, y_tot, Inches(11.7), Inches(0.55)
    )
    total_box.fill.solid()
    total_box.fill.fore_color.rgb = PRIMARY
    total_box.line.fill.background()

    total_tb = slide.shapes.add_textbox(MARGIN_L + Inches(0.3), y_tot + Inches(0.05),
                                         Inches(11.1), Inches(0.45))
    total_p = total_tb.text_frame.paragraphs[0]
    total_p.text = "TOTAL: 26 SP  |  ~78 horas  |  5 Historias Must Have  |  Duracion: 2 semanas  |  ESTADO: 100% COMPLETADO"
    total_p.font.name = FONT_NAME
    total_p.font.size = Pt(17)
    total_p.font.bold = True
    total_p.font.color.rgb = WHITE
    total_p.alignment = PP_ALIGN.CENTER

    # Sprint Goal note
    note_box = slide.shapes.add_textbox(MARGIN_L, y_tot + Inches(0.9), Inches(11.5), Inches(0.6))
    note_tf = note_box.text_frame
    note_tf.word_wrap = True
    p = note_tf.paragraphs[0]
    p.text = "Sprint Goal: Entregar nucleo funcional del sistema farmaceutico con autenticacion, catalogo, ventas y dashboard de KPIs con alertas de vencimiento para reduccion de desperdicio."
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.italic = True
    p.font.color.rgb = GRAY_TEXT
    p.alignment = PP_ALIGN.LEFT

_add_slide("Sprint 1 Backlog", LIGHT_BG, _s5_backlog)


# ── SLIDE 6: DEFINITION OF DONE ─────────────────────────────────────────
def _s6_dod(slide):
    """8 DoD criteria in 2-column layout."""
    _section_heading(slide, "Definition of Done — 8 Criterios Verificables", MARGIN_L, MARGIN_TOP,
                     width=Inches(11.5), font_size=Pt(22))

    dod_criteria = [
        ("1. Codigo versionado en GitHub: ", "Commit descriptivo, branch mergeada a main. Sin self-merge."),
        ("2. Pruebas unitarias pasando: ", "Minimo 3 test cases por endpoint. pytest todo verde (20/20 PASS)."),
        ("3. Codigo revisado por companero: ", "PR creado, revisado y aprobado por el otro miembro del equipo."),
        ("4. Demo al Product Owner: ", "Funcionalidad demostrada en vivo. PO da sign-off explicito en Trello."),
        ("5. Documentacion actualizada: ", "Endpoints documentados. README y Acta de Constitucion actualizados."),
        ("6. Criterios de aceptacion cumplidos: ", "Todos los criterios de la historia de usuario verificados."),
        ("7. Sin errores de linter/formato: ", "Estilo de codigo consistente. Sin warnings ni errores de sintaxis."),
        ("8. Datos de prueba coherentes: ", "Seed data refleja escenarios realistas de farmacia (productos, proveedores, ventas)."),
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
    p.text = "Proceso Sprint 1: Developer implementa -> Reviewer aprueba PR -> PO valida demo -> Historia marcada Done en Trello. Las 5 HU cumplieron los 8 criterios DoD."
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.italic = True
    p.font.color.rgb = GRAY_TEXT
    p.alignment = PP_ALIGN.LEFT

_add_slide("Definition of Done", WHITE, _s6_dod)


# ── SLIDE 7: ARQUITECTURA DEL SISTEMA ───────────────────────────────────
def _s7_arquitectura(slide):
    """Client-Server architecture with DB schema highlights."""
    _section_heading(slide, "Arquitectura Cliente-Servidor", MARGIN_L, MARGIN_TOP,
                     width=Inches(11.5), font_size=Pt(22))

    # Architecture flow boxes: Browser -> Flask API -> SQLite
    box_h = Inches(1.6)
    box_w = Inches(3.0)
    arrow_w = Inches(0.8)
    y_center = Inches(2.9)

    boxes = [
        ("Navegador\n(SPA)", "HTML5 + CSS3\nJavaScript vanilla\nChart.js", ACCENT),
        ("Flask API\n(Backend)", "Python 3.13\n22 endpoints REST\nWerkzeug auth\nSession-based", PRIMARY),
        ("SQLite\n(Base de Datos)", "12 tablas\nSin servidor\nTransaccional\nPortatil", RGBColor(0x1B, 0x5A, 0x7C)),
    ]

    x_start = Inches(1.2)
    for i, (title, desc, color) in enumerate(boxes):
        x = x_start + i * (box_w + arrow_w)

        # Box
        box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, x, y_center, box_w, box_h
        )
        box.fill.solid()
        box.fill.fore_color.rgb = color
        box.line.fill.background()

        # Title
        tb = slide.shapes.add_textbox(x + Inches(0.2), y_center + Inches(0.08),
                                       box_w - Inches(0.4), Inches(0.7))
        p_t = tb.text_frame.paragraphs[0]
        p_t.text = title
        p_t.font.name = FONT_NAME
        p_t.font.size = Pt(17)
        p_t.font.bold = True
        p_t.font.color.rgb = WHITE
        p_t.alignment = PP_ALIGN.CENTER

        # Description
        tb2 = slide.shapes.add_textbox(x + Inches(0.15), y_center + Inches(0.75),
                                        box_w - Inches(0.3), Inches(0.8))
        p_d = tb2.text_frame.paragraphs[0]
        p_d.text = desc
        p_d.font.name = FONT_NAME
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = WHITE
        p_d.alignment = PP_ALIGN.CENTER

        # Arrow between boxes
        if i < 2:
            arrow_x = x + box_w + Inches(0.1)
            arrow = slide.shapes.add_shape(
                MSO_SHAPE.RIGHT_ARROW,
                arrow_x, y_center + Inches(0.55), Inches(0.6), Inches(0.5)
            )
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = ACCENT
            arrow.line.fill.background()

    # Bottom tech details
    _section_heading(slide, "Stack Tecnologico y Esquema de Base de Datos", MARGIN_L,
                     Inches(4.8), width=Inches(11.5), font_size=Pt(16))

    left_items = [
        ("Backend: ", "Python + Flask (microframework). 22 endpoints REST JSON documentados. Arquitectura MVC con blueprints."),
        ("Base de datos: ", "SQLite — sin servidor, portatil, ideal para PyME. 12 tablas: usuarios, roles, productos, categorias, proveedores, clientes, empleados, ventas, detalle_ventas, compras, detalle_compras, lotes."),
        ("Frontend: ", "HTML5 + CSS3 + JavaScript vanilla + Chart.js. SPA con 5 vistas: Dashboard, Inventario, Ventas, Compras, Alertas."),
        ("Autenticacion: ", "Session-based con werkzeug.security + decorador @login_required. Bloqueo tras 3 intentos fallidos. Roles admin/empleado."),
    ]
    _bullet_frame(slide, MARGIN_L, Inches(5.35), Inches(11.5), Inches(1.8),
                  left_items, font_size=Pt(13), spacing=Pt(6))

_add_slide("Arquitectura del Sistema", WHITE, _s7_arquitectura)


# ── SLIDE 8: DEMO — DASHBOARD Y FUNCIONALIDADES ─────────────────────────
def _s8_demo(slide):
    """Demo of delivered Sprint 1 features."""
    _section_heading(slide, "Demo — Funcionalidades Entregadas en Sprint 1", MARGIN_L, MARGIN_TOP,
                     width=Inches(11.5), font_size=Pt(22))

    # Two columns
    left_x = MARGIN_L
    right_x = Inches(6.8)
    col_w = Inches(5.6)

    # Left: 8 KPIs
    _section_heading(slide, "Dashboard — 8 KPIs en Tiempo Real", left_x,
                     MARGIN_TOP + Inches(0.6), width=col_w, font_size=Pt(15))
    kpis = [
        "Valor total del inventario (Bs.)",
        "Productos bajo stock minimo",
        "Ventas del mes en curso",
        "Margen de ganancia estimado",
        "Total de clientes registrados",
        "Total de proveedores activos",
        "Productos proximos a vencer (<=30 dias)",
        "Comparativa anual de ventas",
    ]
    _bullet_frame(slide, left_x, MARGIN_TOP + Inches(1.15), col_w, Inches(2.8),
                  kpis, font_size=Pt(13), spacing=Pt(5))

    # Right: Funcionalidades clave
    _section_heading(slide, "Funcionalidades Clave Sprint 1", right_x,
                     MARGIN_TOP + Inches(0.6), width=col_w, font_size=Pt(15))
    features = [
        "Validacion de stock: no permite venta si stock insuficiente. Descuento automatico de inventario.",
        "Control de sustancias controladas: registro obligatorio de responsable, fecha y cantidad.",
        ("Alertas de vencimiento: ", "ROJO: productos vencidos o <= 7 dias. AMARILLO: <= 30 dias. Notificacion visual en dashboard."),
        "Graficos interactivos Chart.js: barras (top 5 productos), linea (tendencia 7 dias), doughnut (categorias).",
        "Diseno responsive: operable en desktop y tablet para uso en mostrador de farmacia.",
    ]
    _bullet_frame(slide, right_x, MARGIN_TOP + Inches(1.15), col_w, Inches(3.2),
                  features, font_size=Pt(13), spacing=Pt(5))

    # Vertical separator
    vsep = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(6.55), MARGIN_TOP + Inches(0.6), Pt(2), Inches(4.5)
    )
    vsep.fill.solid()
    vsep.fill.fore_color.rgb = ACCENT
    vsep.line.fill.background()

    # Screenshot reference at bottom
    note_box = slide.shapes.add_textbox(MARGIN_L, Inches(5.8), Inches(11.5), Inches(0.8))
    note_tf = note_box.text_frame
    note_tf.word_wrap = True
    p = note_tf.paragraphs[0]
    p.text = "Capturas de pantalla del sistema en ejecucion disponibles en el Informe APA7 adjunto. Demostracion en vivo durante la defensa."
    p.font.name = FONT_NAME
    p.font.size = Pt(14)
    p.font.italic = True
    p.font.color.rgb = GRAY_TEXT
    p.alignment = PP_ALIGN.LEFT

    # Status badge
    badge = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(3.5), Inches(6.45), Inches(6.33), Inches(0.45)
    )
    badge.fill.solid()
    badge.fill.fore_color.rgb = COMPL_GREEN
    badge.line.fill.background()

    badge_tb = slide.shapes.add_textbox(Inches(3.5), Inches(6.45), Inches(6.33), Inches(0.45))
    badge_tf = badge_tb.text_frame
    badge_tf.word_wrap = True
    badge_p = badge_tf.paragraphs[0]
    badge_p.text = "SISTEMA FUNCIONAL — 20/20 TESTS PASS — SPRINT 1 100% COMPLETADO"
    badge_p.font.name = FONT_NAME
    badge_p.font.size = Pt(16)
    badge_p.font.bold = True
    badge_p.font.color.rgb = WHITE
    badge_p.alignment = PP_ALIGN.CENTER

_add_slide("Demo — Dashboard y Funcionalidades", LIGHT_BG, _s8_demo)


# ── SLIDE 9: ODS + EJES TRANSVERSALES ───────────────────────────────────
def _s9_ods(slide):
    """CRITICAL SLIDE: ODS 9 + 16. Eje: Tecnologias emergentes e IA; Sostenibilidad."""
    left_x = MARGIN_L
    right_x = Inches(6.8)
    col_w = Inches(5.6)

    # Left: ODS 9 + 16
    _section_heading(slide, "Objetivos de Desarrollo Sostenible", left_x, MARGIN_TOP,
                     width=col_w, font_size=Pt(20))

    # ODS 9 block
    ods9_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        left_x, MARGIN_TOP + Inches(0.55), col_w, Inches(1.7)
    )
    ods9_box.fill.solid()
    ods9_box.fill.fore_color.rgb = RGBColor(0xF0, 0xF7, 0xFA)
    ods9_box.line.color.rgb = ACCENT
    ods9_box.line.width = Pt(1)

    ods9_tb = slide.shapes.add_textbox(left_x + Inches(0.2), MARGIN_TOP + Inches(0.6),
                                        col_w - Inches(0.4), Inches(1.6))
    ods9_tf = ods9_tb.text_frame
    ods9_tf.word_wrap = True

    p9_title = ods9_tf.paragraphs[0]
    p9_title.text = "ODS 9 — Industria, Innovacion e Infraestructura"
    p9_title.font.name = FONT_NAME
    p9_title.font.size = Pt(14)
    p9_title.font.bold = True
    p9_title.font.color.rgb = ACCENT

    p9_1 = ods9_tf.add_paragraph()
    p9_1.space_before = Pt(6)
    p9_1.text = "Tecnologia accesible (Flask+SQLite+vanilla JS) como motor de digitalizacion para PyME farmaceutica. Promueve productividad, modernizacion de procesos e infraestructura digital de bajo costo."
    p9_1.font.name = FONT_NAME
    p9_1.font.size = Pt(12)
    p9_1.font.color.rgb = DARK_TEXT

    p9_2 = ods9_tf.add_paragraph()
    p9_2.space_before = Pt(4)
    p9_2.text = "Sin costos de licencia, portable, escalable. Dashboard con KPIs facilita decisiones basadas en datos."
    p9_2.font.name = FONT_NAME
    p9_2.font.size = Pt(11)
    p9_2.font.color.rgb = GRAY_TEXT

    # ODS 16 block
    ods16_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        left_x, MARGIN_TOP + Inches(2.4), col_w, Inches(1.7)
    )
    ods16_box.fill.solid()
    ods16_box.fill.fore_color.rgb = RGBColor(0xF0, 0xF7, 0xFA)
    ods16_box.line.color.rgb = ACCENT
    ods16_box.line.width = Pt(1)

    ods16_tb = slide.shapes.add_textbox(left_x + Inches(0.2), MARGIN_TOP + Inches(2.45),
                                         col_w - Inches(0.4), Inches(1.6))
    ods16_tf = ods16_tb.text_frame
    ods16_tf.word_wrap = True

    p16_title = ods16_tf.paragraphs[0]
    p16_title.text = "ODS 16 — Paz, Justicia e Instituciones Solidas"
    p16_title.font.name = FONT_NAME
    p16_title.font.size = Pt(14)
    p16_title.font.bold = True
    p16_title.font.color.rgb = ACCENT

    p16_1 = ods16_tf.add_paragraph()
    p16_1.space_before = Pt(6)
    p16_1.text = "Registro de sustancias controladas: trazabilidad completa, responsable y fecha. Promueve transparencia, cumplimiento regulatorio y rendicion de cuentas institucional."
    p16_1.font.name = FONT_NAME
    p16_1.font.size = Pt(12)
    p16_1.font.color.rgb = DARK_TEXT

    p16_2 = ods16_tf.add_paragraph()
    p16_2.space_before = Pt(4)
    p16_2.text = "Sistema auditable: cada movimiento registrado con usuario y timestamp. Contribuye a la integridad operativa de la farmacia."
    p16_2.font.name = FONT_NAME
    p16_2.font.size = Pt(11)
    p16_2.font.color.rgb = GRAY_TEXT

    # Right: Ejes Transversales
    _section_heading(slide, "Ejes Transversales UPSA", right_x, MARGIN_TOP,
                     width=col_w, font_size=Pt(20))

    # Tecnologias emergentes e IA
    ia_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        right_x, MARGIN_TOP + Inches(0.55), col_w, Inches(1.7)
    )
    ia_box.fill.solid()
    ia_box.fill.fore_color.rgb = RGBColor(0xF0, 0xF7, 0xFA)
    ia_box.line.color.rgb = ACCENT
    ia_box.line.width = Pt(1)

    ia_tb = slide.shapes.add_textbox(right_x + Inches(0.2), MARGIN_TOP + Inches(0.6),
                                      col_w - Inches(0.4), Inches(1.6))
    ia_tf = ia_tb.text_frame
    ia_tf.word_wrap = True

    pia_title = ia_tf.paragraphs[0]
    pia_title.text = "Tecnologias Emergentes e IA"
    pia_title.font.name = FONT_NAME
    pia_title.font.size = Pt(14)
    pia_title.font.bold = True
    pia_title.font.color.rgb = ACCENT

    pia_1 = ia_tf.add_paragraph()
    pia_1.space_before = Pt(6)
    pia_1.text = "Dashboard interactivo con Chart.js: visualizacion de datos en tiempo real para toma de decisiones informadas."
    pia_1.font.name = FONT_NAME
    pia_1.font.size = Pt(12)
    pia_1.font.color.rgb = DARK_TEXT

    pia_2 = ia_tf.add_paragraph()
    pia_2.space_before = Pt(4)
    pia_2.text = "IA generativa como asistente en desarrollo (generacion de codigo base, revision, documentacion). Datos normalizados preparados para futura integracion con modelos de IA/ML."
    pia_2.font.name = FONT_NAME
    pia_2.font.size = Pt(11)
    pia_2.font.color.rgb = GRAY_TEXT

    # Sostenibilidad
    sust_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        right_x, MARGIN_TOP + Inches(2.4), col_w, Inches(1.7)
    )
    sust_box.fill.solid()
    sust_box.fill.fore_color.rgb = RGBColor(0xE8, 0xF5, 0xE9)  # light green
    sust_box.line.color.rgb = SUST_GREEN
    sust_box.line.width = Pt(1)

    sust_tb = slide.shapes.add_textbox(right_x + Inches(0.2), MARGIN_TOP + Inches(2.45),
                                        col_w - Inches(0.4), Inches(1.6))
    sust_tf = sust_tb.text_frame
    sust_tf.word_wrap = True

    ps_title = sust_tf.paragraphs[0]
    ps_title.text = "Sostenibilidad"
    ps_title.font.name = FONT_NAME
    ps_title.font.size = Pt(14)
    ps_title.font.bold = True
    ps_title.font.color.rgb = SUST_GREEN

    ps_1 = sust_tf.add_paragraph()
    ps_1.space_before = Pt(6)
    ps_1.text = "Reduccion de desperdicio farmaceutico: alertas de vencimiento automatizadas evitan perdida de medicamentos por caducidad."
    ps_1.font.name = FONT_NAME
    ps_1.font.size = Pt(12)
    ps_1.font.color.rgb = DARK_TEXT

    ps_2 = sust_tf.add_paragraph()
    ps_2.space_before = Pt(4)
    ps_2.text = "Impacto ambiental y economico: menos medicamentos desechados = menos contaminacion + ahorro para la farmacia. Gestion de stock optima reduce sobre-compras."
    ps_2.font.name = FONT_NAME
    ps_2.font.size = Pt(11)
    ps_2.font.color.rgb = GRAY_TEXT

    # Separator
    vsep = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(6.55), MARGIN_TOP, Pt(2), Inches(5.0)
    )
    vsep.fill.solid()
    vsep.fill.fore_color.rgb = ACCENT
    vsep.line.fill.background()

    # Bottom note
    txBox = slide.shapes.add_textbox(MARGIN_L, Inches(6.0), Inches(11.5), Inches(0.7))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "El proyecto integra objetivos globales (ODS 9 + 16) con la mision institucional de UPSA: formar profesionales que resuelvan problemas reales con tecnologia, sostenibilidad y responsabilidad social."
    p.font.name = FONT_NAME
    p.font.size = Pt(13)
    p.font.italic = True
    p.font.color.rgb = GRAY_TEXT
    p.alignment = PP_ALIGN.LEFT

_add_slide("ODS y Ejes Transversales", LIGHT_BG, _s9_ods)


# ── SLIDE 10: CONCLUSIONES Y Q&A ────────────────────────────────────────
def _s10_conclusiones(slide):
    items = [
        ("Sprint 1 100% completado: ", "5 HU Must Have entregadas (US-001 a US-005). 26 SP, ~78h. Nucleo del sistema funcional con auth, catalogo, ventas, dashboard y alertas."),
        "Calidad validada: 20/20 tests automatizados PASS (pytest). Reglas de negocio verificadas: stock negativo bloqueado, bloqueo tras 3 intentos fallidos, trazabilidad de controlados.",
        "Tecnologia accesible y sostenible: Flask + SQLite + vanilla JS + Chart.js. Sin costos de licencia. Portable y escalable para PyME.",
        ("ODS 9 cumplido: ", "Digitalizacion de PyME farmaceutica como motor de innovacion, productividad y modernizacion de infraestructura."),
        ("ODS 16 cumplido: ", "Registro de sustancias controladas promueve transparencia, rendicion de cuentas y cumplimiento regulatorio institucional."),
        ("Sostenibilidad integrada: ", "Alertas de vencimiento automatizadas (rojo <= 7d, amarillo <= 30d) reducen desperdicio farmaceutico — impacto ambiental y economico positivo."),
        "Proyecto demuestra competencias en Sistemas de Informacion II: analisis, diseno, desarrollo full-stack, pruebas automatizadas y documentacion bajo metodologia Scrum.",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(4.5),
                  items, font_size=Pt(16), spacing=Pt(8))

    # Q&A box
    qa_box = slide.shapes.add_textbox(MARGIN_L, Inches(5.8), Inches(11.5), Inches(1.0))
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

_add_slide("Conclusiones y Q&A", WHITE, _s10_conclusiones)


# ── Save ─────────────────────────────────────────────────────────────────
prs.save(OUTPUT_PATH)
print(f"Presentacion generada exitosamente: {OUTPUT_PATH}")
print(f"Total slides: {len(prs.slides)}")
