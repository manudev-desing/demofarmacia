#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Presentacion UML - Actividad 3: Diagramas de Secuencia, Actividad y Despliegue
Farmacia Integracion del Norte
10 slides, 16:9, same navy/teal design system as Actividad 2.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ── Constants ──────────────────────────────────────────────────────────
PRIMARY    = RGBColor(0x1B, 0x3A, 0x5C)
ACCENT     = RGBColor(0x2C, 0x7D, 0xA0)
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_BG   = RGBColor(0xE8, 0xF1, 0xF5)
DARK_TEXT   = RGBColor(0x1A, 0x1A, 0x1A)
GRAY_TEXT   = RGBColor(0x66, 0x66, 0x66)

FONT_NAME  = "Calibri"
SLIDE_W    = Inches(13.333)
SLIDE_H    = Inches(7.5)
MARGIN_L   = Inches(0.8)
MARGIN_R   = Inches(0.8)
MARGIN_TOP = Inches(1.35)
TITLE_H    = Inches(1.0)
ACCENT_H   = Inches(0.06)
FOOTER_TOP = Inches(7.05)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PATH = os.path.join(BASE_DIR, "Presentacion_UML_Act3.pptx")

# Image paths
SD_VENTA_PNG     = os.path.join(BASE_DIR, "diagrama_secuencia_venta.png")
SD_INVENTARIO_PNG = os.path.join(BASE_DIR, "diagrama_secuencia_inventario.png")
SD_COMPRAS_PNG   = os.path.join(BASE_DIR, "diagrama_secuencia_compras.png")
AD_VENTA_PNG     = os.path.join(BASE_DIR, "diagrama_actividad_venta.png")
AD_COMPRA_PNG    = os.path.join(BASE_DIR, "diagrama_actividad_compra.png")
DEPLOY_PNG       = os.path.join(BASE_DIR, "diagrama_despliegue.png")

prs = Presentation()
prs.slide_width  = SLIDE_W
prs.slide_height = SLIDE_H
slide_num = [0]

# ── Helpers ─────────────────────────────────────────────────────────────

def _blank_slide():
    return prs.slides.add_slide(prs.slide_layouts[6])

def _set_slide_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def _add_title_bar(slide, title_text):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, TITLE_H)
    shp.fill.solid(); shp.fill.fore_color.rgb = PRIMARY; shp.line.fill.background()
    ul = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), TITLE_H, SLIDE_W, ACCENT_H)
    ul.fill.solid(); ul.fill.fore_color.rgb = ACCENT; ul.line.fill.background()
    tf = shp.text_frame; tf.word_wrap = True
    tf.margin_left = MARGIN_L; tf.margin_right = MARGIN_R
    p = tf.paragraphs[0]
    p.text = title_text; p.font.name = FONT_NAME; p.font.size = Pt(28)
    p.font.bold = True; p.font.color.rgb = WHITE; p.alignment = PP_ALIGN.LEFT
    bodyPr = tf._txBody.find(qn('a:bodyPr'))
    if bodyPr is not None: bodyPr.set('anchor', 'ctr')

def _add_footer(slide, num):
    tf_box = slide.shapes.add_textbox(MARGIN_L, FOOTER_TOP, Inches(2), Inches(0.35))
    p = tf_box.text_frame.paragraphs[0]
    p.text = str(num); p.font.name = FONT_NAME; p.font.size = Pt(11)
    p.font.color.rgb = GRAY_TEXT; p.alignment = PP_ALIGN.LEFT

