#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Presentacion UML - Modelado del Sistema de Gestion Farmaceutica
Farmacia Integracion del Norte - Actividad 2
10 slides, 16:9, mismo diseno navy/teal.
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
OUTPUT_PATH = os.path.join(BASE_DIR, "Presentacion_UML.pptx")
USECASE_PNG = os.path.join(BASE_DIR, "diagrama_casos_uso.png")
CLASS_PNG   = os.path.join(BASE_DIR, "diagrama_clases.png")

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
p2.text = "Diagramas de Casos de Uso y Clases  |  Normas UML 2.5"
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
# SLIDE 2: INTRODUCCION / PROBLEMA
# ══════════════════════════════════════════════════════════════════════════
def _s2(slide):
    items = [
        "Farmacia Integracion del Norte: PyME farmaceutica, Santa Cruz, Bolivia",
        "Diagnostico (Actividad 1): control manual de inventario mediante libros fisicos",
        ("Problemas identificados: ", "perdida de conteo, stock desconocido, vencimientos sin monitoreo, decisiones sin datos"),
        ("Necesidad: ", "sistema de informacion basico para control de inventario y alertas de vencimiento"),
        ("Objetivo: ", "modelar requisitos funcionales y estructura de datos con UML 2.5"),
        ("Entregables: ", "diagrama de casos de uso + diagrama de clases + informe APA 7"),
        ("Herramienta CASE: ", "draw.io (app.diagrams.net)"),
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.5), items, Pt(17), Pt(10))

_add_slide("Introduccion y Contexto", LIGHT_BG, _s2)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 3: MARCO TEORICO UML
# ══════════════════════════════════════════════════════════════════════════
def _s3(slide):
    items = [
        ("UML: ", "Lenguaje Unificado de Modelado (Booch, Rumbaugh & Jacobson, 2005). Estandar OMG 2.5 (2015)"),
        ("14 diagramas: ", "7 estructurales + 7 de comportamiento"),
        ("Casos de Uso: ", "comportamiento funcional desde perspectiva del actor"),
        ("Clases: ", "estructura estatica: entidades, atributos, metodos, relaciones"),
        ("Relaciones CU: ", "<<include>> (obligatoria), <<extend>> (opcional), generalizacion"),
        ("Relaciones Clases: ", "asociacion, agregacion (rombo vacio), composicion (rombo lleno), herencia"),
        ("UML en PyMEs: ", "facilita digitalizacion, documenta conocimiento del negocio (Dini et al., 2021)"),
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.5), items, Pt(16), Pt(10))

_add_slide("Marco Teorico: UML 2.5", WHITE, _s3)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 4: DIAGRAMA DE CASOS DE USO
# ══════════════════════════════════════════════════════════════════════════
def _s4(slide):
    _add_image(slide, USECASE_PNG, Inches(0.3), MARGIN_TOP, Inches(7.5))
    items = [
        ("3 Actores: ", "Usuario (abstracto) \u2192 Farmaceutico, Administrador + Sistema Facturacion (futuro)"),
        "10 Casos de Uso dentro del rectangulo de sistema",
        "Nomenclatura verbo+sustantivo: Registrar Venta, Gestionar Inventario, etc.",
        "Actores FUERA del boundary per UML 2.x",
    ]
    _bullet_frame(slide, Inches(8.2), MARGIN_TOP, Inches(4.8), Inches(5.0), items, Pt(14), Pt(10))

_add_slide("Diagrama de Casos de Uso", WHITE, _s4)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 5: RELACIONES ENTRE CASOS DE USO
# ══════════════════════════════════════════════════════════════════════════
def _s5(slide):
    left = [
        ("Farmaceutico: ", "CU01 Registrar Venta, CU02 Consultar Medicamento, CU10 Sustancia Controlada"),
        ("Administrador: ", "CU03 Inventario, CU04 Entrada Productos, CU06 Reporte Ventas, CU07 Stock Minimo, CU08 Compras, CU09 Usuarios"),
        ("Automatico: ", "CU05 Alerta de Vencimiento (disparado por CU01 y CU03)"),
    ]
    right = [
        ("<<include>> (4): ", "CU01\u2192CU02, CU03\u2192CU05, CU08\u2192CU07, CU04\u2192CU03"),
        ("<<extend>> (2): ", "CU05\u2192CU01, CU10\u2192CU01  (extendido \u2192 base)"),
        ("Generalizacion (1): ", "Usuario \u2190 Farmaceutico, Administrador"),
    ]
    _section_heading(slide, "Actores y sus Casos de Uso", MARGIN_L, MARGIN_TOP)
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP + Inches(0.5), Inches(5.6), Inches(5.2), left, Pt(14), Pt(8))
    _section_heading(slide, "Relaciones UML", Inches(6.8), MARGIN_TOP)
    _bullet_frame(slide, Inches(6.8), MARGIN_TOP + Inches(0.5), Inches(5.6), Inches(5.2), right, Pt(14), Pt(8))

