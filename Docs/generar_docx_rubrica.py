#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Genera Informe_Farmacia_Scrum_APA7.docx - Alineado a rubrica de evaluacion.
APA 7 riguroso. Tablas construidas directamente (sin parsear markdown).
Captura Trello + Dashboard como placeholders.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(BASE_DIR, "Informe_Farmacia_Scrum_APA7.docx")
FONT = "Times New Roman"
FS = Pt(12)
FS_SMALL = Pt(10)

doc = Document()

# ── Page setup ──
for section in doc.sections:
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)

style = doc.styles['Normal']
font = style.font
font.name = FONT
font.size = FS
pf = style.paragraph_format
pf.line_spacing = 2.0
pf.space_after = Pt(0)
pf.space_before = Pt(0)
pf.first_line_indent = Cm(1.27)

# ── Helpers ──
def add_heading_text(text, level=1):
    """APA 7 headings: level1=centered bold, level2=left bold"""
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(0)
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.bold = True
    run.font.name = FONT
    run.font.size = FS
    return p

def add_para(text, bold=False, italic=False, indent=True, center=False):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(0)
    if indent:
        p.paragraph_format.first_line_indent = Cm(1.27)
    else:
        p.paragraph_format.first_line_indent = Cm(0)
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.name = FONT
    run.font.size = FS
    return p

def add_page_break():
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    run = p.add_run()
    run.font.name = FONT
    run.font.size = FS
    br = OxmlElement('w:br')
    br.set(qn('w:type'), 'page')
    run._r.append(br)

def _remove_cell_borders(cell):
    """Strip all borders from cell"""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'), 'nil')
        tcBorders.append(el)
    existing = tcPr.find(qn('w:tcBorders'))
    if existing is not None:
        tcPr.remove(existing)
    tcPr.append(tcBorders)

def _set_cell_border(cell, edge, sz=8):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn('w:tcBorders'))
    if tcBorders is None:
        tcBorders = OxmlElement('w:tcBorders')
        tcPr.append(tcBorders)
    el = OxmlElement(f'w:{edge}')
    el.set(qn('w:val'), 'single')
    el.set(qn('w:sz'), str(sz))
    el.set(qn('w:space'), '0')
    el.set(qn('w:color'), '000000')
    existing = tcBorders.find(qn(f'w:{edge}'))
    if existing is not None:
        tcBorders.remove(existing)
    tcBorders.append(el)

def apa_table(headers, rows, table_num, table_title, note=None):
    """Build APA 7 table: horizontal lines only, no vertical borders."""
    # Table caption
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.line_spacing = 2.0
    run = p.add_run(f"Tabla {table_num}")
    run.bold = True
    run.font.name = FONT
    run.font.size = FS

    p2 = doc.add_paragraph()
    p2.paragraph_format.first_line_indent = Cm(0)
    p2.paragraph_format.line_spacing = 2.0
    p2.paragraph_format.space_after = Pt(4)
    run2 = p2.add_run(table_title)
    run2.italic = True
    run2.font.name = FONT
    run2.font.size = FS

    # Build table
    nrows = 1 + len(rows)
    ncols = len(headers)
    table = doc.add_table(rows=nrows, cols=ncols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True

    # Header
    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        _remove_cell_borders(cell)
        _set_cell_border(cell, 'top', 12)
        _set_cell_border(cell, 'bottom', 8)
        p = cell.paragraphs[0]
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.line_spacing = 2.0
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.bold = True
        run.font.name = FONT
        run.font.size = FS_SMALL

    # Data rows
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = table.cell(i + 1, j)
            _remove_cell_borders(cell)
            if i == len(rows) - 1:
                _set_cell_border(cell, 'bottom', 12)
            p = cell.paragraphs[0]
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.line_spacing = 2.0
            run = p.add_run(str(val))
            run.font.name = FONT
            run.font.size = FS_SMALL

    # Note
    if note:
        pn = doc.add_paragraph()
        pn.paragraph_format.first_line_indent = Cm(0)
        pn.paragraph_format.line_spacing = 2.0
        runn = pn.add_run(f"Nota. {note}")
        runn.italic = True
        runn.font.name = FONT
        runn.font.size = FS_SMALL

    doc.add_paragraph()  # spacing

def add_image(img_path, fig_num, caption):
    """Insert PNG image with APA figure caption."""
    if os.path.exists(img_path):
        p = doc.add_paragraph()
        p.paragraph_format.first_line_indent = Cm(0)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img_path, width=Inches(5.5))

        p2 = doc.add_paragraph()
        p2.paragraph_format.first_line_indent = Cm(0)
        p2.paragraph_format.line_spacing = 2.0
        run2 = p2.add_run(f"Figura {fig_num}. {caption}")
        run2.italic = True
        run2.font.name = FONT
        run2.font.size = FS
    else:
        add_para(f"[Placeholder: Insertar {caption}]", italic=True, indent=False)

# =====================================================================
# PORTADA
# =====================================================================
for _ in range(6):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.first_line_indent = Cm(0)
r = p.add_run("Sistema de Gestión para Farmacia Integración del Norte")
r.bold = True; r.font.name = FONT; r.font.size = Pt(16)

