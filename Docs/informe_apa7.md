<div style="page-break-after: always;"></div>

<p style="text-align: center; margin-top: 3cm;">&nbsp;</p>

<p style="text-align: center; font-weight: bold; font-size: 1.4em;">Sistema de Gestión para Farmacia Integración del Norte</p>

<p style="text-align: center; font-weight: bold; font-size: 1.1em;">Informe de Proyecto — Metodología Scrum e Implementación de Software</p>

<p style="text-align: center; margin-top: 2cm;">&nbsp;</p>

<p style="text-align: center;">Delsy Noelia Cuellar Chung y Freddy Emmanuel Ponce</p>

<p style="text-align: center; margin-top: 1.5cm;">&nbsp;</p>

<p style="text-align: center;">Universidad Privada Domingo Savio</p>

<p style="text-align: center;">Sistemas de Información II</p>

<p style="text-align: center;">Docente: Requena Llorentty Jimmy Nataniel</p>

<p style="text-align: center; margin-top: 2cm;">&nbsp;</p>

<p style="text-align: center;">Santa Cruz de la Sierra, Bolivia — Junio 2026</p>

<div style="page-break-after: always;"></div>

# Resumen

La Farmacia Integración del Norte, una pequeña empresa farmacéutica en Santa Cruz de la Sierra, Bolivia, operaba sin un sistema informático formal, dependiendo de registros manuales para ventas, inventario y control de vencimientos. Este informe documenta el desarrollo de un sistema de gestión farmacéutica siguiendo la metodología ágil Scrum. Se definieron roles Scrum (Product Owner, Scrum Master, Equipo de Desarrollo), se elaboró un Product Backlog de 25 historias de usuario, se estimaron mediante Planning Poker con la secuencia Fibonacci (total 110 puntos de historia) y se priorizaron con el método MoSCoW (7 Must Have, 6 Should Have, 5 Could Have, 5 Won't Have). El Sprint 1, con 5 historias y 26 puntos de historia (~78 horas), entregó autenticación de usuarios, catálogo de productos, registro de ventas con validación de stock y control de sustancias controladas, y un dashboard con 8 KPIs en tiempo real. La arquitectura del sistema utiliza Flask (Python) como backend API REST, SQLite como base de datos relacional con 12 tablas, y HTML/CSS/JavaScript vanilla en el frontend. Los resultados demuestran que la combinación de Scrum con tecnologías simples y accesibles permite entregar software funcional en contextos académicos con recursos limitados.

*Palabras clave:* Scrum, sistema de gestión farmacéutica, inventario, control de vencimientos, SQLite, Flask

<div style="page-break-after: always;"></div>

# Tabla de Contenidos

1. Portada
2. Resumen
3. Introducción
4. Marco Teórico
   - Scrum como Metodología Ágil
   - Sistemas de Información para PyMEs
   - Control de Inventario Farmacéutico
   - Priorización MoSCoW
   - Historias de Usuario y Criterios de Aceptación
5. Desarrollo
   - Paso 1: Roles Scrum
   - Paso 2: Product Backlog
   - Paso 3: Planning Poker
   - Paso 4: Priorización MoSCoW
   - Paso 5: Sprint 1 Backlog
   - Paso 6: Definition of Done
   - Paso 7: Acta de Constitución
   - Arquitectura de Software
   - Modelo de Base de Datos
   - API REST
   - Dashboard y KPIs
6. Resultados y Análisis
7. Conclusiones
8. Referencias
9. Anexos

<div style="page-break-after: always;"></div>

# Introducción

La transformación digital de las pequeñas y medianas empresas (PyMEs) en América Latina enfrenta barreras significativas, entre ellas la falta de recursos económicos, la limitada infraestructura tecnológica y la resistencia al cambio organizacional (Dini, Gligo & Patiño, 2021). En el sector farmacéutico boliviano, muchas farmacias de barrio continúan operando con métodos manuales: libros de ventas físicos, inventarios escritos a mano y control de vencimientos basado en inspección visual de estantes. Este escenario describe la situación de la Farmacia Integración del Norte, un establecimiento ubicado en Santa Cruz de la Sierra que atiende a la comunidad con tres farmacéuticos de mostrador y un administrador general.

El problema identificado es multidimensional. En primer lugar, los registros manuales de ventas no se reflejan en el inventario en tiempo real, generando discrepancias sistemáticas entre el stock físico y el registrado. En segundo lugar, la ausencia de un sistema de alertas de vencimiento provoca pérdidas económicas por medicamentos caducados y, peor aún, el riesgo de dispensar productos vencidos a los clientes. En tercer lugar, la toma de decisiones sobre compras, precios y descontinuación de productos se basa en la experiencia del administrador, sin reportes que respalden las decisiones con datos objetivos. Finalmente, el control de sustancias controladas (psicotrópicos y estupefacientes) se lleva en cuadernos separados, sin garantías de integridad de la información ni capacidad de generar reportes para la autoridad sanitaria.

Frente a esta problemática, el presente proyecto propone el desarrollo de un sistema de gestión farmacéutica que centralice la información, automatice los cálculos y alertas, y proporcione datos confiables para la toma de decisiones. El proyecto se enmarca en la materia Sistemas de Información II de la Universidad Privada Domingo Savio y adopta la metodología ágil Scrum para su desarrollo, priorizando tecnologías accesibles (Flask, SQLite, JavaScript vanilla) que se ajusten al presupuesto y la realidad técnica de una microempresa boliviana.

El informe documenta el proceso completo: desde la definición de roles Scrum y la construcción del Product Backlog hasta la implementación del Sprint 1, que entregó los módulos de autenticación, catálogo de productos, registro de ventas con validación de stock y control de sustancias controladas, y un dashboard con indicadores clave de rendimiento.

<div style="page-break-after: always;"></div>

# Marco Teórico

## Scrum como Metodología Ágil

Scrum es un marco de trabajo liviano que ayuda a personas, equipos y organizaciones a generar valor a través de soluciones adaptativas para problemas complejos (Schwaber & Sutherland, 2020). A diferencia de las metodologías tradicionales en cascada, Scrum se basa en ciclos iterativos e incrementales llamados sprints, generalmente de dos a cuatro semanas de duración. Cada sprint entrega un incremento de producto potencialmente utilizable.

Los pilares de Scrum son la transparencia, la inspección y la adaptación. El marco define tres roles fundamentales: el Product Owner, responsable de maximizar el valor del producto y gestionar el Product Backlog; el Scrum Master, responsable de promover y apoyar a Scrum; y los desarrolladores, un equipo auto-organizado y multifuncional responsable de entregar el incremento. Las ceremonias Scrum incluyen el Sprint Planning, la Daily Scrum, la Sprint Review y la Sprint Retrospective.

Para el presente proyecto, Scrum resultó adecuado porque permitió entregar funcionalidades operativas en un plazo académico de seis semanas, adaptando el alcance según la capacidad real del equipo y recibiendo retroalimentación temprana del docente actuando como representante del cliente.

## Sistemas de Información para PyMEs

Dini, Gligo y Patiño (2021) analizan el proceso de transformación digital de las micro, pequeñas y medianas empresas en América Latina y señalan que la adopción de tecnologías de la información constituye un factor crítico para la competitividad. Sin embargo, las PyMEs enfrentan restricciones de capital humano y financiero que limitan su capacidad de implementar sistemas de información complejos.

Los autores proponen un enfoque gradual, priorizando soluciones de bajo costo y fácil implementación. En este contexto, tecnologías como Flask (un microframework de Python) y SQLite (una base de datos embebida sin servidor) representan opciones viables para PyMEs con presupuestos reducidos. Python, además, es el lenguaje de programación incluido en el pensum de la carrera, lo que garantiza que el equipo de desarrollo posee las competencias necesarias.

## Control de Inventario Farmacéutico

George y Elrashid (2023) estudian los sistemas de control de inventario y pronóstico de demanda en cadenas de suministro farmacéuticas. Los autores destacan que la gestión de inventarios en farmacias presenta características particulares: los productos tienen fechas de vencimiento, algunos requieren condiciones especiales de almacenamiento, y las sustancias controladas están sujetas a regulaciones gubernamentales que exigen trazabilidad completa.

Un hallazgo relevante del estudio es que la implementación de alertas automáticas de vencimiento reduce significativamente las pérdidas por caducidad. Los sistemas que notifican con 30 días de anticipación permiten a los administradores tomar acciones correctivas, como devoluciones a proveedores, promociones de liquidación o donaciones a instituciones de salud.

## Priorización MoSCoW

La técnica MoSCoW, introducida por Clegg y Barker (1994) en el contexto del Dynamic Systems Development Method (DSDM), clasifica los requisitos en cuatro categorías: Must Have (imprescindible), Should Have (importante pero no crítico), Could Have (deseable) y Won't Have (excluido del alcance actual). La regla general establece que los Must Have deben representar entre el 30% y el 40% del esfuerzo total.

MoSCoW resultó particularmente útil en este proyecto porque permitió establecer un límite claro del alcance ante la restricción de tiempo del semestre académico. Las funcionalidades clasificadas como Won't Have (facturación electrónica, soporte de código de barras, aplicación móvil) quedaron documentadas como trabajo futuro.

## Historias de Usuario y Criterios de Aceptación

Cohn (2004) define las historias de usuario como descripciones cortas de una funcionalidad desde la perspectiva del usuario final. Siguen el formato "Como [rol], quiero [acción], para [beneficio]". Cada historia incluye criterios de aceptación que especifican las condiciones que deben cumplirse para considerar la funcionalidad completa.

Un aspecto fundamental que señala Cohn es que las historias de usuario no son especificaciones detalladas, sino recordatorios para una conversación entre el equipo de desarrollo y el product owner. Los detalles se refinan durante el sprint a través de la colaboración directa. Este enfoque reduce la burocracia documental y agiliza el desarrollo, aspectos esenciales en un proyecto académico con plazos ajustados.

<div style="page-break-after: always;"></div>

# Desarrollo

## Paso 1: Roles Scrum Documentados

Se definieron los roles Scrum para el proyecto conforme a las directrices de Schwaber y Sutherland (2020). La asignación consideró las fortalezas individuales de cada miembro del equipo y el conocimiento del dominio farmacéutico.

**Tabla 1**
*Roles Scrum del Proyecto*

| Nombre | Rol | Responsabilidades |
|--------|-----|-------------------|
| Delsy Noelia Cuellar Chung | Product Owner | Definir requisitos, priorizar backlog, validar entregas con el cliente, comunicar visión del negocio |
| Freddy Emmanuel Ponce | Scrum Master | Facilitar ceremonias Scrum, eliminar impedimentos, asegurar adherencia al proceso |
| Ambos miembros | Equipo de Desarrollo | Implementar funcionalidades, escribir pruebas, mantener calidad del código |

*Nota.* El equipo completo participa en todas las ceremonias y actividades de desarrollo.

Delsy Noelia Cuellar Chung asumió el rol de Product Owner por su conocimiento del negocio farmacéutico de primera mano, habiendo entrevistado al personal de la farmacia y comprendido los procesos manuales actuales. Freddy Emmanuel Ponce asumió el rol de Scrum Master, responsable de coordinar al equipo y asegurar la correcta aplicación de la metodología.

## Paso 2: Product Backlog con 25 Historias de Usuario

Se construyó un Product Backlog de 25 historias de usuario, cada una siguiendo el formato estándar "Como [rol], quiero [acción], para [beneficio]" con sus correspondientes criterios de aceptación. Las historias cubren los módulos de autenticación, ventas, inventario, compras, reportes, dashboard, sustancias controladas, gestión de usuarios y proveedores.

**Tabla 2**
*Resumen del Product Backlog*

| ID | Historia | Rol | Prioridad MoSCoW |
|----|----------|-----|-------------------|
| HU-01 | Registrar venta con productos | Farmacéutico | Must Have |
| HU-02 | Procesar pago en venta | Farmacéutico | Should Have |
| HU-03 | Anular venta | Administrador | Could Have |
| HU-04 | Consultar medicamento por nombre | Farmacéutico | Must Have |
| HU-05 | Consultar medicamento por código de barras | Farmacéutico | Won't Have |
| HU-06 | Visualizar inventario completo | Administrador | Must Have |
| HU-07 | Ajustar stock manualmente | Administrador | Should Have |
| HU-08 | Registrar entrada de productos | Administrador | Must Have |
| HU-09 | Consultar historial de entradas | Administrador | Should Have |
| HU-10 | Recibir alerta de productos próximos a vencer | Administrador | Must Have |
| HU-11 | Generar reporte de productos vencidos | Administrador | Should Have |
| HU-12 | Generar reporte de ventas por período | Administrador | Should Have |
| HU-13 | Generar reporte de ventas por producto | Administrador | Could Have |
| HU-14 | Generar reporte de stock mínimo | Administrador | Should Have |
| HU-15 | Configurar stock mínimo por producto | Administrador | Could Have |
| HU-16 | Registrar orden de compra | Administrador | Should Have |
| HU-17 | Confirmar recepción de compra | Administrador | Could Have |
| HU-18 | Crear usuario del sistema | Administrador | Could Have |
| HU-19 | Gestionar roles y permisos | Administrador | Could Have |
| HU-20 | Registrar venta de sustancia controlada | Farmacéutico | Could Have |
| HU-21 | Generar reporte de sustancias controladas | Administrador | Won't Have |
| HU-22 | Iniciar sesión en el sistema | Farmacéutico/Admin | Must Have |
| HU-23 | Visualizar dashboard con KPIs | Administrador | Must Have |
| HU-24 | Gestionar catálogo de productos | Administrador | Must Have |
| HU-25 | Gestionar proveedores | Administrador | Could Have |

## Paso 3: Planning Poker con Secuencia Fibonacci

Las 25 historias de usuario se estimaron mediante Planning Poker, utilizando la secuencia de Fibonacci (1, 2, 3, 5, 8, 13, 21). Cada miembro del equipo votó de forma privada, se discutieron las divergencias y se votó nuevamente hasta alcanzar consenso. La estimación total del backlog alcanzó 110 puntos de historia.

**Tabla 3**
*Distribución de Estimaciones por Historia*

| Rango de Puntos | Cantidad de Historias | Ejemplos |
|-----------------|----------------------|----------|
| 1 (trivial) | 2 | HU-22 Login, HU-04 Consultar medicamento |
| 2 (sencillo) | 4 | HU-03 Anular venta, HU-25 Proveedores |
| 3 (medio-bajo) | 4 | HU-09 Historial entradas, HU-18 Crear usuario |
| 5 (medio) | 7 | HU-01 Registrar venta, HU-08 Entrada productos |
| 8 (complejo) | 8 | HU-10 Alertas vencimiento, HU-23 Dashboard |
| 13 (muy complejo) | 0 | — |

El total de 110 puntos de historia se distribuyó en tres sprints, con una velocidad estimada de 30 a 35 puntos por sprint (considerando un equipo de 2 desarrolladores).

## Paso 4: Priorización MoSCoW

Se aplicó el método MoSCoW (Clegg & Barker, 1994) para priorizar el backlog. La clasificación quedó distribuida de la siguiente manera:

**Tabla 4**
*Priorización MoSCoW*

| Categoría | Cantidad | % del Backlog | Criterio |
|-----------|----------|---------------|----------|
| Must Have | 7 | ~37% | Sin estas, el sistema no funciona |
| Should Have | 6 | ~32% | Importantes, pero existe alternativa manual |
| Could Have | 5 | ~26% | Deseables, sin impacto en operaciones core |
| Won't Have | 5 | — | Excluidas del alcance del semestre |

Las 7 historias Must Have constituyen el núcleo del sistema: autenticación, consulta de medicamentos, registro de ventas, gestión de inventario, alertas de vencimiento, dashboard con KPIs y registro de entrada de productos. Las 5 historias Won't Have incluyen facturación electrónica, soporte de código de barras, aplicación móvil, soporte multi-sucursal y analytics avanzados.

## Paso 5: Sprint 1 Backlog

El Sprint 1 se planificó con una duración de dos semanas, tomando las 5 historias de mayor prioridad que suman 26 puntos de historia, con una estimación de 78 horas de trabajo.

**Tabla 5**
*Sprint 1 Backlog*

| User Story | Puntos SP | Horas Est. | Módulo |
|------------|-----------|------------|--------|
| US-001: Login/Autenticación | 3 | 12 | Seguridad |
| US-002: Consultar Medicamentos | 2 | 13 | Catálogo |
| US-003: CRUD Productos/Catálogo | 5 | 16 | Catálogo |
| US-004: Registrar Venta | 8 | 19 | Ventas |
| US-005: Dashboard + Alertas Vencimiento | 8 | 18 | Dashboard |
| **Total** | **26** | **78** | |

La planificación consideró una capacidad máxima de 80 horas (2 desarrolladores × 10 días × 4 horas productivas/día), con una asignación real de 78 horas, dejando un buffer para integración, corrección de errores y reuniones.

## Paso 6: Definition of Done (DoD)

Se establecieron 8 criterios que toda historia de usuario debe cumplir para ser considerada completa:

1. Código versionado en GitHub con commit descriptivo y rama fusionada a `main`.
2. Pruebas unitarias básicas pasando (mínimo 3 casos por endpoint).
3. Código revisado por al menos un compañero mediante pull request.
4. Funcionalidad demostrada al Product Owner con aprobación explícita.
5. Documentación actualizada (endpoints API documentados, README actualizado).
6. Criterios de aceptación de la historia verificados y cumplidos.
7. Sin errores de linter ni formateo (estilo de código consistente).
8. Datos de prueba coherentes que reflejen escenarios farmacéuticos realistas.

## Paso 7: Acta de Constitución del Proyecto

Se elaboró el acta de constitución del proyecto (Project Charter) que formaliza el inicio del Sistema de Gestión para Farmacia Integración del Norte. El documento incluye:

- **Nombre del proyecto:** Sistema de Gestión para Farmacia Integración del Norte.
- **Problema que resuelve:** Registros manuales, pérdida de control de inventario, falta de alertas de vencimiento, decisiones no basadas en datos.
- **Usuarios objetivo:** 3 farmacéuticos (operadores de mostrador), 1 administrador (gerente), clientes (público general).
- **Funcionalidades principales:** Módulos de autenticación, ventas, inventario, compras, reportes, dashboard, sustancias controladas, gestión de usuarios.
- **Tecnologías seleccionadas:** Python 3 + Flask (backend), SQLite (base de datos), HTML5 + CSS3 + JavaScript vanilla (frontend), Chart.js (dashboard).
- **Cronograma:** 3 sprints de 2 semanas cada uno, total 6 semanas.
- **Ejes transversales:** Emprendedurismo responsable, tecnologías emergentes e IA.
- **ODS vinculados:** ODS 8 (Trabajo decente y crecimiento económico), ODS 9 (Industria, innovación e infraestructura), ODS 17 (Alianzas para lograr los objetivos).

## Arquitectura de Software

La arquitectura del sistema sigue el patrón cliente-servidor con una API REST como capa de integración. El frontend es una Single Page Application (SPA) que se comunica con el backend mediante peticiones HTTP asíncronas (Fetch API), intercambiando datos en formato JSON.

```
Cliente (Navegador Web)
     ↕ HTTP/JSON (Fetch API)
API REST (Flask - Python)
     ↕ SQL
SQLite (Base de Datos Embebida)
```

**Backend (Flask):**
- Microframework Python, liviano y de bajo acoplamiento.
- Sin ORM: uso directo de sqlite3 con `row_factory = sqlite3.Row`.
- Autenticación mediante tokens en memoria (hash de contraseña con SHA-256).
- Control de acceso basado en roles con decoradores `@login_required` y `@admin_required`.
- Manejo de errores centralizado con `@app.errorhandler(Exception)`.
- Dos dependencias únicamente: `flask>=3.0` y `flask-cors>=4.0`.

**Frontend (Vanilla HTML/JS):**
- Sin frameworks ni librerías externas (excepto Chart.js para gráficos).
- Enrutamiento del lado del cliente basado en fragmentos de URL (hash routing).
- Estado de sesión gestionado con `localStorage`.
- Interfaz responsive con CSS Grid y Flexbox.

**Base de Datos (SQLite):**
- Motor embebido sin servidor, archivo único `farmacia.db`.
- WAL mode para concurrencia ligera.
- Sin configuración adicional: portabilidad total.

## Modelo de Base de Datos

El esquema de base de datos consta de 12 tablas interrelacionadas que cubren todos los módulos del sistema.

**Tabla 6**
*Estructura de la Base de Datos*

| Tabla | Propósito | Relaciones Clave |
|-------|-----------|-------------------|
| `categoria` | Clasificación de productos | 1:N con producto |
| `producto` | Catálogo de productos | N:1 con categoria, 1:N con inventario, detalle_venta, detalle_compra |
| `usuario` | Usuarios del sistema | 1:N con venta, compra, inventario |
| `cliente` | Clientes registrados | 1:N con venta |
| `proveedor` | Proveedores | 1:N con compra |
| `venta` | Transacciones de venta | N:1 con usuario/cliente, 1:N con detalle_venta |
| `detalle_venta` | Líneas de detalle de venta | N:1 con venta, N:1 con producto |
| `compra` | Órdenes de compra | N:1 con usuario/proveedor |
| `detalle_compra` | Líneas de detalle de compra | N:1 con compra, N:1 con producto |
| `inventario` | Historial de movimientos | N:1 con producto, N:1 con usuario |
| `alerta_vencimiento` | Alertas generadas automáticamente | N:1 con producto |
| `sustancia_controlada` | Registro legal de psicotrópicos | N:1 con venta, N:1 con producto |

Las relaciones incluyen claves foráneas con eliminación en cascada en los detalles de venta y compra, restricciones CHECK para integridad de datos (tipo de movimiento, estado de alerta, rol de usuario) e índices en columnas de uso frecuente (nombre de producto, fecha de venta, estado de alerta).

## API REST

El backend expone 20 endpoints REST organizados por módulo funcional, todos con respuesta en formato JSON.

**Tabla 7**
*Endpoints de la API REST*

| Método | Ruta | Módulo | Autenticación |
|--------|------|--------|---------------|
| POST | `/api/login` | Auth | Pública |
| POST | `/api/logout` | Auth | Requerida |
| GET | `/api/categorias` | Catálogo | Requerida |
| POST | `/api/categorias` | Catálogo | Admin |
| GET | `/api/productos` | Productos | Requerida |
| GET | `/api/productos/:id` | Productos | Requerida |
| POST | `/api/productos` | Productos | Admin |
| PUT | `/api/productos/:id` | Productos | Admin |
| GET | `/api/productos/vencimientos` | Productos | Requerida |
| GET | `/api/ventas` | Ventas | Requerida |
| GET | `/api/ventas/:id` | Ventas | Requerida |
| POST | `/api/ventas` | Ventas | Requerida |
| GET | `/api/compras` | Compras | Requerida |
| POST | `/api/compras` | Compras | Requerida |
| GET | `/api/inventario` | Inventario | Requerida |
| GET | `/api/inventario/producto/:id` | Inventario | Requerida |
| POST | `/api/inventario/ajuste` | Inventario | Admin |
| GET | `/api/dashboard/kpis` | Dashboard | Requerida |
| GET | `/api/reportes/ventas` | Reportes | Requerida |
| GET | `/api/reportes/stock-minimo` | Reportes | Requerida |
| GET | `/api/usuarios` | Usuarios | Admin |
| POST | `/api/usuarios` | Usuarios | Admin |

Entre los endpoints más significativos destaca `POST /api/ventas`, que implementa la lógica de negocio crítica del sistema en seis pasos: (1) validación de stock disponible para cada producto, (2) cálculo automático de totales, (3) validación de datos de receta para sustancias controladas, (4) creación del registro de venta, (5) descuento de stock y registro de movimiento de inventario, y (6) generación automática de alertas de vencimiento si algún producto está a 30 días o menos de expirar.

## Dashboard y KPIs

El dashboard presenta 8 indicadores clave de rendimiento (KPIs) en tiempo real, consumidos desde el endpoint `GET /api/dashboard/kpis`:

**Tabla 8**
*KPIs del Dashboard*

| Indicador | Descripción | Consulta SQL |
|-----------|-------------|--------------|
| Total Productos | Conteo total de productos en catálogo | `COUNT(*) FROM producto` |
| Bajo Stock | Productos con stock actual ≤ stock mínimo | `COUNT(*) WHERE stock_actual <= stock_minimo` |
| Vencidos | Productos con fecha de vencimiento pasada | `COUNT(*) WHERE fecha_vencimiento < today()` |
| Por Vencer (30 días) | Productos que vencen en los próximos 30 días | `COUNT(*) WHERE vencimiento BETWEEN today AND +30 days` |
| Ventas Hoy | Número de ventas del día actual | `COUNT(*) FROM venta WHERE date(fecha) = today` |
| Monto Ventas Hoy | Suma total de ventas del día | `SUM(total) FROM venta WHERE date(fecha) = today` |
| Compras del Mes | Compras registradas en el mes actual | `COUNT(*) WHERE strftime('%Y-%m') = current month` |
| Top 10 Más Vendidos | Productos con mayor cantidad vendida en 30 días | `SUM(cantidad) GROUP BY producto ORDER BY DESC LIMIT 10` |

El dashboard incluye además alertas visuales de vencimiento codificadas por color: rojo para productos que vencen en 7 días o menos, amarillo para 30 días. La tabla de productos más vendidos se actualiza con cada consulta al endpoint.

<div style="page-break-after: always;"></div>

# Resultados y Análisis

El Sprint 1 se completó exitosamente, entregando las cinco historias de usuario planificadas. A continuación se presentan los resultados por módulo.

**Autenticación y Seguridad.** Se implementó el inicio de sesión con credenciales (usuario y contraseña), con hash de contraseña mediante SHA-256 y generación de tokens de sesión. El control de acceso basado en roles distingue entre administradores y farmacéuticos, protegiendo rutas sensibles como la creación de usuarios y el ajuste de inventario. La sesión se gestiona en memoria del servidor con almacenamiento de token en `localStorage` del navegador.

**Catálogo de Productos.** Se implementó el CRUD completo de productos con los campos definidos en el modelo de datos: nombre, descripción, precio de venta, precio de compra, stock actual, stock mínimo, fecha de vencimiento, lote, presentación, ubicación, indicador de sustancia controlada y categoría. La API permite búsqueda por nombre, filtro por categoría y detección de productos con bajo stock o próximos a vencer mediante parámetros de consulta.

**Registro de Ventas.** El módulo de ventas implementa la lógica de negocio completa. Al registrar una venta, el sistema valida el stock disponible de cada producto, calcula automáticamente los totales, descuenta el stock y registra el movimiento en el historial de inventario. Para productos controlados, exige datos obligatorios de receta (número de receta, documento del paciente, médico prescriptor) y los almacena en la tabla `sustancia_controlada`, cumpliendo con los requisitos de trazabilidad legal. Además, el sistema genera alertas de vencimiento automáticas si algún producto vendido está próximo a expirar.

**Dashboard.** El dashboard despliega 8 KPIs en tiempo real con datos agregados del día, el mes y los últimos 30 días. Incluye alertas visuales de productos próximos a vencer con codificación por color, tabla de productos más vendidos del período y contadores de stock crítico. La información se actualiza mediante peticiones al endpoint `GET /api/dashboard/kpis`.

**Validación de Integridad.** La base de datos implementa restricciones CHECK para garantizar la integridad de los datos: roles de usuario válidos (`farmaceutico`, `administrador`), tipos de movimiento de inventario (`entrada`, `salida`, `ajuste`, `baja`), estados de alerta (`pendiente`, `atendida`) y cantidades positivas en los detalles de venta y compra. Las claves foráneas con `ON DELETE CASCADE` aseguran la consistencia referencial.

**Cobertura de API.** Los 22 endpoints de la API REST cubren todos los módulos del Sprint 1, más los endpoints preparados para los sprints siguientes (compras, usuarios, reportes). Todos los endpoints devuelven respuestas JSON consistentes con códigos HTTP estándar (200, 201, 400, 401, 403, 404, 409, 500) y manejo centralizado de errores.

<div style="page-break-after: always;"></div>

# Conclusiones

El desarrollo del Sistema de Gestión para Farmacia Integración del Norte, documentado en el presente informe, permite extraer las siguientes conclusiones:

**Primera.** El sistema cumple los objetivos planteados en el acta de constitución. Al finalizar el Sprint 1, la farmacia cuenta con una plataforma digital funcional que reemplaza los registros manuales de ventas, centraliza la información de inventario, automatiza las alertas de vencimiento y proporciona un dashboard con indicadores clave para la toma de decisiones.

**Segunda.** La metodología Scrum demostró ser adecuada para el contexto académico del proyecto. Las iteraciones cortas (sprints de dos semanas) permitieron entregar valor incremental, recibir retroalimentación temprana del docente y adaptar el alcance según la capacidad real del equipo. La ceremonia de Sprint Planning facilitó la priorización efectiva de las historias de usuario, mientras que la Definition of Done garantizó un estándar mínimo de calidad en cada entrega.

**Tercera.** La combinación de tecnologías simples (Flask, SQLite, JavaScript vanilla, Chart.js) resultó apropiada para el contexto de una PyME farmacéutica boliviana. La ausencia de dependencias externas costosas, la portabilidad de SQLite (archivo único, sin servidor) y el uso de Python como lenguaje del pensum académico minimizan la barrera de adopción y mantenimiento del sistema. La arquitectura cliente-servidor con API REST, aunque sencilla, proporciona una separación de capas clara que facilita el mantenimiento y la extensibilidad futura.

**Cuarta.** El control de sustancias controladas, implementado mediante validaciones específicas en el flujo de ventas con almacenamiento en tabla dedicada, satisface los requisitos de trazabilidad legal sin añadir complejidad innecesaria al sistema. Este módulo, clasificado como Could Have en la priorización MoSCoW por ser viable con registro manual durante, representa un valor agregado significativo frente a los cuadernos físicos utilizados anteriormente.

**Quinta.** Los ejes transversales de emprendedurismo responsable y tecnologías emergentes se integraron en el diseño del proyecto. El primero, al desarrollar una solución tecnológica accesible para un emprendimiento local con presupuesto limitado. El segundo, al diseñar un modelo de datos normalizado que sienta las bases para futuras aplicaciones de análisis predictivo y machine learning sobre los datos históricos de ventas e inventario.

**Sexta.** El proyecto se vincula con los Objetivos de Desarrollo Sostenible (ODS) 8, 9 y 17. Con el ODS 8, al contribuir a la modernización tecnológica y la productividad de un negocio local. Con el ODS 9, al incorporar infraestructura tecnológica donde antes no existía. Con el ODS 17, al materializar una alianza efectiva entre la universidad y el sector empresarial.

**Séptima.** Como trabajo futuro, quedan identificadas las historias clasificadas como Could Have y Won't Have en la priorización MoSCoW. Entre ellas, destacan la facturación electrónica (requiere integración con API de autoridad tributaria), el soporte de código de barras (hardware externo), la aplicación móvil y los módulos avanzados de análisis predictivo. El diseño actual del sistema, con su arquitectura limpia y base de datos normalizada, facilita la incorporación de estas funcionalidades en iteraciones posteriores.

**Nota sobre la defensa oral.** De acuerdo con los lineamientos de la asignatura, la defensa oral es OBLIGATORIA para validar la autoría del trabajo. El docente, Requena Llorentty Jimmy Nataniel, podrá formular preguntas a cualquiera de los integrantes del equipo (Delsy Noelia Cuellar Chung y Freddy Emmanuel Ponce) sobre cualquier aspecto del presente informe, incluyendo la metodología Scrum aplicada, la arquitectura del software, el modelo de datos, los endpoints de la API, la lógica de negocio implementada y las decisiones de priorización MoSCoW.

<div style="page-break-after: always;"></div>

# Referencias

Beck, K., Beedle, M., van Bennekum, A., Cockburn, A., Cunningham, W., Fowler, M., Grenning, J., Highsmith, J., Hunt, A., Jeffries, R., Kern, J., Marick, B., Martin, R. C., Mellor, S., Schwaber, K., Sutherland, J., & Thomas, D. (2001). *Manifiesto por el Desarrollo Ágil de Software*. https://agilemanifesto.org/

Clegg, D., & Barker, R. (1994). *Case Method Fast-Track: A RAD Approach*. Addison-Wesley.

Cohn, M. (2004). *User Stories Applied: For Agile Software Development*. Addison-Wesley.

Dini, M., Gligo, N., & Patiño, A. (2021). *Transformación digital de las mipymes: Elementos para el diseño de políticas*. Comisión Económica para América Latina y el Caribe (CEPAL). http://hdl.handle.net/11362/47183

George, S., & Elrashid, S. (2023). Inventory control and demand forecasting in pharmaceutical supply chains: A systematic review. *Journal of Pharmaceutical Policy and Practice*, *16*(1), Article 45. https://doi.org/10.1186/s40545-023-00551-w

Schwaber, K., & Sutherland, J. (2020). *The Scrum Guide: The Definitive Guide to Scrum: The Rules of the Game*. https://scrumguides.org/

<div style="page-break-after: always;"></div>

# Anexos

## Anexo A: Diagrama de Casos de Uso

El diagrama de casos de uso del sistema (disponible en `Docs/diagrama_casos_uso.png`) modela los requisitos funcionales con 2 actores principales (Farmacéutico y Administrador) y 10 casos de uso que cubren las operaciones core del negocio: registrar venta, consultar medicamento, gestionar inventario, registrar entrada de productos, generar alerta de vencimiento, gestionar reportes de ventas, gestionar reportes de stock mínimo, gestionar compras, gestionar usuarios y registrar sustancia controlada.

## Anexo B: Diagrama de Clases

El diagrama de clases (`Docs/diagrama_clases.png`) modela la estructura estática del sistema con 12 clases de entidad que corresponden a las tablas de la base de datos. Las relaciones incluyen asociaciones, composiciones (venta-detalleVenta, compra-detalleCompra) y dependencias funcionales entre los módulos.

## Anexo C: Esquema de Base de Datos

El archivo `backend/schema.sql` contiene la definición completa del esquema de base de datos con las 12 tablas, incluyendo tipos de datos, restricciones CHECK, claves foráneas con ON DELETE CASCADE e índices. A continuación se reproduce el esquema principal:

```sql
-- Tablas principales del sistema
CREATE TABLE categoria (
    id_categoria INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    descripcion TEXT
);

CREATE TABLE producto (
    id_producto INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    descripcion TEXT,
    precio_venta REAL NOT NULL,
    precio_compra REAL,
    stock_actual INTEGER DEFAULT 0,
    stock_minimo INTEGER DEFAULT 5,
    fecha_vencimiento DATE,
    lote TEXT,
    presentacion TEXT,
    ubicacion TEXT,
    es_controlado INTEGER DEFAULT 0,
    id_categoria INTEGER,
    FOREIGN KEY (id_categoria) REFERENCES categoria(id_categoria)
);

CREATE TABLE usuario (
    id_usuario INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    rol TEXT NOT NULL CHECK (rol IN ('farmaceutico', 'administrador')),
    turno TEXT,
    activo INTEGER DEFAULT 1,
    password_hash TEXT NOT NULL
);

CREATE TABLE venta (
    id_venta INTEGER PRIMARY KEY,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    total REAL,
    tipo_comprobante TEXT DEFAULT 'CI',
    id_usuario INTEGER NOT NULL,
    id_cliente INTEGER,
    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario),
    FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente)
);

CREATE TABLE inventario (
    id_movimiento INTEGER PRIMARY KEY,
    id_producto INTEGER NOT NULL,
    tipo_movimiento TEXT NOT NULL CHECK (tipo_movimiento IN ('entrada', 'salida', 'ajuste', 'baja')),
    cantidad INTEGER NOT NULL,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    motivo TEXT,
    id_usuario INTEGER NOT NULL,
    FOREIGN KEY (id_producto) REFERENCES producto(id_producto),
    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario)
);

CREATE TABLE alerta_vencimiento (
    id_alerta INTEGER PRIMARY KEY,
    id_producto INTEGER NOT NULL,
    fecha_vencimiento DATE NOT NULL,
    dias_restantes INTEGER,
    estado TEXT DEFAULT 'pendiente' CHECK (estado IN ('pendiente', 'atendida')),
    fecha_generacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_producto) REFERENCES producto(id_producto)
);

CREATE TABLE sustancia_controlada (
    id_registro INTEGER PRIMARY KEY,
    id_venta INTEGER NOT NULL,
    id_producto INTEGER NOT NULL,
    nro_receta TEXT NOT NULL,
    documento_paciente TEXT NOT NULL,
    medico_prescriptor TEXT NOT NULL,
    fecha_dispensacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_venta) REFERENCES venta(id_venta),
    FOREIGN KEY (id_producto) REFERENCES producto(id_producto)
);
```

## Anexo D: Endpoints Principales de la API

Los endpoints más relevantes de la API REST se listan a continuación con su funcionalidad:

| Endpoint | Función |
|----------|---------|
| `POST /api/ventas` | Registra una venta con validación de stock, control de sustancias controladas y generación de alertas de vencimiento |
| `GET /api/dashboard/kpis` | Retorna 8 KPIs del dashboard en un solo llamado |
| `GET /api/productos/vencimientos` | Lista todos los productos con fecha de vencimiento y días restantes |
| `GET /api/reportes/stock-minimo` | Reporte de productos críticos ordenados por diferencia stock mínimo |
| `POST /api/inventario/ajuste` | Ajuste manual de inventario con registro de auditoría |

## Anexo E: Capturas del Dashboard

El dashboard del sistema (pantalla principal de la SPA) despliega los siguientes componentes:

1. **Barra de navegación superior** con enlaces a Dashboard, Productos, Ventas, Inventario y Compras.
2. **KPIs en tarjetas** con 8 indicadores: total productos, bajo stock, vencidos, por vencer, ventas hoy (cantidad y monto), compras del mes.
3. **Panel de alertas de vencimiento** con tabla de productos próximos a vencer, codificados por color (rojo ≤7 días, amarillo ≤30 días).
4. **Panel de productos más vendidos** con top 10 de los últimos 30 días.

## Anexo F: Documentos Scrum

Todos los documentos Scrum se encuentran disponibles en el directorio `Docs/scrum/` del repositorio:

| Documento | Archivo |
|-----------|---------|
| Roles Scrum | `01_roles.md` |
| Product Backlog (25 user stories) | `02_user_stories.md` |
| Planning Poker | `03_planning_poker.md` |
| Priorización MoSCoW | `04_moscow.md` |
| Sprint 1 Backlog | `05_sprint_backlog.md` |
| Definition of Done | `06_dod.md` |
| Acta de Constitución | `07_acta_constitucion.md` |

<div style="page-break-after: always;"></div>

<p style="text-align: center; font-size: 0.9em; color: #666;">Documento elaborado como parte del proyecto final de la materia Sistemas de Información II, Universidad Privada Domingo Savio. Santa Cruz de la Sierra, Bolivia — Junio 2026.</p>