_add_slide("Casos de Uso: Actores y Relaciones", LIGHT_BG, _s5)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 6: DIAGRAMA DE CLASES
# ══════════════════════════════════════════════════════════════════════════
def _s6(slide):
    _add_image(slide, CLASS_PNG, Inches(0.1), Inches(0.95), Inches(8.3))
    items = [
        ("14 clases: ", "12 entidades + 2 subclases (Farmaceutico, Administrador)"),
        "Atributos: +nombre: Tipo  |  Metodos: +nombre(): Retorno",
        ("Relaciones: ", "asociacion (11), agregacion (1), composicion (2), herencia (2)"),
        "Multiplicidades en todas las relaciones",
    ]
    _bullet_frame(slide, Inches(8.7), MARGIN_TOP, Inches(4.3), Inches(5.0), items, Pt(14), Pt(10))

_add_slide("Diagrama de Clases", WHITE, _s6)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 7: CLASES Y RELACIONES CLAVE
# ══════════════════════════════════════════════════════════════════════════
def _s7(slide):
    left = [
        ("Producto: ", "entidad central. 12 atributos, 3 metodos. Vinculado a 6 clases"),
        ("Venta \u25b8 DetalleVenta: ", "composicion (1 \u2192 1..*). Calcula totales, genera comprobantes"),
        ("Compra \u25b8 DetalleCompra: ", "composicion (1 \u2192 1..*). Documenta adquisiciones"),
        ("Usuario (abstracta): ", "autentica, controla permisos. Subclases: Farmaceutico, Administrador"),
    ]
    right = [
        ("Inventario: ", "trazabilidad completa de movimientos de stock"),
        ("AlertaVencimiento: ", "automatiza deteccion de productos proximos a caducar"),
        ("SustanciaControlada: ", "registro legal diferenciado para medicamentos de control especial"),
        ("Categoria \u25C7 Producto: ", "agregacion (1 \u2192 *). Productos pueden existir sin categoria"),
    ]
    _section_heading(slide, "Nucleo Transaccional", MARGIN_L, MARGIN_TOP)
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP + Inches(0.5), Inches(5.8), Inches(5.2), left, Pt(14), Pt(8))
    _section_heading(slide, "Subsistema de Control", Inches(6.9), MARGIN_TOP)
    _bullet_frame(slide, Inches(6.9), MARGIN_TOP + Inches(0.5), Inches(5.8), Inches(5.2), right, Pt(14), Pt(8))

_add_slide("Clases y Relaciones Clave", LIGHT_BG, _s7)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 8: TRAZABILIDAD
# ══════════════════════════════════════════════════════════════════════════
def _s8(slide):
    items = [
        "Toda clase vinculada a al menos un caso de uso \u2192 coherencia garantizada",
        ("Producto: ", "participa en 9 de 10 casos de uso (clase central del dominio)"),
        ("Venta/DetalleVenta: ", "CU01, CU06, CU10"),
        ("Inventario: ", "CU03, CU04, CU05, CU07 (controla existencias y dispara alertas)"),
        ("AlertaVencimiento: ", "CU05, CU07 (notifica vencimientos y stock bajo)"),
        ("SustanciaControlada: ", "CU01, CU10 (registro legal obligatorio)"),
        ("Farmaceutico/Administrador: ", "cada subclase vinculada a sus casos de uso especificos"),
    ]
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP, Inches(11.5), Inches(5.5), items, Pt(16), Pt(10))