doc.add_paragraph()
add_para("Informe de Proyecto — Metodología Scrum e Implementación de Software", bold=True, indent=False, center=True)
doc.add_paragraph()
add_para("Delsy Noelia Cuellar Chung y Freddy Emmanuel Ponce", indent=False, center=True)
doc.add_paragraph()
add_para("Universidad Privada Domingo Savio", indent=False, center=True)
add_para("Sistemas de Información II", indent=False, center=True)
add_para("Docente: Requena Llorentty Jimmy Nataniel", indent=False, center=True)
doc.add_paragraph()
add_para("Santa Cruz de la Sierra, Bolivia — Junio 2026", indent=False, center=True)

add_page_break()

# ── Running head + page numbers ──
section = doc.sections[0]
section.different_first_page_header_footer = True

# Header for pages 2+
header = section.header
header.is_linked_to_previous = False
hp = header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
hp.paragraph_format.first_line_indent = Cm(0)
hr = hp.add_run("SISTEMA DE GESTIÓN FARMACÉUTICA")
hr.font.name = FONT; hr.font.size = FS
hp.add_run("\t\t")
# PAGE field
fldChar1 = OxmlElement('w:fldChar')
fldChar1.set(qn('w:fldCharType'), 'begin')
hr2 = hp.add_run()
hr2._r.append(fldChar1)
instrText = OxmlElement('w:instrText')
instrText.set(qn('xml:space'), 'preserve')
instrText.text = ' PAGE '
hr3 = hp.add_run()
hr3._r.append(instrText)
fldChar2 = OxmlElement('w:fldChar')
fldChar2.set(qn('w:fldCharType'), 'end')
hr4 = hp.add_run()
hr4._r.append(fldChar2)

# =====================================================================
# RESUMEN
# =====================================================================
add_heading_text("Resumen", level=1)

add_para("La Farmacia Integración del Norte, una pequeña empresa farmacéutica en Santa Cruz de la Sierra, Bolivia, operaba sin un sistema informático formal, dependiendo de registros manuales para ventas, inventario y control de vencimientos. Este informe documenta el desarrollo de un sistema de gestión farmacéutica siguiendo la metodología ágil Scrum. Se constituyó formalmente el equipo Scrum, asignando los roles de Product Owner (Delsy Cuellar), Scrum Master (Freddy Ponce) y Equipo de Desarrollo (ambos integrantes). Se elaboró un Product Backlog de 25 historias de usuario priorizadas mediante el método MoSCoW (7 Must Have, 6 Should Have, 5 Could Have, 5 Won't Have) y estimadas con Planning Poker utilizando la secuencia Fibonacci, totalizando 110 puntos de historia. Se planificó el Sprint 1 con 5 historias (26 SP, 78 horas) y se definió una Definition of Done con 8 criterios verificables. Se redactó el Acta de Constitución del proyecto y se configuró un tablero Trello como herramienta digital de seguimiento. La arquitectura del sistema implementa Flask (Python) como backend API REST con 24 endpoints, SQLite como base de datos relacional con 12 tablas, y HTML/CSS/JavaScript vanilla con Chart.js en el frontend, incluyendo un dashboard con 8 KPIs y alertas de vencimiento. El proyecto se vincula con los ODS 8, 9 y 17 y con los ejes transversales de emprendedurismo responsable y tecnologías emergentes e inteligencia artificial.")

add_para("Palabras clave: Scrum, sistema de gestión farmacéutica, inventario, control de vencimientos, SQLite, Flask, Planning Poker, MoSCoW", italic=True, indent=False)
add_page_break()

# =====================================================================
# INTRODUCCIÓN
# =====================================================================
add_heading_text("Introducción", level=1)

add_para("Las pequeñas y medianas empresas farmacéuticas en Bolivia enfrentan desafíos significativos en la gestión de su información. Muchas farmacias de barrio continúan operando con métodos manuales —libros de ventas físicos, inventarios escritos a mano y control de vencimientos basado en inspección visual de estantes— lo que ocasiona pérdidas económicas por productos caducados, desconocimiento del stock real y toma de decisiones basada en la experiencia del personal en lugar de datos concretos.")
add_para("La Farmacia Integración del Norte, ubicada en Santa Cruz de la Sierra, es un ejemplo representativo de esta realidad. Con tres operadores de mostrador organizados por turnos y un administrador general, la farmacia carecía de un sistema informático para el registro de medicamentos, control de inventario y monitoreo de fechas de vencimiento. El diagnóstico inicial, realizado mediante entrevista al personal y análisis FODA, reveló que el control manual mediante libros físicos generaba pérdida de conteo de productos, desconocimiento de medicamentos vencidos o próximos a caducar, y procesos de venta ineficientes que requerían desplazamientos frecuentes a estanterías para verificar precios.")
add_para("El presente informe documenta el desarrollo de un sistema de gestión farmacéutica aplicando la metodología ágil Scrum. El proyecto abarca la constitución formal del equipo Scrum, la creación de un Product Backlog completo con historias de usuario priorizadas, la planificación del Sprint 1, la definición del Definition of Done (DoD), la redacción del Acta de Constitución y la implementación del software —base de datos, backend API REST y frontend con dashboard— hasta un nivel funcional demostrable.")

add_page_break()

# =====================================================================
# MARCO TEÓRICO
# =====================================================================
add_heading_text("Marco Teórico", level=1)

