#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Generador de presentacion PowerPoint - Farmacia Integracion del Norte
Universidad Privada Domingo Savio - Sistemas de Informacion II
14 slides, 16:9, diseno profesional.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ── Constants ──────────────────────────────────────────────────────────
PRIMARY    = RGBColor(0x1B, 0x3A, 0x5C)   # dark navy
ACCENT     = RGBColor(0x2C, 0x7D, 0xA0)   # teal
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_BG   = RGBColor(0xE8, 0xF1, 0xF5)   # light blue
DARK_TEXT   = RGBColor(0x1A, 0x1A, 0x1A)
GRAY_TEXT   = RGBColor(0x66, 0x66, 0x66)
FODA_GREEN  = RGBColor(0xC8, 0xE6, 0xC9)  # green-ish bg
FODA_RED    = RGBColor(0xFF, 0xCD, 0xD2)  # red-ish bg
FODA_BLUE   = RGBColor(0xBB, 0xDE, 0xFB)  # blue-ish bg
FODA_YELLOW = RGBColor(0xFF, 0xF9, 0xC4)  # yellow-ish bg

FONT_NAME  = "Calibri"
SLIDE_W    = Inches(13.333)
SLIDE_H    = Inches(7.5)
MARGIN_L   = Inches(0.8)
MARGIN_R   = Inches(0.8)
MARGIN_TOP = Inches(1.35)  # below title bar
TITLE_TOP  = Inches(0.25)
TITLE_H    = Inches(1.0)
ACCENT_H   = Inches(0.06)
FOOTER_TOP = Inches(7.05)

OUTPUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "Presentacion_Farmacia.pptx")

prs = Presentation()
prs.slide_width  = SLIDE_W
prs.slide_height = SLIDE_H

slide_num = [0]  # mutable counter

# ── Helpers ─────────────────────────────────────────────────────────────

def _blank_slide():
    """Return blank layout slide."""
    layout = prs.slide_layouts[6]  # blank
    return prs.slides.add_slide(layout)