_add_slide("Validacion: Tabla de Trazabilidad", WHITE, _s8)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 9: EJE TRANSVERSAL + ODS
# ══════════════════════════════════════════════════════════════════════════
def _s9(slide):
    left = [
        ("Tecnologias Emergentes e IA: ", "UML sienta bases para funcionalidades inteligentes futuras: prediccion de demanda, deteccion de anomalias en inventario"),
        ("Investigacion formativa: ", "experiencia de modelado sobre caso real fortalece competencias analiticas"),
        ("Pensamiento critico: ", "validacion de coherencia mediante trazabilidad \u2192 rigor metodologico"),
    ]
    right = [
        ("ODS 9 - Industria, Innovacion e Infraestructura: ", "digitalizacion de PyME farmaceutica latinoamericana. Promueve industrializacion inclusiva y sostenible"),
        ("ODS 4 - Educacion de Calidad: ", "aplicacion de metodologias formales de ingenieria de software en contexto academico"),
    ]
    _section_heading(slide, "Eje Transversal", MARGIN_L, MARGIN_TOP)
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP + Inches(0.5), Inches(5.6), Inches(4.5), left, Pt(14), Pt(10))
    _section_heading(slide, "ODS Vinculados", Inches(6.8), MARGIN_TOP)
    _bullet_frame(slide, Inches(6.8), MARGIN_TOP + Inches(0.5), Inches(5.6), Inches(4.5), right, Pt(14), Pt(10))

_add_slide("Eje Transversal y ODS", LIGHT_BG, _s9)

# ══════════════════════════════════════════════════════════════════════════
# SLIDE 10: CONCLUSIONES + REFERENCIAS
# ══════════════════════════════════════════════════════════════════════════
def _s10(slide):
    # Left: conclusions
    items = [
        "UML 2.5 efectivo para analisis de sistemas en PyMEs latinoamericanas",
        "10 casos de uso + 14 clases modelan completamente el dominio farmaceutico",
        "Coherencia validada: tabla de trazabilidad 14/14 clases cubiertas",
        "draw.io: herramienta CASE gratuita, accesible, exportable a PNG/PDF",
        "Base solida para implementacion futura del sistema",
    ]
    _section_heading(slide, "Conclusiones", MARGIN_L, MARGIN_TOP)
    _bullet_frame(slide, MARGIN_L, MARGIN_TOP + Inches(0.5), Inches(5.6), Inches(4.5), items, Pt(14), Pt(10))

    # Right: key references
    _section_heading(slide, "Referencias Clave", Inches(6.8), MARGIN_TOP)
    refs = [
        "Booch, G., Rumbaugh, J., & Jacobson, I. (2005). The unified modeling language user guide (2nd ed.). Addison-Wesley.",
        "Object Management Group. (2015). OMG UML 2.5 (formal/2015-03-01).",
        "Dini, M., Gligo, N., & Patino, A. (2021). Transformacion digital de las mipymes en America Latina. CEPAL.",
        "Alam, M. K., Thakur, O. A., & Islam, F. T. (2024). Inventory management systems of SMEs in Bangladesh. Rajagiri Management Journal, 18(1). DOI: 10.1108/RAMJ-09-2022-0145",
        "George, S., & Elrashid, S. (2023). Inventory management and pharmaceutical supply chain... SAGE Open, 13(1). DOI: 10.1177/21582440221149717",
    ]
    ref_box = slide.shapes.add_textbox(Inches(6.8), MARGIN_TOP + Inches(0.5), Inches(5.6), Inches(5.0))
    tf = ref_box.text_frame; tf.word_wrap = True
    for i, ref in enumerate(refs):
        pr = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        pr.text = ref; pr.font.name = FONT_NAME; pr.font.size = Pt(10)
        pr.font.color.rgb = DARK_TEXT; pr.space_after = Pt(8)

    # separator
    vsep = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.55), MARGIN_TOP, Pt(2), Inches(5.0))
    vsep.fill.solid(); vsep.fill.fore_color.rgb = ACCENT; vsep.line.fill.background()

_add_slide("Conclusiones y Referencias", WHITE, _s10)

# ── Save ─────────────────────────────────────────────────────────────────
prs.save(OUTPUT_PATH)
print(f"Presentacion generada: {OUTPUT_PATH}")
print(f"Slides: {len(prs.slides)}")