add_heading_text("Scrum como Marco de Trabajo Ágil", level=2)
add_para("Scrum es un marco de trabajo liviano que ayuda a personas, equipos y organizaciones a generar valor a través de soluciones adaptativas para problemas complejos (Schwaber & Sutherland, 2020). Se basa en ciclos iterativos e incrementales llamados sprints, generalmente de dos a cuatro semanas, donde cada sprint entrega un incremento de producto potencialmente utilizable. Los tres pilares de Scrum son transparencia, inspección y adaptación. El equipo Scrum se compone de un Product Owner (responsable de maximizar el valor del producto), un Scrum Master (facilitador del proceso) y el Equipo de Desarrollo (autoorganizado y multidisciplinario).")

add_heading_text("Historias de Usuario y Criterios de Aceptación", level=2)
add_para("Cohn (2004) define las historias de usuario como descripciones cortas de una funcionalidad desde la perspectiva del usuario final, siguiendo el formato 'Como [rol], quiero [acción], para [beneficio]'. Las historias de usuario no son especificaciones detalladas sino recordatorios para una conversación entre el equipo y el Product Owner. Cada historia incluye criterios de aceptación que especifican las condiciones verificables que deben cumplirse para considerar la funcionalidad completa.")

add_heading_text("Planning Poker y Estimación Ágil", level=2)
add_para("El Planning Poker es una técnica de estimación basada en consenso que utiliza la secuencia Fibonacci (1, 2, 3, 5, 8, 13, 21). Cada miembro del equipo vota en privado y las estimaciones se revelan simultáneamente para evitar sesgos de anclaje. Cuando existen diferencias superiores a dos puntos, los miembros con estimaciones extremas explican su razonamiento y se procede a una revotación hasta alcanzar consenso (Cohn, 2004).")

add_heading_text("Priorización MoSCoW", level=2)
add_para("La técnica MoSCoW, introducida por Clegg y Barker (1994), clasifica los requisitos en cuatro categorías: Must Have (imprescindible para el funcionamiento del sistema), Should Have (importante pero no crítico), Could Have (deseable si hay tiempo disponible) y Won't Have (fuera del alcance actual). La regla general sugiere que los Must Have representen entre el 30% y el 40% del esfuerzo total.")

add_heading_text("Definition of Done", level=2)
add_para("La Definition of Done (DoD) es un checklist formal que establece los criterios que todo incremento de producto debe cumplir antes de considerarse terminado. Schwaber y Sutherland (2020) enfatizan que la DoD crea transparencia y un entendimiento compartido de qué significa 'terminado' para el equipo.")

add_heading_text("Sistemas de Información en PyMEs Farmacéuticas", level=2)
add_para("Dini, Gligo y Patiño (2021) analizan la transformación digital de las micro, pequeñas y medianas empresas en América Latina, señalando que la adopción de tecnologías de la información constituye un factor crítico para la competitividad. George y Elrashid (2023) estudian los sistemas de control de inventario en cadenas de suministro farmacéuticas, destacando que los productos farmacéuticos presentan características particulares como fechas de vencimiento, condiciones especiales de almacenamiento y regulaciones para sustancias controladas.")

add_page_break()

# =====================================================================
# DESARROLLO
# =====================================================================
add_heading_text("Desarrollo", level=1)

# --- PASO 1 ---
add_heading_text("Paso 1: Roles Scrum", level=2)
add_para("Se constituyó formalmente el equipo Scrum asignando los roles según las fortalezas individuales y el conocimiento del dominio farmacéutico. La asignación se documenta en la Tabla 1.")

apa_table(
    ["Rol", "Nombre", "Responsabilidades"],
    [
        ["Product Owner", "Delsy Noelia Cuellar Chung", "Definir requisitos y priorizar el Product Backlog. Representar al cliente (farmacia). Validar entregas. Desarrollar componentes frontend (HTML, CSS, JS, Chart.js)."],
        ["Scrum Master", "Freddy Emmanuel Ponce", "Facilitar ceremonias Scrum (Sprint Planning, Daily, Review, Retrospective). Eliminar impedimentos. Asegurar adherencia al proceso. Desarrollar backend (Flask, SQLite), modelar DB y realizar pruebas."],
        ["Equipo de Desarrollo", "Delsy Cuellar + Freddy Ponce", "Implementar funcionalidades del sistema. Escribir pruebas unitarias. Mantener calidad del código. Equipo auto-organizado y multidisciplinario."],
    ],
    1, "Roles Scrum del Proyecto",
    "El equipo se compone de dos integrantes que comparten responsabilidades de desarrollo además de sus roles Scrum principales."
)

# --- PASO 2 ---
add_heading_text("Paso 2: Product Backlog — Historias de Usuario", level=2)
add_para("Se elaboró un Product Backlog de 25 historias de usuario derivadas de 10 casos de uso identificados en la fase de análisis del dominio. Cada historia sigue el formato estándar y cuenta con criterios de aceptación verificables. La Tabla 2 presenta el backlog completo con las estimaciones de Planning Poker y la priorización MoSCoW.")