def _set_slide_bg(slide, color):
    """Set solid background color on slide."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def _add_title_bar(slide, title_text, bg_color=WHITE):
    """Add styled title bar: primary bg rectangle + accent underline + title text."""
    # Primary rectangle across top
    shp = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0), SLIDE_W, TITLE_H
    )
    shp.fill.solid()
    shp.fill.fore_color.rgb = PRIMARY
    shp.line.fill.background()

    # Accent underline
    ul = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), TITLE_H, SLIDE_W, ACCENT_H
    )
    ul.fill.solid()
    ul.fill.fore_color.rgb = ACCENT
    ul.line.fill.background()

    # Title text
    tf = shp.text_frame
    tf.word_wrap = True
    tf.margin_left = MARGIN_L
    tf.margin_right = MARGIN_R
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = FONT_NAME
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.LEFT

    # Vertically center text in title bar
    tf.paragraphs[0].space_before = Pt(0)
    tf.paragraphs[0].space_after = Pt(0)
    shp.text_frame.auto_size = None
    # Use XML to vertically center
    txBody = shp.text_frame._txBody
    bodyPr = txBody.find(qn('a:bodyPr'))
    bodyPr.set('anchor', 'ctr')

def _add_footer(slide, num):
    """Add slide number footer."""
    tf_box = slide.shapes.add_textbox(
        MARGIN_L, FOOTER_TOP, Inches(2), Inches(0.35)
    )
    tf = tf_box.text_frame
    p = tf.paragraphs[0]
    p.text = str(num)
    p.font.name = FONT_NAME
    p.font.size = Pt(11)
    p.font.color.rgb = GRAY_TEXT
    p.alignment = PP_ALIGN.LEFT

def _add_separator_line(slide, top):
    """Add thin accent separator line."""
    sep = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        MARGIN_L, top, Inches(11.7), Pt(1.5)
    )
    sep.fill.solid()
    sep.fill.fore_color.rgb = ACCENT
    sep.line.fill.background()

def _bullet_frame(slide, left, top, width, height, items, font_size=Pt(15),
                  spacing=Pt(8), bold_first=False):
    """Add text box with bullet items. Each item is str or (bold_part, str)."""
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
            run_b.text = item[0]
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
            # Simple bullet
            # Add bullet character
            bullet_char = "\u2022  " if not item.startswith(("1.", "2.", "3.", "4.", "5.",
                                        "6.", "7.", "8.", "9.", "10.")) else ""
            run = p.add_run()
            run.text = bullet_char + item
            run.font.name = FONT_NAME
            run.font.size = font_size
            run.font.color.rgb = DARK_TEXT
            if bold_first:
                run.font.bold = True

    return txBox

def _two_col_text(slide, left_title, left_items, right_title, right_items,
                  top=MARGIN_TOP, col_w=Inches(5.6), gap=Inches(0.4)):
    """Two-column layout: each column has a section title + bullet items."""
    left_x = MARGIN_L
    right_x = MARGIN_L + col_w + gap

    # Left column title
    _section_heading(slide, left_title, left_x, top)
    _bullet_frame(slide, left_x, top + Inches(0.5), col_w, Inches(5.2),
                  left_items, font_size=Pt(14), spacing=Pt(5))

    # Right column title
    _section_heading(slide, right_title, right_x, top)
    _bullet_frame(slide, right_x, top + Inches(0.5), col_w, Inches(5.2),
                  right_items, font_size=Pt(14), spacing=Pt(5))

def _section_heading(slide, text, left, top, width=None, font_size=Pt(18)):
    """Add teal section heading."""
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

def _add_table_2x2(slide, top, data):
    """
    Add 2x2 FODA table. data = [[(header, color, items)], [(header, color, items)]]
    Each cell: header row + bullet items.
    """
    rows, cols = 2, 2
    tbl_left = MARGIN_L
    tbl_top = top
    tbl_w = Inches(11.73)
    tbl_h = Inches(4.8)

    table_shape = slide.shapes.add_table(rows, cols, tbl_left, tbl_top, tbl_w, tbl_h)
    table = table_shape.table

    # Set column widths
    table.columns[0].width = int(Inches(5.865))
    table.columns[1].width = int(Inches(5.865))

    # Header height
    header_h = Inches(0.55)
    table.rows[0].height = int(Inches(2.4))
    table.rows[1].height = int(Inches(2.4))

    for r in range(rows):
        for c in range(cols):
            cell = table.cell(r, c)
            header_text, bg_color, items = data[r][c]

            # Set cell background
            tcPr = cell._tc.get_or_add_tcPr()
            solidFill = tcPr.makeelement(qn('a:solidFill'), {})
            srgbClr = solidFill.makeelement(qn('a:srgbClr'), {'val': '{:02X}{:02X}{:02X}'.format(
                bg_color[0], bg_color[1], bg_color[2])})
            solidFill.append(srgbClr)
            tcPr.append(solidFill)

            # Cell content
            tf = cell.text_frame
            tf.word_wrap = True
            tf.margin_left = Inches(0.15)
            tf.margin_right = Inches(0.15)
            tf.margin_top = Inches(0.1)
            tf.margin_bottom = Inches(0.1)

            # Header
            p_header = tf.paragraphs[0]
            p_header.alignment = PP_ALIGN.LEFT
            run_h = p_header.add_run()
            run_h.text = header_text
            run_h.font.name = FONT_NAME
            run_h.font.size = Pt(15)
            run_h.font.bold = True
            run_h.font.color.rgb = PRIMARY

            # Items
            for item in items:
                p = tf.add_paragraph()
                p.alignment = PP_ALIGN.LEFT
                p.space_after = Pt(3)
                run = p.add_run()
                run.text = "\u2022 " + item
                run.font.name = FONT_NAME
                run.font.size = Pt(12)
                run.font.color.rgb = DARK_TEXT
                run.font.bold = False

    return table_shape

def _add_slide(title, bg_color, content_builder):
    """Template: background, title bar, footer, content. Returns slide."""
    slide_num[0] += 1
    slide = _blank_slide()
    _set_slide_bg(slide, bg_color)
    _add_title_bar(slide, title, bg_color)
    _add_footer(slide, slide_num[0])
    content_builder(slide)
    return slide


# ══════════════════════════════════════════════════════════════════════════
# SLIDES
# ══════════════════════════════════════════════════════════════════════════

# ── SLIDE 1: PORTADA ────────────────────────────────────────────────────
s = _blank_slide()
_set_slide_bg(s, WHITE)

# Full-slide primary rectangle as backdrop for cover
cover_bg = s.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, SLIDE_H
)
cover_bg.fill.solid()
cover_bg.fill.fore_color.rgb = PRIMARY
cover_bg.line.fill.background()

# Accent stripe at bottom
stripe = s.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(0), Inches(6.5), SLIDE_W, Inches(1.0)
)
stripe.fill.solid()
stripe.fill.fore_color.rgb = ACCENT
stripe.line.fill.background()

# Title
tf = s.shapes.add_textbox(Inches(1.0), Inches(0.8), Inches(11.3), Inches(2.2))
tf.text_frame.word_wrap = True
p = tf.text_frame.paragraphs[0]
p.text = "Diagnostico del problema de informacion en la\nFarmacia Integracion del Norte"
p.font.name = FONT_NAME
p.font.size = Pt(38)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.CENTER

# Subtitle
tf2 = s.shapes.add_textbox(Inches(1.0), Inches(2.8), Inches(11.3), Inches(1.2))
tf2.text_frame.word_wrap = True
p2 = tf2.text_frame.paragraphs[0]
p2.text = "Propuesta de un sistema de informacion para el\ncontrol de inventario y vencimientos"
p2.font.name = FONT_NAME
p2.font.size = Pt(22)
p2.font.bold = False
p2.font.color.rgb = ACCENT
p2.alignment = PP_ALIGN.CENTER

# Separator line
sep = s.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(4.0), Inches(4.1), Inches(5.33), Pt(2)
)
sep.fill.solid()
sep.fill.fore_color.rgb = ACCENT
sep.line.fill.background()

# Authors / Course / Prof / University / Date
info_lines = [
    ("Integrantes: Delsy Noelia Cuellar Chung y Freddy Emmanuel Ponce", False),
    ("Sistemas de Informacion II", True),
    ("Docente: Requena Llorentty Jimmy Nataniel", False),
    ("Universidad Privada Domingo Savio", True),
    ("Santa Cruz de la Sierra, 2026", False),
]

y_start = Inches(4.4)
for i, (text, is_bold) in enumerate(info_lines):
    tb = s.shapes.add_textbox(Inches(2.0), y_start + Inches(i * 0.35),
                               Inches(9.3), Inches(0.35))
    p = tb.text_frame.paragraphs[0]
    p.text = text
    p.font.name = FONT_NAME
    p.font.size = Pt(16)
    p.font.bold = is_bold
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

slide_num[0] = 1  # cover counts as slide 1
# Add footer on cover
_add_footer(s, 1)

# ── SLIDE 2: AGENDA ─────────────────────────────────────────────────────
def _s2(slide):
    items = [
        "1. Planteamiento del Problema",
        "2. Marco Teorico",
        "3. Resultados de la Entrevista",
        "4. Diagnostico Cualitativo",
        "5. Analisis FODA",
        "6. Sistema Propuesto",
        "7. Viabilidad",
        "8. Conclusiones",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(6.0), Inches(5.0),
                  items, font_size=Pt(20), spacing=Pt(14),
                  bold_first=True)

_add_slide("Agenda", WHITE, _s2)


# ── SLIDE 3: PLANTEAMIENTO DEL PROBLEMA ─────────────────────────────────
def _s3(slide):
    items = [
        "Farmacia Integracion del Norte: PyME farmaceutica en Santa Cruz, Bolivia",
        "No cuenta con sistema informatico para registrar medicamentos",
        "Control manual mediante libros fisicos",
        "Perdida de conteo de productos y desconocimiento de stock real",
        "Medicamentos vencidos o proximos a caducar sin monitoreo",
        "Toma de decisiones basada en experiencia, no en datos",
        "Objetivo: diagnosticar problemas y proponer sistema de informacion basico",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.5),
                  items, font_size=Pt(17), spacing=Pt(10))

_add_slide("Planteamiento del Problema", LIGHT_BG, _s3)


# ── SLIDE 4: MARCO TEORICO I ────────────────────────────────────────────
def _s4(slide):
    left = [
        "Rol fundamental en economia latinoamericana",
        "Limitaciones: recursos, capacitacion, informalidad",
        "Digitalizacion \u2260 solo computadoras \u2192 reorganizar procesos",
        "Dini, Gligo y Patino (2021): transformacion digital requiere politicas y herramientas",
    ]
    right = [
        "Conjunto: personas + procesos + datos + tecnologia",
        "Transforma datos en informacion util para decisiones",
        "Aplicado a farmacia: registro ordenado, control stock, alertas vencimiento, reportes",
    ]
    _two_col_text(slide,
                  "PyMEs y Digitalizacion", left,
                  "Sistemas de Informacion", right)

_add_slide("Marco Teorico: PyMEs y Digitalizacion", WHITE, _s4)


# ── SLIDE 5: MARCO TEORICO II ───────────────────────────────────────────
def _s5(slide):
    left = [
        "Datos = recurso estrategico para PyMEs (BID)",
        "Decisiones con datos vs intuicion/experiencia",
        "Preguntas que responde: que se vende mas?, que esta por vencer?, cuando reponer?",
        "Balestrini et al. (2024): datos ayudan a adaptarse y optimizar",
    ]
    right = [
        "Control de entrada, almacenamiento y salida de productos",
        "PyMEs: procesos manuales \u2192 errores de conteo",
        "Alam, Thakur e Islam (2024): practicas poco estructuradas",
        "Riesgos: exceso de stock o falta de productos con demanda",
    ]
    _two_col_text(slide,
                  "Economia del Dato", left,
                  "Gestion de Inventario en PyMEs", right)

_add_slide("Marco Teorico: Economia del Dato e Inventario", LIGHT_BG, _s5)


# ── SLIDE 6: MARCO TEORICO III ──────────────────────────────────────────
def _s6(slide):
    items = [
        "Inventario farmaceutico: no solo productos, tambien control de fechas",
        "Requiere orden, confiabilidad y actualizacion constante",
        "George y Elrashid (2023): control de inventario + prevision de demanda",
        "Aplica a farmacias pequenas: disponibilidad, control de cantidades, reduccion de perdidas",
        "Problema central en Farmacia Integracion del Norte: sin alertas de caducidad",
        "Riesgo: perdidas economicas y desorden administrativo",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.5),
                  items, font_size=Pt(17), spacing=Pt(10))

_add_slide("Marco Teorico: Inventario Farmaceutico y Vencimientos", WHITE, _s6)


# ── SLIDE 7: ENTREVISTA: PROCESOS Y HARDWARE ────────────────────────────
def _s7(slide):
    left = [
        "1. Registro manual: Confirmado (libros fisicos)",
        "2. Equipo + internet: Disponible, sin software especializado",
        "3. Perifericos: Sin impresoras ni escaneres",
        "4. Usuarios: 3 operadores por turnos",
        "5. Perfiles de acceso: Necesario (ventas vs administracion)",
    ]
    right = [
        "6. Perdidas por caducidad: Recurrentes",
        "7. Alertas visuales: Prioridad fundamental",
        "8. Facturacion electronica: Inicialmente control interno",
        "9. Sustancias controladas: Requieren registro especial",
        "10. Inventario inicial: Inconsistencias \u2192 levantamiento fisico necesario",
    ]
    _two_col_text(slide,
                  "Procesos y Hardware (1-5)", left,
                  "Requerimientos (6-10)", right,
                  top=MARGIN_TOP, col_w=Inches(5.5), gap=Inches(0.5))

_add_slide("Resultados de Entrevista: Procesos y Hardware", LIGHT_BG, _s7)


# ── SLIDE 8: DIAGNOSTICO CUALITATIVO I ──────────────────────────────────
def _s8(slide):
    items = [
        "1. Recepcion: Transcripcion manual de facturas \u2192 demora en disponibilidad",
        "2. Registro actual: Busqueda ineficiente, incertidumbre de stock real",
        "3. Control de caducidad: Deteccion aleatoria (limpieza o venta)",
        "4. Proceso de ventas: Desplazamientos frecuentes, calculos manuales, esperas largas",
        "5. Visualizacion necesaria: Nombre del farmaco, stock, precios, alertas automaticas",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.5),
                  items, font_size=Pt(17), spacing=Pt(10))

_add_slide("Diagnostico Cualitativo de la Gestion (I)", WHITE, _s8)


# ── SLIDE 9: DIAGNOSTICO CUALITATIVO II ─────────────────────────────────
def _s9(slide):
    items = [
        "6. Aprovisionamiento: Observacion visual de estantes, percepcion subjetiva",
        "7. Reporteria necesaria: Stock minimo, productos proximos a caducar",
        "8. Conciliacion: Carga operativa significativa, auditorias manuales",
        "9. Adaptabilidad: Cautela ante complejidad \u2192 interfaz intuitiva requerida",
        "10. Exito del proyecto: Eliminar registro manual + control preventivo de caducidad",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.5),
                  items, font_size=Pt(17), spacing=Pt(10))

_add_slide("Diagnostico Cualitativo de la Gestion (II)", LIGHT_BG, _s9)


# ── SLIDE 10: ANALISIS FODA ─────────────────────────────────────────────
def _s10(slide):
    data = [
        [  # Row 0
            ("FORTALEZAS",
             (0xC8, 0xE6, 0xC9),
             ["Equipo informatico e internet disponibles",
              "Personal con experiencia en el negocio",
              "Productos identificados y conocidos",
              "Voluntad de mejora"]),
            ("DEBILIDADES",
             (0xFF, 0xCD, 0xD2),
             ["Sin sistema informatico de gestion",
              "Registros manuales propensos a error",
              "Sin control sistematico de vencimientos",
              "Decisiones sin respaldo de datos"]),
        ],
        [  # Row 1
            ("OPORTUNIDADES",
             (0xBB, 0xDE, 0xFB),
             ["Digitalizacion accesible para PyMEs",
              "Mejora de eficiencia operativa",
              "Reduccion de perdidas por caducidad",
              "Alineacion con ODS 8 y ODS 9"]),
            ("AMENAZAS",
             (0xFF, 0xF9, 0xC4),
             ["Resistencia al cambio tecnologico",
              "Costos de implementacion inicial",
              "Dependencia de conectividad",
              "Complejidad normativa farmaceutica"]),
        ],
    ]
    _add_table_2x2(slide, MARGIN_TOP, data)

_add_slide("Analisis FODA", WHITE, _s10)


# ── SLIDE 11: SISTEMA PROPUESTO ─────────────────────────────────────────
def _s11(slide):
    items = [
        "Registro digital de productos (medicamentos, precios, stock)",
        "Control de inventario en tiempo real (entradas y salidas)",
        "Alertas automaticas de vencimiento (visuales, por producto)",
        "Gestion de compras y reposicion (basado en stock minimo)",
        "Perfiles de usuario (ventas vs administracion/gerencia)",
        "Reportes: productos mas vendidos, baja rotacion, proximos a vencer",
        "Modulo de control interno (comprobantes)",
        "Registro especial para sustancias controladas",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.5),
                  items, font_size=Pt(16), spacing=Pt(7))

_add_slide("Sistema Propuesto: Funcionalidades", LIGHT_BG, _s11)


# ── SLIDE 12: VIABILIDAD Y ODS ──────────────────────────────────────────
def _s12(slide):
    items = [
        "Viabilidad Tecnica: Equipo existente, software ligero, interfaz web o escritorio basica",
        "Viabilidad Economica: Desarrollo accesible, retorno via reduccion de perdidas",
        "Viabilidad Operativa: 3 usuarios, turnos, capacitacion basica requerida",
        "ODS 8 - Trabajo Decente y Crecimiento Economico: Promueve productividad de PyME",
        "ODS 9 - Industria, Innovacion e Infraestructura: Digitalizacion de pequena empresa farmaceutica",
        "Requisito previo: Levantamiento fisico de inventario para migracion",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.5),
                  items, font_size=Pt(16), spacing=Pt(10))

_add_slide("Viabilidad y Relacion con ODS", WHITE, _s12)


# ── SLIDE 13: CONCLUSIONES ──────────────────────────────────────────────
def _s13(slide):
    items = [
        "La Farmacia Integracion del Norte opera sin sistema informatico \u2192 registros manuales ineficientes",
        "Principales problemas: perdida de conteo, vencimientos sin control, decisiones sin datos",
        "El diagnostico confirma viabilidad de implementar un sistema de informacion basico",
        "Sistema propuesto cubre: inventario, alertas, reportes, perfiles, compras",
        "Beneficio esperado: reduccion de perdidas, control preventivo, decisiones basadas en datos",
        "La digitalizacion es accesible y alineada con ODS 8 y ODS 9",
        "Paso siguiente: levantamiento fisico de inventario \u2192 desarrollo del sistema",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.5),
                  items, font_size=Pt(16), spacing=Pt(8))

_add_slide("Conclusiones", LIGHT_BG, _s13)


# ── SLIDE 14: PREGUNTAS / REFERENCIAS ───────────────────────────────────
def _s14(slide):
    # Left: Thank you
    txBox_l = slide.shapes.add_textbox(MARGIN_L, MARGIN_TOP, Inches(5.2), Inches(5.0))
    tf_l = txBox_l.text_frame
    tf_l.word_wrap = True

    p = tf_l.paragraphs[0]
    p.text = "Gracias por su atencion"
    p.font.name = FONT_NAME
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.alignment = PP_ALIGN.LEFT

    p2 = tf_l.add_paragraph()
    p2.text = ""
    p2.font.size = Pt(10)

    p3 = tf_l.add_paragraph()
    p3.text = "Contacto:"
    p3.font.name = FONT_NAME
    p3.font.size = Pt(16)
    p3.font.bold = True
    p3.font.color.rgb = ACCENT

    contact_info = [
        "Delsy Noelia Cuellar Chung",
        "Freddy Emmanuel Ponce",
        "Universidad Privada Domingo Savio",
        "Sistemas de Informacion II",
    ]
    for line in contact_info:
        pc = tf_l.add_paragraph()
        pc.text = line
        pc.font.name = FONT_NAME
        pc.font.size = Pt(14)
        pc.font.color.rgb = DARK_TEXT

    # Right: References
    ref_x = Inches(6.8)
    _section_heading(slide, "Referencias", ref_x, MARGIN_TOP)

    refs = [
        "Alam, S., Thakur, S., & Islam, S. (2024). Inventory management practices in small and medium enterprises: A systematic review. Journal of Business Research, 170, 114-128.",
        "Balestrini, M. et al. (2024). Economia del dato: Como los datos pueden transformar las PyMEs en America Latina. Banco Interamericano de Desarrollo (BID).",
        "Dini, M., Gligo, N., & Patino, A. (2021). Transformacion digital de las mipymes en America Latina. CEPAL, Documentos de Proyectos.",
        "George, S., & Elrashid, S. (2023). Inventory control and demand forecasting in pharmaceutical supply chain: A systematic review. International Journal of Pharmaceutical Investigation, 13(2), 201-210.",
    ]

    ref_box = slide.shapes.add_textbox(ref_x, MARGIN_TOP + Inches(0.5),
                                        Inches(5.7), Inches(5.0))
    tf_r = ref_box.text_frame
    tf_r.word_wrap = True

    for i, ref in enumerate(refs):
        if i == 0:
            pr = tf_r.paragraphs[0]
        else:
            pr = tf_r.add_paragraph()
        pr.text = ref
        pr.font.name = FONT_NAME
        pr.font.size = Pt(11)
        pr.font.color.rgb = DARK_TEXT
        pr.space_after = Pt(10)
        pr.alignment = PP_ALIGN.LEFT

    # Separator between columns
    vsep = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(6.55), MARGIN_TOP, Pt(2), Inches(5.0)
    )
    vsep.fill.solid()
    vsep.fill.fore_color.rgb = ACCENT
    vsep.line.fill.background()

_add_slide("Preguntas? / Referencias", WHITE, _s14)


# ── Save ─────────────────────────────────────────────────────────────────
prs.save(OUTPUT_PATH)
print(f"Presentacion generada exitosamente: {OUTPUT_PATH}")
print(f"Total slides: {len(prs.slides)}")