def _bullet_frame(slide, left, top, width, height, items, font_size=Pt(16), spacing=Pt(8)):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame; tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = spacing; p.alignment = PP_ALIGN.LEFT
        if isinstance(item, tuple):
            run_b = p.add_run()
            run_b.text = item[0]; run_b.font.name = FONT_NAME
            run_b.font.size = font_size; run_b.font.bold = True; run_b.font.color.rgb = DARK_TEXT
            run_n = p.add_run()
            run_n.text = item[1]; run_n.font.name = FONT_NAME
            run_n.font.size = font_size; run_n.font.color.rgb = DARK_TEXT
        else:
            bullet = "\u2022  " if not item[0].isdigit() else ""
            run = p.add_run()
            run.text = bullet + item; run.font.name = FONT_NAME
            run.font.size = font_size; run.font.color.rgb = DARK_TEXT

def _section_heading(slide, text, left, top, width=None, font_size=Pt(18)):
    if width is None: width = Inches(5.6)
    txBox = slide.shapes.add_textbox(left, top, width, Inches(0.45))
    p = txBox.text_frame.paragraphs[0]
    p.text = text; p.font.name = FONT_NAME; p.font.size = font_size
    p.font.bold = True; p.font.color.rgb = ACCENT; p.alignment = PP_ALIGN.LEFT

def _add_slide(title, bg_color, content_builder):
    slide_num[0] += 1
    slide = _blank_slide()
    _set_slide_bg(slide, bg_color)
    _add_title_bar(slide, title)
    _add_footer(slide, slide_num[0])
    content_builder(slide)
    return slide

def _add_image(slide, path, left, top, width):
    if os.path.exists(path):
        slide.shapes.add_picture(path, left, top, width=width)

def _two_col_text(slide, left_title, left_items, right_title, right_items,
                  left_col=None, right_col=None, font_size=Pt(14), spacing=Pt(10)):
    if left_col is None: left_col = MARGIN_L
    if right_col is None: right_col = Inches(6.8)
    _section_heading(slide, left_title, left_col, MARGIN_TOP)
    _bullet_frame(slide, left_col, MARGIN_TOP + Inches(0.5), Inches(5.6), Inches(5.2),
                  left_items, font_size, spacing)
    _section_heading(slide, right_title, right_col, MARGIN_TOP)
    _bullet_frame(slide, right_col, MARGIN_TOP + Inches(0.5), Inches(5.6), Inches(5.2),
                  right_items, font_size, spacing)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 1: PORTADA
# ══════════════════════════════════════════════════════════════════════════
s = _blank_slide()
_set_slide_bg(s, WHITE)

cover = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, SLIDE_H)
cover.fill.solid(); cover.fill.fore_color.rgb = PRIMARY; cover.line.fill.background()

stripe = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(6.5), SLIDE_W, Inches(1.0))
stripe.fill.solid(); stripe.fill.fore_color.rgb = ACCENT; stripe.line.fill.background()

tf = s.shapes.add_textbox(Inches(1.0), Inches(1.0), Inches(11.3), Inches(2.2))
tf.text_frame.word_wrap = True
p = tf.text_frame.paragraphs[0]
p.text = "Modelado UML del Sistema de Informacion\nFarmacia Integracion del Norte"
p.font.name = FONT_NAME; p.font.size = Pt(36); p.font.bold = True
p.font.color.rgb = WHITE; p.alignment = PP_ALIGN.CENTER

tf2 = s.shapes.add_textbox(Inches(1.0), Inches(3.0), Inches(11.3), Inches(1.2))
tf2.text_frame.word_wrap = True
p2 = tf2.text_frame.paragraphs[0]
p2.text = "Diagramas de Secuencia, Actividad y Despliegue  |  Actividad 3"
p2.font.name = FONT_NAME; p2.font.size = Pt(20); p2.font.color.rgb = ACCENT
p2.alignment = PP_ALIGN.CENTER

sep = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.0), Inches(4.2), Inches(5.33), Pt(2))
sep.fill.solid(); sep.fill.fore_color.rgb = ACCENT; sep.line.fill.background()