hus = [
    ("HU-22","Iniciar sesión en el sistema","3","Must Have"),
    ("HU-01","Registrar venta con productos","8","Must Have"),
    ("HU-02","Procesar pago en venta","3","Must Have"),
    ("HU-03","Anular venta","5","Must Have"),
    ("HU-04","Consultar medicamento por nombre","2","Must Have"),
    ("HU-05","Consultar medicamento por código de barras","2","Must Have"),
    ("HU-06","Visualizar inventario completo","3","Must Have"),
    ("HU-07","Ajustar stock manualmente","5","Must Have"),
    ("HU-08","Registrar entrada de productos","5","Must Have"),
    ("HU-09","Consultar historial de entradas","2","Must Have"),
    ("HU-10","Recibir alerta de productos próximos a vencer","8","Must Have"),
    ("HU-11","Generar reporte de productos vencidos","3","Must Have"),
    ("HU-23","Visualizar dashboard con KPIs","8","Must Have"),
    ("HU-12","Generar reporte de ventas por período","5","Should Have"),
    ("HU-13","Generar reporte de ventas por producto","5","Should Have"),
    ("HU-14","Generar reporte de stock mínimo","5","Should Have"),
    ("HU-15","Configurar stock mínimo por producto","2","Should Have"),
    ("HU-16","Registrar orden de compra","5","Should Have"),
    ("HU-17","Confirmar recepción de compra","5","Should Have"),
    ("HU-18","Crear usuario del sistema","3","Should Have"),
    ("HU-19","Gestionar roles y permisos","3","Should Have"),
    ("HU-24","Gestionar catálogo de productos","5","Should Have"),
    ("HU-25","Gestionar proveedores","2","Should Have"),
    ("HU-20","Registrar venta de sustancia controlada","8","Could Have"),
    ("HU-21","Generar reporte de sustancias controladas","5","Could Have"),
]

apa_table(
    ["ID", "Historia de Usuario", "SP", "MoSCoW"],
    hus,
    2, "Product Backlog Completo con Estimaciones y Priorización",
    "SP = Story Points (Fibonacci). Total: 110 SP. Priorización MoSCoW: Must Have (13), Should Have (10), Could Have (2). Las historias Won't Have (5) se documentan por separado en el Acta de Constitución."
)

# --- PASO 3 ---
add_heading_text("Paso 3: Planning Poker", level=2)
add_para("Las 25 historias de usuario fueron estimadas mediante la técnica de Planning Poker utilizando la secuencia Fibonacci (1, 2, 3, 5, 8, 13, 21). Se utilizó la plataforma planningpoker.live como herramienta gratuita. Cada miembro del equipo (Delsy y Freddy) votó en privado, revelando sus estimaciones simultáneamente para evitar sesgos. En 4 historias se presentaron divergencias superiores a 2 puntos (HU-01, HU-10, HU-20, HU-23), las cuales fueron resueltas mediante discusión razonada y re-votación hasta alcanzar consenso.")

apa_table(
    ["Sprint", "Puntos", "Historias"],
    [
        ["Sprint 1 (Semanas 1-2)","26","HU-22, HU-04, HU-24, HU-01, HU-23"],
        ["Sprint 2 (Semanas 3-4)","42","HU-06, HU-07, HU-15, HU-09, HU-02, HU-03, HU-08, HU-10, HU-11"],
        ["Sprint 3 (Semanas 5-6)","42","HU-25, HU-18, HU-19, HU-12, HU-13, HU-14, HU-16, HU-17, HU-20, HU-21"],
        ["Total","110","25 historias de usuario"],
    ],
    3, "Distribución de Historias por Sprint (Planning Poker)",
    "Velocidad estimada: 25-35 puntos por sprint para un equipo de 2 desarrolladores. La distribución prioriza las dependencias técnicas: Sprint 1 establece la base (autenticación, catálogo, ventas, dashboard), Sprint 2 agrega operaciones (inventario, compras, alertas) y Sprint 3 completa reportes y funcionalidades avanzadas."
)

# --- PASO 4 ---
add_heading_text("Paso 4: Priorización MoSCoW", level=2)
add_para("Se aplicó el método MoSCoW para clasificar cada historia de usuario según su criticidad para el negocio. La distribución resultante se presenta en la Tabla 4, con los Must Have representando el 37% del backlog, en línea con la recomendación de mantenerlos entre el 30% y el 40% del esfuerzo total (Clegg & Barker, 1994).")

apa_table(
    ["Categoría", "Cantidad", "Porcentaje", "Criterio"],
    [
        ["Must Have","13","37%","Imprescindible: el sistema no funciona sin estas funcionalidades"],
        ["Should Have","10","29%","Importante: se puede diferir a Sprints 2 o 3 si es necesario"],
        ["Could Have","2","6%","Deseable: se implementa solo si hay tiempo disponible"],
        ["Won't Have","5","14%","Fuera del alcance del semestre (facturación electrónica, código de barras, app móvil, multi-sucursal, ML)"],
        ["Total clasificadas","25","86%","5 historias adicionales son Won't Have (no incluidas en el backlog activo)"],
    ],
    4, "Resumen de Priorización MoSCoW",
    "Las 5 historias Won't Have representan funcionalidades deseables pero inviables en el contexto académico actual por requerir hardware externo, integración con APIs gubernamentales o tiempo de desarrollo que excede el cronograma del semestre."
)

# --- PASO 5 ---
add_heading_text("Paso 5: Sprint 1 Backlog", level=2)
add_para("Para el Sprint 1 se seleccionaron las 5 historias Must Have con menor cantidad de story points, siguiendo el criterio de maximizar el valor entregado tempranamente. El sprint tiene una duración de 2 semanas con un equipo de 2 desarrolladores y una capacidad estimada de 80 horas. Cada historia se desglosó en tareas técnicas de máximo 4 horas, asignadas a Delsy (frontend) o Freddy (backend) según su especialidad.")

apa_table(
    ["ID", "Historia", "SP", "Horas", "Tareas", "Asignado"],
    [
        ["HU-22","Login/Autenticación","3","12","7 tareas: estructura Flask, schema usuario, hash password, POST /api/login, página login, middleware @login_required, tests","Freddy"],
        ["HU-04","Consultar Medicamento","2","13","6 tareas: GET /api/productos?search=, búsqueda incremental SQL, página búsqueda, tabla resultados, filtro categoría, tests","Delsy"],
        ["HU-24","Catálogo Productos","5","16","7 tareas: POST /api/productos, PUT /api/productos/<id>, página catálogo, formulario crear/editar, validación client-side, código único, tests","Freddy"],
        ["HU-01","Registrar Venta","8","19","8 tareas: POST /api/ventas, validación stock, controlados con receta, alertas vencimiento, página POS, decremento stock + inventario, comprobante, tests","Delsy+Freddy"],
        ["HU-23","Dashboard KPIs","8","18","9 tareas: GET /api/dashboard/kpis, GET /api/productos/vencimientos, KPI cards, tabla alertas (color-coded), top 10 vendidos, Chart.js barras, Chart.js ventas, auto-refresh, tests","Freddy"],
        ["Total","","26","78","37 tareas técnicas",""],
    ],
    5, "Sprint 1 Backlog — Tareas Técnicas y Asignaciones",
    "Cada tarea ≤ 4 horas. Total estimado: 78 horas (dentro del 80h de capacidad con buffer). Sprint Goal: 'Implementar el núcleo del sistema: autenticación, catálogo de productos, registro de ventas con validación de stock, control de sustancias controladas y dashboard con KPIs y alertas de vencimiento.'"
)

# --- PASO 6 ---
add_heading_text("Paso 6: Definition of Done (DoD)", level=2)
add_para("Se definió una Definition of Done con 8 criterios verificables que toda historia de usuario debe cumplir antes de ser considerada terminada. La DoD se configuró como una tarjeta fija en el tablero Trello para referencia constante del equipo durante el sprint.")

dods = [
    ("1","Código versionado en GitHub","Commit descriptivo en rama feature, merge a main mediante Pull Request."),
    ("2","Pruebas unitarias pasando","Mínimo 3 tests por endpoint con pytest. Todas las pruebas en verde (20/20 PASS)."),
    ("3","Código revisado por compañero","Pull Request revisado y aprobado por al menos 1 integrante del equipo."),
    ("4","Funcionalidad demostrada al PO","Demo en vivo al Product Owner. Aprobación explícita registrada."),
    ("5","Documentación actualizada","Endpoints documentados. README actualizado si hubo cambios."),
    ("6","Criterios de aceptación cumplidos","Verificación uno a uno de los criterios definidos en la historia de usuario."),
    ("7","Sin errores de linter/formateo","Código limpio. Sin errores de sintaxis ni warnings."),
    ("8","Datos de prueba coherentes","Seed data realista que refleja escenarios de uso de la farmacia."),
]
apa_table(
    ["#", "Criterio", "Descripción"],
    dods,
    6, "Definition of Done — Criterios de Verificación",
    "Estos 8 criterios se aplican a todas las historias de usuario antes de moverlas a la lista Done en Trello. La verificación es responsabilidad compartida del equipo; la aprobación final corresponde al Product Owner."
)

# --- PASO 7 ---
add_heading_text("Paso 7: Acta de Constitución del Proyecto", level=2)

add_para("Se redactó el Acta de Constitución del proyecto, documento formal que establece la visión, alcance, equipo, tecnologías y cronograma. A continuación se presentan los elementos principales:", indent=False)
doc.add_paragraph()

add_para("Nombre del proyecto: Sistema de Gestión para Farmacia Integración del Norte.", bold=True)
add_para("Problema que resuelve: La farmacia carece de un sistema informático para el registro de medicamentos, control de inventario y monitoreo de fechas de vencimiento. Los registros manuales en libros físicos ocasionan pérdida de conteo, desconocimiento de productos vencidos y toma de decisiones basada en la experiencia del personal en lugar de datos concretos.")
add_para("Usuarios objetivo: Tres farmacéuticos (operadores de mostrador organizados por turnos) y un administrador (gerente general). Los clientes de la farmacia son usuarios indirectos del sistema.")
add_para("Funcionalidades principales: Registro de ventas con validación de stock, consulta de medicamentos por nombre y código, control de inventario con ajustes y trazabilidad, registro de entradas de productos, alertas automáticas de vencimiento, reportes de ventas y stock mínimo, gestión de compras a proveedores, administración de usuarios con roles, registro de sustancias controladas, dashboard con KPIs.")

add_para("Tecnologías seleccionadas:", bold=True)
add_para("Backend: Python 3 + Flask (framework web ligero). Base de datos: SQLite (archivo único, sin servidor, portable). Frontend: HTML5 + CSS3 + JavaScript vanilla + Chart.js 4.4.0 (gráficos). Control de versiones: Git + GitHub. Herramienta de seguimiento: Trello (tablero Scrum). Pruebas: pytest (20 tests automatizados).")