info = [
    ("Integrantes: Delsy Noelia Cuellar Chung y Freddy Emmanuel Ponce", False),
    ("Sistemas de Informacion II", True),
    ("Docente: Requena Llorentty Jimmy Nataniel", False),
    ("Universidad Privada Domingo Savio", True),
    ("Santa Cruz de la Sierra, 2026", False),
]
for i, (text, bold) in enumerate(info):
    tb = s.shapes.add_textbox(Inches(2.0), Inches(4.5) + Inches(i * 0.35), Inches(9.3), Inches(0.35))
    p = tb.text_frame.paragraphs[0]
    p.text = text; p.font.name = FONT_NAME; p.font.size = Pt(15); p.font.bold = bold
    p.font.color.rgb = WHITE; p.alignment = PP_ALIGN.CENTER

slide_num[0] = 1
_add_footer(s, 1)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 2: ALCANCE
# ══════════════════════════════════════════════════════════════════════════
def _s2(slide):
    items = [
        "3 Diagramas de Secuencia para flujos criticos (CU01, CU03, CU08)",
        "2 Diagramas de Actividad para procesos de negocio clave",
        "1 Diagrama de Despliegue con infraestructura tecnologica propuesta",
        "Coherencia total con los 10 casos de uso y 14 clases de la Actividad 2",
        "Herramienta CASE: PlantUML + plantuml.com",
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.5), items, Pt(17), Pt(12))

_add_slide("Alcance de la Actividad 3", LIGHT_BG, _s2)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 3: SD Registrar Venta
# ══════════════════════════════════════════════════════════════════════════
def _s3(slide):
    _add_image(slide, SD_VENTA_PNG, Inches(0.3), Inches(1.0), Inches(9.5))
    _section_heading(slide, "CU01 Registrar Venta  |  6 lifelines  |  loop + alt + opt  |  <<include>> CU02  |  <<extend>> CU05, CU10", MARGIN_L, Inches(6.5), Inches(11.5), Pt(13))

_add_slide("Diagrama de Secuencia: Registrar Venta (CU01)", WHITE, _s3)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 4: SD Gestionar Inventario
# ══════════════════════════════════════════════════════════════════════════
def _s4(slide):
    _add_image(slide, SD_INVENTARIO_PNG, Inches(0.3), Inches(1.0), Inches(9.5))
    _section_heading(slide, "CU03 Gestionar Inventario  |  6 lifelines  |  <<include>> CU05 Alerta Vencimiento  |  opt ajuste", MARGIN_L, Inches(6.5), Inches(11.5), Pt(13))

_add_slide("Diagrama de Secuencia: Gestionar Inventario (CU03)", WHITE, _s4)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 5: SD Gestionar Compras
# ══════════════════════════════════════════════════════════════════════════
def _s5(slide):
    _add_image(slide, SD_COMPRAS_PNG, Inches(0.3), Inches(1.0), Inches(9.5))
    _section_heading(slide, "CU08 Gestionar Compras  |  6 lifelines  |  <<include>> CU07 Stock Minimo  |  loop productos + actualizacion stock", MARGIN_L, Inches(6.5), Inches(11.5), Pt(13))

_add_slide("Diagrama de Secuencia: Gestionar Compras (CU08)", WHITE, _s5)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 6: AD Proceso de Venta
# ══════════════════════════════════════════════════════════════════════════
def _s6(slide):
    _add_image(slide, AD_VENTA_PNG, Inches(0.3), Inches(1.0), Inches(9.5))
    _section_heading(slide, "3 carriles: Farmaceutico, Sistema, BD  |  4 decisiones  |  bucle agregar productos  |  CU01 + CU02 + CU05 + CU10", MARGIN_L, Inches(6.5), Inches(11.5), Pt(13))

_add_slide("Diagrama de Actividad: Proceso de Venta", WHITE, _s6)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 7: AD Proceso de Compra
# ══════════════════════════════════════════════════════════════════════════
def _s7(slide):
    _add_image(slide, AD_COMPRA_PNG, Inches(0.3), Inches(1.0), Inches(9.5))
    _section_heading(slide, "3 carriles: Administrador, Sistema, Proveedor  |  decision conformidad  |  CU04 + CU07 + CU08", MARGIN_L, Inches(6.5), Inches(11.5), Pt(13))