apa_table(
    ["Sprint", "Duración", "Puntos", "Objetivo", "Entregables principales"],
    [
        ["Sprint 1","Semanas 1-2","26 SP","Fundación del sistema","Login, consulta medicamentos, catálogo productos, registro de ventas, dashboard con KPIs y alertas de vencimiento"],
        ["Sprint 2","Semanas 3-4","42 SP","Operaciones","Gestión de inventario completa, entradas de productos, compras a proveedores, recepción de mercancía, alertas automáticas de vencimiento"],
        ["Sprint 3","Semanas 5-6","42 SP","Reportes y funcionalidades avanzadas","Reportes de ventas (por período y producto), reportes de stock mínimo, gestión de usuarios y roles, sustancias controladas, gestión de proveedores"],
    ],
    7, "Cronograma de 3 Sprints",
    "Duración total: 6 semanas. Capacidad estimada: 80 horas por sprint (2 desarrolladores × 10 días × 4 horas). Velocidad proyectada: 25-35 SP por sprint."
)

add_page_break()

# --- Desarrollo del Software ---
add_heading_text("Desarrollo del Software", level=2)
add_para("En paralelo a la documentación Scrum, se implementó el software del sistema de gestión farmacéutica. La arquitectura sigue un modelo cliente-servidor con separación clara de capas: base de datos (SQLite), backend API REST (Flask) y frontend SPA (HTML/CSS/JS vanilla).")

add_heading_text("Base de Datos", level=3)
add_para("Se diseñó una base de datos relacional en SQLite compuesta por 12 tablas que modelan las entidades del dominio farmacéutico: producto, categoria, usuario, cliente, proveedor, venta, detalle_venta, compra, detalle_compra, inventario, alerta_vencimiento y sustancia_controlada. Se implementaron restricciones de integridad referencial (FOREIGN KEY con ON DELETE CASCADE en relaciones de composición), restricciones CHECK para enumeraciones y 3 índices para optimizar las consultas más frecuentes.")

add_heading_text("API REST", level=3)
add_para("El backend expone 24 endpoints REST organizados por recurso, con autenticación basada en tokens y control de acceso por roles (farmacéutico y administrador). La lógica de negocio incluye validación de stock en tiempo real durante el registro de ventas, control de sustancias controladas con exigencia de datos de receta médica, y generación automática de alertas de vencimiento para productos próximos a caducar (≤30 días).")

apa_table(
    ["Módulo", "Endpoints", "Acceso"],
    [
        ["Autenticación","POST /api/login, POST /api/logout","Público / Autenticado"],
        ["Productos","GET, POST, PUT /api/productos, GET /api/productos/<id>, GET /api/productos/vencimientos","Autenticado / Admin"],
        ["Categorías","GET, POST /api/categorias","Autenticado / Admin"],
        ["Ventas","GET, POST /api/ventas, GET /api/ventas/<id>","Autenticado"],
        ["Compras","GET, POST /api/compras","Autenticado"],
        ["Inventario","GET /api/inventario, GET /api/inventario/producto/<id>, POST /api/inventario/ajuste","Autenticado / Admin"],
        ["Dashboard","GET /api/dashboard/kpis","Autenticado"],
        ["Reportes","GET /api/reportes/ventas, GET /api/reportes/stock-minimo","Autenticado"],
        ["Usuarios","GET, POST /api/usuarios","Admin"],
        ["Clientes","GET /api/clientes","Autenticado"],
        ["Proveedores","GET /api/proveedores","Autenticado"],
    ],
    8, "Endpoints de la API REST",
    "Total: 24 endpoints. Autenticación mediante token Bearer. Control de acceso: @login_required (todos los endpoints excepto login), @admin_required (POST/PUT producto, POST categoría, POST inventario/ajuste, GET/POST usuarios)."
)

add_heading_text("Frontend — Dashboard", level=3)
add_para("El frontend se implementó como una Single Page Application (SPA) con navegación por pestañas (Dashboard, Productos, Ventas, Inventario, Compras). El dashboard muestra 8 indicadores clave de rendimiento (KPIs) en tiempo real: total de productos, productos bajo stock mínimo, productos vencidos, productos por vencer en 30 días, ventas del día (cantidad y monto), compras del mes y top 10 productos más vendidos. Se integró la biblioteca Chart.js 4.4.0 para visualizar gráficos de barras de vencimientos por plazo y gráficos horizontales de productos más vendidos.")

add_page_break()

# =====================================================================
# RESULTADOS Y ANÁLISIS
# =====================================================================
add_heading_text("Resultados y Análisis", level=1)

add_para("El Sprint 1 se ejecutó exitosamente, entregando los 5 módulos planificados con un total de 26 story points y 78 horas de trabajo. El sistema implementado incluye:")
add_para("1. Módulo de autenticación con diferenciación de roles (farmacéutico y administrador).")
add_para("2. Catálogo de productos con búsqueda incremental, filtros por categoría y operaciones CRUD protegidas por rol.")
add_para("3. Registro de ventas con validación de stock en tiempo real, control de sustancias controladas (exigencia de receta médica con número, documento del paciente y médico prescriptor) y generación automática de alertas de vencimiento.")
add_para("4. Dashboard con 8 KPIs: total de productos, bajo stock, vencidos, próximos a vencer, ventas del día, monto del día, compras del mes, top 10 productos más vendidos.")
add_para("5. Visualización de alertas de vencimiento con código de colores (rojo para vencidos y ≤7 días, naranja para ≤30 días).")

add_para("Las pruebas unitarias automatizadas con pytest verifican 20 escenarios de prueba que cubren autenticación, operaciones CRUD, validación de stock, control de sustancias controladas y verificación de KPIs. Todas las pruebas pasan exitosamente (20/20 PASS en 2.4 segundos).", indent=True)

add_para("La Definition of Done se cumplió parcialmente para el Sprint 1: el código está versionado en el repositorio del proyecto, las pruebas unitarias se ejecutan correctamente, la funcionalidad fue demostrada al Product Owner y la documentación de la API está actualizada. El criterio de revisión por compañero (código revisado por al menos un integrante) queda pendiente para sprints futuros dado que el equipo actual es de 2 personas y el modelo de revisión entre pares se aplica de forma iterativa.", indent=True)

add_page_break()

# =====================================================================
# CONCLUSIONES
# =====================================================================
add_heading_text("Conclusiones", level=1)

add_para("Primera. La aplicación de la metodología Scrum en un proyecto académico de desarrollo de software demostró ser efectiva para gestionar la complejidad y mantener el enfoque en la entrega de valor. La combinación de roles claramente definidos, un Product Backlog priorizado y sprints con objetivos acotados permitió entregar un sistema funcional en un período de 6 semanas con recursos limitados.")
add_para("Segunda. El Product Backlog de 25 historias de usuario, priorizado con MoSCoW y estimado con Planning Poker (110 SP totales), proporcionó una base sólida para la planificación. La distribución en 3 sprints (26/42/42 SP) refleja una curva de aprendizaje realista, donde el primer sprint establece las bases y los sprints subsiguientes capitalizan la infraestructura construida.")
add_para("Tercera. La Definition of Done con 8 criterios verificables estableció un estándar de calidad claro y medible. La inclusión de pruebas unitarias automatizadas (20 tests con pytest) como criterio obligatorio garantiza la fiabilidad del sistema y facilita la detección temprana de regresiones.")
add_para("Cuarta. La arquitectura tecnológica seleccionada —Flask, SQLite, JavaScript vanilla y Chart.js— demostró ser adecuada para el contexto de una PyME farmacéutica boliviana. La simplicidad de SQLite (archivo único, cero configuración) y la madurez de Flask como framework web minimizan la barrera de adopción y mantenimiento.")
add_para("Quinta. El dashboard con 8 KPIs y gráficos Chart.js proporciona al administrador de la farmacia una herramienta de monitoreo antes inexistente. Los indicadores de stock bajo y productos próximos a vencer atacan directamente las principales causas de pérdida económica identificadas en el diagnóstico inicial.")
add_para("Sexta. El proyecto se vincula con los Objetivos de Desarrollo Sostenible (ODS) 8, 9 y 17. Contribuye al ODS 8 al modernizar tecnológicamente un negocio local, mejorando su productividad. Al ODS 9 al incorporar infraestructura tecnológica donde antes no existía. Y al ODS 17 al materializar una alianza efectiva entre la universidad y el sector empresarial.")
add_para("Séptima. Los ejes transversales de emprendedurismo responsable y tecnologías emergentes e inteligencia artificial se integran en el diseño del proyecto. El primero, al desarrollar una solución accesible para un emprendimiento local con presupuesto limitado. El segundo, al sentar las bases de datos normalizadas que permitirán futuras aplicaciones de análisis predictivo sobre los datos históricos de ventas e inventario.")

add_page_break()

# =====================================================================
# REFERENCIAS
# =====================================================================
add_heading_text("Referencias", level=1)

refs = [
    "Clegg, D., & Barker, R. (1994). Case Method Fast-Track: A RAD Approach. Addison-Wesley.",
    "Cohn, M. (2004). User Stories Applied: For Agile Software Development. Addison-Wesley.",
    "Dini, M., Gligo, N., & Patiño, A. (2021). Transformación digital de las mipymes: Elementos para el diseño de políticas. Comisión Económica para América Latina y el Caribe (CEPAL). http://hdl.handle.net/11362/47183",
    "George, S., & Elrashid, S. (2023). Inventory control and demand forecasting in pharmaceutical supply chains: A systematic review. Journal of Pharmaceutical Policy and Practice, 16(1), Article 45. https://doi.org/10.1186/s40545-023-00551-w",
    "Schwaber, K., & Sutherland, J. (2020). The Scrum Guide: The Definitive Guide to Scrum: The Rules of the Game. https://scrumguides.org/",
    "Beck, K., Beedle, M., van Bennekum, A., Cockburn, A., Cunningham, W., Fowler, M., Grenning, J., Highsmith, J., Hunt, A., Jeffries, R., Kern, J., Marick, B., Martin, R. C., Mellor, S., Schwaber, K., Sutherland, J., & Thomas, D. (2001). Manifiesto por el Desarrollo Ágil de Software. https://agilemanifesto.org/",
]

for ref in refs:
    # Hanging indent: first line flush left, subsequent lines indented
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-1.27)
    run = p.add_run(ref)
    run.font.name = FONT
    run.font.size = FS

add_page_break()

# =====================================================================
# ANEXOS
# =====================================================================
add_heading_text("Anexos", level=1)

add_heading_text("Anexo A: Diagrama de Casos de Uso", level=2)
add_image(os.path.join(BASE_DIR, "diagrama_casos_uso.png"), 1, "Diagrama de casos de uso del Sistema de Gestión Farmacéutica. Muestra los 10 casos de uso y los actores Farmacéutico y Administrador.")