_add_slide("Diagrama de Actividad: Proceso de Compra", WHITE, _s7)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 8: Despliegue
# ══════════════════════════════════════════════════════════════════════════
def _s8(slide):
    _add_image(slide, DEPLOY_PNG, Inches(0.3), Inches(1.0), Inches(9.5))
    _section_heading(slide, "4 nodos: Browser, Tomcat/Spring Boot, PostgreSQL, Impresora  |  HTTPS + JDBC + TCP/IP  |  open source", MARGIN_L, Inches(6.5), Inches(11.5), Pt(13))

_add_slide("Diagrama de Despliegue: Infraestructura Propuesta", WHITE, _s8)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 9: Trazabilidad + Eje Transversal y ODS
# ══════════════════════════════════════════════════════════════════════════
def _s9(slide):
    left = [
        "14 clases \u2192 10 casos de uso",
        "3 SD + 2 AD \u2192 cubren 100% de CUs criticos",
        "DD \u2192 consistente con modelo de clases",
    ]
    right = [
        ("Tecnologias Emergentes e IA: ", "UML base para sistemas inteligentes"),
        ("Investigacion Formativa: ", "caso real boliviano"),
        ("ODS 9: ", "Digitalizacion PyME farmaceutica"),
        ("ODS 17: ", "Alianza UPDS-Farmacia, transferencia conocimiento"),
    ]
    _two_col_text(slide, "Trazabilidad", left, "Eje Transversal y ODS", right)

_add_slide("Trazabilidad General, Eje Transversal y ODS", LIGHT_BG, _s9)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 10: Conclusiones + Referencias
# ══════════════════════════════════════════════════════════════════════════
def _s10(slide):
    # Left: conclusions
    items = [
        "6 diagramas UML 2.5 modelan dinamica e infraestructura del sistema",
        "Coherencia total con Actividad 2 validada mediante trazabilidad",
        "Arquitectura viable para PyME: open source, 3-tier, escalable",
        "Portafolio UML completo: 8 diagramas documentan analisis y diseno",
    ]
    _section_heading(slide, "Conclusiones", MARGIN_L, MARGIN_TOP)
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP + Inches(0.5), Inches(5.6), Inches(4.5), items, Pt(14), Pt(10))

    # Right: key references
    _section_heading(slide, "Referencias Clave", Inches(6.8), MARGIN_TOP)
    refs = [
        "Larman, C. (2004). Applying UML and patterns (3rd ed.). Prentice Hall.",
        "Rumbaugh, J., Jacobson, I., & Booch, G. (2004). UML reference manual (2nd ed.). Addison-Wesley.",
        "Booch, G., Rumbaugh, J., & Jacobson, I. (2005). UML user guide (2nd ed.). Addison-Wesley.",
        "OMG (2015). UML 2.5 Specification.",
    ]
    ref_box = slide.shapes.add_textbox(Inches(6.8), MARGIN_TOP + Inches(0.5), Inches(5.6), Inches(5.0))
    tf = ref_box.text_frame; tf.word_wrap = True
    for i, ref in enumerate(refs):
        pr = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        pr.text = ref; pr.font.name = FONT_NAME; pr.font.size = Pt(11)
        pr.font.color.rgb = DARK_TEXT; pr.space_after = Pt(8)

    # separator
    vsep = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.55), MARGIN_TOP, Pt(2), Inches(5.0))
    vsep.fill.solid(); vsep.fill.fore_color.rgb = ACCENT; vsep.line.fill.background()

_add_slide("Conclusiones y Referencias", WHITE, _s10)

# ── Save ─────────────────────────────────────────────────────────────────
prs.save(OUTPUT_PATH)
print(f"Presentacion generada: {OUTPUT_PATH}")
print(f"Slides: {len(prs.slides)}")