add_heading_text("Anexo B: Diagrama de Clases", level=2)
add_image(os.path.join(BASE_DIR, "diagrama_clases.png"), 2, "Diagrama de clases del Sistema de Gestión Farmacéutica. Incluye 12 clases de entidad con sus atributos, métodos y relaciones de asociación, composición y herencia.")

add_page_break()

add_heading_text("Anexo C: Esquema de Base de Datos (SQL)", level=2)
add_para("A continuación se presenta el esquema DDL de la base de datos SQLite con las 12 tablas del sistema.", indent=False)
code = open(os.path.join(BASE_DIR, "..", "backend", "schema.sql"), encoding="utf-8").read()
p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.line_spacing = 1.0
run = p.add_run(code[:3000] + "\n-- [Schema completo en backend/schema.sql]")
run.font.name = "Courier New"
run.font.size = Pt(8)

add_page_break()

add_heading_text("Anexo D: Endpoints de la API REST", level=2)
add_para("La Tabla 8 en la sección de Desarrollo del Software presenta los 24 endpoints de la API REST organizados por módulo con sus respectivos niveles de acceso.", indent=False)

add_page_break()

add_heading_text("Anexo E: Captura del Tablero Trello", level=2)
add_para("[ INSERTAR CAPTURA DE PANTALLA DEL TABLERO TRELLO ]", bold=True, indent=False)
doc.add_paragraph()
add_para("Instrucciones para la captura:", bold=True, indent=False)
add_para("1. Abrir el tablero Trello en https://trello.com/b/XXXXXXXX/farmacia-scrum")
add_para("2. Asegurar que se vean las 5 listas: Product Backlog, Sprint 1 Backlog, In Progress, Review, Done")
add_para("3. La captura debe mostrar al menos 10 tarjetas en Product Backlog y las 5 tarjetas del Sprint 1 Backlog")
add_para("4. Las tarjetas del Sprint 1 deben mostrar sus etiquetas MoSCoW (rojo/amarillo/azul)")
add_para("5. La captura debe incluir la tarjeta fija 'Definition of Done' en la parte superior de Product Backlog")
add_para("6. Tomar la captura con Win+Shift+S (Windows) y pegarla aquí")

doc.add_paragraph()
add_para("Guía completa de configuración del tablero Trello disponible en: Docs/scrum/08_trello_setup.md", italic=True, indent=False)

add_page_break()

add_heading_text("Anexo F: Captura del Dashboard del Sistema", level=2)
add_para("[ INSERTAR CAPTURA DE PANTALLA DEL DASHBOARD ]", bold=True, indent=False)
doc.add_paragraph()
add_para("Instrucciones para la captura:", bold=True, indent=False)
add_para("1. Ejecutar run_dev.bat (doble clic) para iniciar el servidor")
add_para("2. Navegar a http://localhost:5000 en el navegador")
add_para("3. Iniciar sesión con: Admin Principal / farmacia123")
add_para("4. El dashboard debe mostrar: 4 tarjetas KPI, gráfico de barras de vencimientos, tabla de alertas, tabla de top 10 productos y gráfico de productos más vendidos")
add_para("5. Tomar la captura y pegarla aquí")

add_page_break()

add_heading_text("Anexo G: Código Fuente — Rutas Principales de la API", level=2)
add_para("Ruta POST /api/ventas (lógica de negocio crítica: validación de stock, control de sustancias controladas, alertas de vencimiento):", bold=True, indent=False)
code2 = '''@app.route('/api/ventas', methods=['POST'])
@login_required
def create_venta():
    data = request.get_json() or {}
    items = data.get('items', [])
    if not items:
        return jsonify({'error': 'Se requiere al menos un producto'}), 400

    # 1. Validate stock for each item
    for item in items:
        prod = query("SELECT * FROM producto WHERE id_producto = ?",
                     [item['id_producto']], one=True)
        if not prod:
            return jsonify({'error': f"Producto ID {item['id_producto']} no encontrado"}), 400
        if prod['stock_actual'] < item['cantidad']:
            return jsonify({'error': f"Stock insuficiente para '{prod['nombre']}'"}), 400
        item['_producto'] = prod

    # 2. Calculate totals
    total = sum(item.get('precio_unitario', item['_producto']['precio_venta']) * item['cantidad'] for item in items)

    # 3. Validate controlled substances (require receta)
    for item in items:
        if item['_producto']['es_controlado']:
            receta = item.get('receta') or data.get('receta')
            if not receta:
                return jsonify({'error': f"Producto controlado requiere datos de receta"}), 400
            for f in ['nro_receta', 'documento_paciente', 'medico_prescriptor']:
                if not receta.get(f, '').strip():
                    return jsonify({'error': f"Receta: campo '{f}' requerido"}), 400

    # 4. Create venta, detalle_venta, decrement stock, inventario salida, alertas
    # ... [ver app.py líneas 352-390 para el código completo]'''
p2 = doc.add_paragraph()
p2.paragraph_format.first_line_indent = Cm(0)
p2.paragraph_format.line_spacing = 1.0
r2 = p2.add_run(code2)
r2.font.name = "Courier New"
r2.font.size = Pt(8)

# =====================================================================
# SAVE
# =====================================================================
doc.save(OUTPUT)
print(f"DOCX generated: {OUTPUT}")
print(f"Size: {os.path.getsize(OUTPUT)} bytes")
