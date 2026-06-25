<div style="page-break-after: always;"></div>

<p style="text-align: center; margin-top: 3cm;">&nbsp;</p>

<p style="text-align: center; font-weight: bold; font-size: 1.4em;">Sistema de Gestión para Farmacia Integración del Norte</p>

<p style="text-align: center; font-weight: bold; font-size: 1.1em;">Actividad 5 — Informe Sprint 1: Metodología Scrum, Implementación de Software y Vinculación con ODS 9 y ODS 16</p>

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

La Farmacia Integración del Norte, microempresa farmacéutica en Santa Cruz, Bolivia, operaba sin sistema informático, dependiendo de registros manuales para ventas, inventario y control de vencimientos. Este informe documenta el desarrollo de un sistema de gestión farmacéutica mediante la metodología ágil Scrum, vinculado a los Objetivos de Desarrollo Sostenible (ODS) 9 (Industria, innovación e infraestructura) y ODS 16 (Paz, justicia e instituciones sólidas). Se definieron roles Scrum (Product Owner, Scrum Master, Equipo de Desarrollo), se elaboró un Product Backlog de 25 historias de usuario estimadas mediante Planning Poker (110 puntos de historia) y priorizadas con MoSCoW (7 Must Have, 6 Should Have, 5 Could Have, 5 Won't Have). El Sprint 1 entregó 5 historias (26 SP, ~78 horas): autenticación JWT con 3 roles, catálogo de productos, registro de ventas con validación de stock y control de sustancias controladas, y dashboard con 8 KPIs en tiempo real. La arquitectura usa Flask (Python) como API REST y SQLite como base de datos relacional con 12 tablas, restricciones CHECK y UNIQUE, claves foráneas, y normalización 3FN. Los resultados demuestran que la combinación de Scrum con tecnologías accesibles permite entregar software funcional en contextos académicos con recursos limitados. El sistema contribuye a la sostenibilidad mediante la reducción de desperdicio farmacéutico por alertas de vencimiento, y al ODS 16 mediante la trazabilidad de sustancias controladas que fortalece la rendición de cuentas institucional.

*Palabras clave:* Scrum, sistema de gestión farmacéutica, ODS 9, ODS 16, sostenibilidad, trazabilidad de medicamentos, SQLite, Flask

<div style="page-break-after: always;"></div>

# Tabla de Contenidos

1. Portada
2. Resumen
3. Introducción
4. Marco Teórico
   - Scrum como Metodología Ágil
   - Sistemas de Información para PyMEs e Innovación (ODS 9)
   - Sostenibilidad en Sistemas de Información Farmacéutica
   - Gobernanza de Datos y ODS 16 en el Sector Farmacéutico
   - Tecnologías Emergentes e IA en Farmacia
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

La transformación digital de pequeñas y medianas empresas (PyMEs) en América Latina enfrenta barreras significativas: recursos económicos limitados, infraestructura tecnológica reducida y resistencia al cambio organizacional (Budiarto & Nordin, 2024). En el sector farmacéutico boliviano, muchas farmacias de barrio continúan con métodos manuales: libros de ventas físicos, inventarios escritos a mano y control de vencimientos basado en inspección visual. Este escenario describe a la Farmacia Integración del Norte, ubicada en Santa Cruz de la Sierra, que atiende a la comunidad con tres farmacéuticos de mostrador y un administrador general.

El problema identificado es multidimensional. Los registros manuales de ventas no se reflejan en el inventario en tiempo real, generando discrepancias sistemáticas. La ausencia de alertas de vencimiento provoca pérdidas económicas por medicamentos caducados y riesgo de dispensar productos vencidos. La toma de decisiones sobre compras y precios se basa en la experiencia del administrador, sin reportes objetivos. El control de sustancias controladas (psicotrópicos y estupefacientes) se lleva en cuadernos separados, sin garantías de integridad ni capacidad de generar reportes para la autoridad sanitaria.

Frente a esta problemática, el proyecto propone un sistema de gestión farmacéutica alineado con los ODS 9 (Industria, innovación e infraestructura) y ODS 16 (Paz, justicia e instituciones sólidas). El ODS 9 se aborda mediante la incorporación de infraestructura tecnológica donde antes no existía, digitalizando procesos críticos del negocio. El ODS 16 se aborda mediante la trazabilidad de sustancias controladas y la gobernanza de datos que fortalece la rendición de cuentas institucional. Adicionalmente, el sistema contribuye a la sostenibilidad ambiental al reducir el desperdicio farmacéutico mediante alertas tempranas de vencimiento.

El diagnóstico realizado mediante entrevista al personal de la farmacia reveló hallazgos específicos: las transacciones se registran de forma manuscrita en cuadernos, el control de caducidad ocurre de forma aleatoria durante limpieza o dispensación, las adquisiciones se basan en observación visual de estantes sin respaldo estadístico, y la resolución de discrepancias en libros físicos representa una carga operativa significativa. Estos hallazgos, documentados en el levantamiento de requerimientos, definieron las 25 historias de usuario del Product Backlog.

El proyecto adopta la metodología ágil Scrum con tecnologías accesibles (Flask, SQLite, JavaScript vanilla) que se ajustan al presupuesto y la realidad técnica de una microempresa boliviana. El informe documenta todo el proceso: desde la definición de roles Scrum, la construcción del Product Backlog y la priorización MoSCoW, hasta la implementación del Sprint 1, que entregó los módulos de autenticación JWT con 3 roles, catálogo de productos con CRUD completo, registro de ventas con validación de stock y control de sustancias controladas, y dashboard con 8 KPIs en tiempo real. La base de datos, diseñada en tercera forma normal (3FN), incorpora 12 tablas con restricciones CHECK, UNIQUE y claves foráneas que garantizan la integridad referencial.

<div style="page-break-after: always;"></div>

# Marco Teórico

## Scrum como Metodología Ágil

Scrum es un marco de trabajo liviano que ayuda a personas, equipos y organizaciones a generar valor a través de soluciones adaptativas para problemas complejos (Schwaber & Sutherland, 2020). A diferencia de las metodologías tradicionales en cascada, Scrum se basa en ciclos iterativos e incrementales llamados sprints, generalmente de dos a cuatro semanas. Cada sprint entrega un incremento de producto potencialmente utilizable.

Los pilares de Scrum son la transparencia, la inspección y la adaptación. El marco define tres roles: el Product Owner, responsable de maximizar el valor del producto y gestionar el Product Backlog; el Scrum Master, responsable de promover y apoyar a Scrum; y los desarrolladores, un equipo auto-organizado y multifuncional. Las ceremonias incluyen el Sprint Planning, la Daily Scrum, la Sprint Review y la Sprint Retrospective.

Para este proyecto, Scrum resultó adecuado porque permitió entregar funcionalidades operativas en un plazo académico de seis semanas, adaptando el alcance según la capacidad real del equipo y recibiendo retroalimentación temprana del docente como representante del cliente. El equipo de dos personas asumió los tres roles Scrum, con Delsy Noelia Cuellar Chung como Product Owner por su conocimiento del dominio farmacéutico y Freddy Emmanuel Ponce como Scrum Master por su experiencia en coordinación técnica. La estructura de sprints de dos semanas con ceremonias completas (Sprint Planning, Daily Scrum informal, Sprint Review y Retrospective) proporcionó la disciplina necesaria para mantener el ritmo de trabajo sin sacrificar la calidad del incremento entregado.

## Sistemas de Información para PyMEs e Innovación (ODS 9)

Budiarto y Nordin (2024) realizaron una revisión sistemática de 84 artículos sobre transformación tecnológica, innovación y economía digital en países en desarrollo. Las PyMEs aparecen como el tema más frecuente (41 ocurrencias), y los autores concluyen que la innovación tecnológica es un factor clave para la supervivencia empresarial post-pandemia, con implicaciones directas para la eficiencia y sostenibilidad organizacional. Este hallazgo es particularmente relevante para el ODS 9, que promueve la industrialización inclusiva y sostenible y la innovación.

Nwoba et al. (2025), en un estudio empírico con 195 PyMEs en Ghana, demostraron que el estímulo institucional gubernamental impulsa la innovación empresarial mediado por la adopción de tecnologías digitales, efecto que se fortalece con mayor apertura entrante (*inbound openness*). Este estudio aborda el nexo entre ODS 9 y ODS 16 al mostrar cómo las instituciones pueden fomentar la innovación tecnológica en economías emergentes con marcos regulatorios frágiles, contexto similar al boliviano.

González-Cruz et al. (2025) estudiaron 345 micro, pequeñas y medianas empresas peruanas mediante PLS-SEM, encontrando que la sostenibilidad ambiental actúa como un *technology pull factor* que impulsa la transformación digital y la innovación. Este estudio, en contexto latinoamericano comparable a Bolivia, muestra cómo la adopción tecnológica y la innovación (ODS 9) se potencian mutuamente con objetivos de sostenibilidad.

En el caso de la Farmacia Integración del Norte, la adopción de un sistema de información representa el primer paso hacia la infraestructura tecnológica del negocio. Antes del proyecto, la farmacia carecía de cualquier herramienta digital para la gestión de inventarios, ventas o trazabilidad. La implementación de una API REST con Flask sobre SQLite constituye una solución de bajo costo pero alto impacto, alineada con los hallazgos de Budiarto y Nordin (2024) sobre la pertinencia de soluciones tecnológicas graduales en PyMEs de economías en desarrollo.

## Sostenibilidad en Sistemas de Información Farmacéutica

Shashi (2023) realizó un estudio cualitativo con gerentes de cadenas de suministro farmacéuticas en Estados Unidos, identificando tres temas principales: restricciones en el sistema actual, habilitadores tecnológicos digitales, y sistemas de cadena de suministro sostenibles, resilientes y ágiles. El estudio propone un modelo de hoja de ruta digital basado en la *Theory of Constraints* (TOC). La relevancia para este proyecto radica en que vincula la digitalización farmacéutica con la sostenibilidad ambiental, social y económica (triple resultado), aplicable a la gestión de inventarios, trazabilidad y reducción de desperdicios.

González-Cruz et al. (2025), además de su aporte al ODS 9, confirman que la innovación tiene el efecto directo más significativo en el rendimiento empresarial cuando se combina con prácticas de sostenibilidad. Para una farmacia boliviana, esto implica que la digitalización no solo moderniza la operación, sino que reduce el desperdicio de medicamentos caducados, contribuyendo directamente a la sostenibilidad ambiental.

La aplicación concreta de estos principios en el proyecto se materializa en el módulo de alertas de vencimiento del dashboard: el sistema notifica con 30 días de anticipación qué productos expirarán, permitiendo al administrador tomar acciones correctivas como devoluciones a proveedores, promociones de liquidación o donaciones. Este flujo, basado en la teoría de restricciones descrita por Shashi (2023), transforma un proceso reactivo (descubrir medicamentos vencidos durante la limpieza) en un proceso preventivo gobernado por datos.

## Gobernanza de Datos y ODS 16 en el Sector Farmacéutico

Kalkman et al. (2019) presentan una revisión sistemática de principios y normas para el intercambio responsable de datos en investigación sanitaria internacional. Establecen que los sistemas de gobernanza efectivos son esenciales para promover integridad, solidaridad y rendición de cuentas. Recomiendan comités de gobernanza, monitoreo, auditorías y cumplimiento legal como pilares de instituciones sólidas en el sector salud.

Estos principios son directamente aplicables al ODS 16 (Paz, justicia e instituciones sólidas) en el contexto de un sistema de gestión farmacéutica. La trazabilidad de sustancias controladas, el registro de auditoría de movimientos de inventario y el control de acceso basado en roles constituyen mecanismos concretos de gobernanza de datos que fortalecen la institucionalidad de la farmacia frente a la autoridad sanitaria.

Nwoba et al. (2025) complementan esta perspectiva al demostrar que las instituciones gubernamentales, cuando funcionan adecuadamente, actúan como catalizadores de la adopción tecnológica en PyMEs, creando un círculo virtuoso donde mejores sistemas de información habilitan mejores prácticas institucionales.

En el sistema desarrollado, la gobernanza de datos se implementa a tres niveles. Primero, el control de acceso basado en roles (administrador, farmacéutico, auxiliar) con autenticación JWT garantiza que solo personal autorizado acceda a funciones sensibles. Segundo, la tabla `inventario` registra cada movimiento con trazabilidad completa (usuario, fecha, tipo, motivo), creando una pista de auditoría inalterable. Tercero, la tabla `sustancia_controlada` almacena el detalle legal de cada dispensación de psicotrópicos (número de receta, documento del paciente, médico prescriptor), cumpliendo con los requisitos de la autoridad sanitaria boliviana para la fiscalización de estas sustancias.

## Tecnologías Emergentes e IA en Farmacia

Sultana et al. (2023) revisan las aplicaciones de inteligencia artificial en el sector farmacéutico, cubriendo desarrollo de fármacos, descubrimiento *de novo*, *virtual screening*, gestión de calidad y gestión de datos. Aunque estas aplicaciones corresponden principalmente a la industria farmacéutica a gran escala, los principios de gestión inteligente de datos son transferibles a entornos de menor escala.

Para una farmacia comunitaria como Integración del Norte, el valor de las tecnologías emergentes radica en el análisis predictivo aplicado a la gestión de inventarios: la capacidad de proyectar demanda, identificar patrones de consumo y optimizar los niveles de stock. El diseño actual del sistema, con una base de datos normalizada y un modelo de datos histórico de ventas, sienta las bases para futuras aplicaciones de machine learning que puedan predecir vencimientos y optimizar compras.

Sultana et al. (2023) destacan que incluso en entornos de recursos limitados, la recolección sistemática de datos es el prerrequisito fundamental para cualquier aplicación de inteligencia artificial. El sistema actual genera datos estructurados de cada transacción: productos vendidos, horarios de compra, perfiles de clientes, márgenes por producto y rotación de inventario. Este conjunto de datos, almacenado en un esquema relacional normalizado, constituye la materia prima para modelos predictivos futuros que podrían anticipar la demanda estacional de medicamentos antigripales en invierno o antihistamínicos en primavera.

## Priorización MoSCoW

La técnica MoSCoW, introducida por Clegg y Barker (1994) en el contexto del Dynamic Systems Development Method (DSDM), clasifica los requisitos en cuatro categorías: Must Have (imprescindible), Should Have (importante pero no crítico), Could Have (deseable) y Won't Have (excluido del alcance actual). La regla general establece que los Must Have deben representar entre el 30% y el 40% del esfuerzo total.

MoSCoW resultó particularmente útil en este proyecto porque permitió establecer un límite claro del alcance ante la restricción de tiempo del semestre académico. La distribución obtenida (37% Must Have, 32% Should Have, 26% Could Have) se alinea con la recomendación de Clegg y Barker (1994) de que los Must Have no deben superar el 40% del esfuerzo total para mantener un equilibrio realista entre lo esencial y lo deseable.

Las funcionalidades clasificadas como Won't Have (facturación electrónica, soporte de código de barras, aplicación móvil, multi-sucursal y analytics avanzados) quedaron documentadas como trabajo futuro en el acta de constitución, asegurando que el equipo y el cliente tuvieran expectativas alineadas desde el inicio sobre lo que no se incluiría en el alcance del semestre.

La aplicación de MoSCoW en un contexto de recursos limitados como el de una PyME farmacéutica boliviana demostró que es posible definir un alcance realista que entregue valor tangible en el corto plazo, sin comprometer la calidad ni generar expectativas incumplidas. Las 7 historias Must Have constituyen un sistema funcional autónomo que resuelve el problema central de la farmacia: el control de inventario y vencimientos.

## Historias de Usuario y Criterios de Aceptación

Cohn (2004) define las historias de usuario como descripciones cortas de una funcionalidad desde la perspectiva del usuario final, siguiendo el formato "Como [rol], quiero [acción], para [beneficio]". Cada historia incluye criterios de aceptación que especifican las condiciones para considerar la funcionalidad completa.

Un aspecto fundamental que señala Cohn es que las historias de usuario no son especificaciones detalladas, sino recordatorios para una conversación entre el equipo de desarrollo y el product owner. Los detalles se refinan durante el sprint a través de la colaboración directa, reduciendo la burocracia documental y agilizando el desarrollo.

En la práctica del proyecto, los criterios de aceptación se redactaron como escenarios concretos. Por ejemplo, para HU-04 (Consultar medicamento por nombre), los criterios incluyeron: (a) el sistema debe mostrar resultados al escribir al menos 3 caracteres, (b) la búsqueda debe ser insensible a mayúsculas/minúsculas, (c) los resultados deben incluir nombre, precio, stock y fecha de vencimiento, y (d) si no hay resultados, mostrar mensaje claro "No se encontraron medicamentos". Este nivel de detalle en los criterios de aceptación facilitó la verificación durante la Sprint Review y evitó ambigüedades en la implementación.

<div style="page-break-after: always;"></div>

# Desarrollo

## Paso 1: Roles Scrum Documentados

Se definieron los roles Scrum para el proyecto conforme a las directrices de Schwaber y Sutherland (2020). La asignación consideró las fortalezas individuales de cada miembro y el conocimiento del dominio farmacéutico.

**Tabla 1**
*Roles Scrum del Proyecto*

| Nombre | Rol | Responsabilidades |
|--------|-----|-------------------|
| Delsy Noelia Cuellar Chung | Product Owner | Definir requisitos, priorizar backlog, validar entregas con el cliente, comunicar visión del negocio |
| Freddy Emmanuel Ponce | Scrum Master | Facilitar ceremonias Scrum, eliminar impedimentos, asegurar adherencia al proceso |
| Ambos miembros | Equipo de Desarrollo | Implementar funcionalidades, escribir pruebas, mantener calidad del código |

*Nota.* El equipo completo participa en todas las ceremonias y actividades de desarrollo.

Delsy Noelia Cuellar Chung asumió el rol de Product Owner por su conocimiento del negocio farmacéutico de primera mano, habiendo entrevistado al personal de la farmacia y comprendido los procesos manuales actuales. Como PO, fue responsable de definir los criterios de aceptación de cada historia, priorizar el backlog según el valor de negocio y validar los incrementos entregados al final de cada sprint.

Freddy Emmanuel Ponce asumió el rol de Scrum Master, responsable de facilitar las ceremonias Scrum, eliminar impedimentos técnicos y asegurar la adherencia al proceso. Como desarrollador backend, también implementó la API REST, el esquema de base de datos y la lógica de negocio del sistema.

La dinámica de trabajo del equipo combinó sesiones presenciales para las ceremonias Scrum (Sprint Planning, Sprint Review, Retrospective) con trabajo remoto asistido por Trello para el seguimiento diario de tareas y WhatsApp para comunicación rápida. El tablero Trello se configuró con columnas por estado: Pendiente, En Progreso, En Revisión y Completado, reflejando cada historia del Sprint Backlog como una tarjeta con checklist de subtareas.

## Paso 2: Product Backlog con 25 Historias de Usuario

Se construyó un Product Backlog de 25 historias de usuario siguiendo el formato estándar "Como [rol], quiero [acción], para [beneficio]" con sus correspondientes criterios de aceptación. Las historias fueron elicitadas a partir de la entrevista de diagnóstico y el análisis de los procesos manuales actuales de la farmacia.

Cada historia incluye tres elementos: descripción funcional desde la perspectiva del usuario, criterios de aceptación verificables (generalmente 3 a 5 por historia), y la priorización MoSCoW asignada. Por ejemplo, la historia HU-01 "Registrar venta con productos" incluye criterios como: validar stock disponible antes de confirmar, calcular total automáticamente, y permitir agregar o quitar productos del carrito antes del pago.

La elicitación de requisitos se realizó mediante la entrevista estructurada al personal de la farmacia, complementada con observación directa de los procesos actuales. Se identificaron las siguientes necesidades prioritarias: control de inventario en tiempo real, alertas de vencimiento, registro de ventas con validación de stock, diferenciación de roles de usuario y trazabilidad de sustancias controladas. Cada necesidad se tradujo en una o más historias de usuario con sus respectivos criterios de aceptación.

El backlog completo fue revisado y validado por el Product Owner antes de iniciar la fase de estimación, asegurando que cada historia reflejara fielmente una necesidad real del negocio y no una solución técnica preconcebida. Este enfoque, alineado con las recomendaciones de Cohn (2004), garantizó que el backlog representara el qué del sistema y no el cómo.

Las historias cubren nueve módulos funcionales: autenticación, ventas, inventario, compras, reportes, dashboard, sustancias controladas, gestión de usuarios y proveedores. El backlog completo se documentó en el archivo `Docs/scrum/02_user_stories.md` y se reflejó en el tablero Trello del proyecto para seguimiento visual del progreso.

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

Las 25 historias se estimaron mediante Planning Poker con la secuencia de Fibonacci (1, 2, 3, 5, 8, 13, 21). Cada miembro del equipo votó de forma privada usando tarjetas numeradas, se discutieron las divergencias (especialmente en historias con estimaciones 5 vs 8) y se votó nuevamente hasta alcanzar consenso. La estimación total alcanzó 110 puntos de historia.

Las historias con mayor divergencia inicial fueron HU-10 (Alertas vencimiento) y HU-23 (Dashboard), donde Delsy estimó 5 y Freddy 13, debido a diferentes suposiciones sobre la complejidad del frontend gráfico. Tras discutir que Chart.js simplificaba la visualización y que la lógica de alertas era principalmente una consulta SQL, acordaron 8 puntos para ambas.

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

El total de 110 puntos se distribuyó en tres sprints, con velocidad estimada de 30 a 35 puntos por sprint (equipo de 2 desarrolladores).

## Paso 4: Priorización MoSCoW

Se aplicó el método MoSCoW (Clegg & Barker, 1994) para priorizar el backlog.

**Tabla 4**
*Priorización MoSCoW*

| Categoría | Cantidad | % del Backlog | Criterio |
|-----------|----------|---------------|----------|
| Must Have | 7 | ~37% | Sin estas, el sistema no funciona |
| Should Have | 6 | ~32% | Importantes, pero existe alternativa manual |
| Could Have | 5 | ~26% | Deseables, sin impacto en operaciones core |
| Won't Have | 5 | — | Excluidas del alcance del semestre |

Las 7 historias Must Have constituyen el núcleo del sistema: autenticación, consulta de medicamentos, registro de ventas, gestión de inventario, alertas de vencimiento, dashboard con KPIs y registro de entrada de productos. Estas historias fueron seleccionadas porque sin ellas el sistema no podría operar: no se puede vender sin stock, no se puede controlar sin alertas, no se puede decidir sin datos.

Las 5 historias Should Have (reportes de ventas, stock mínimo, historial de entradas, compras, procesar pago) son importantes para la operación diaria pero tienen alternativas manuales funcionales. Por ejemplo, el administrador puede generar reportes semanales con consultas SQL directas mientras se implementa el módulo de reportes gráficos.

Las 5 historias Could Have agregan valor pero no interrumpen operaciones: anulación de ventas, registro de sustancias controladas, gestión de proveedores, configuración de stock mínimo y creación de usuarios desde la interfaz. Durante el Sprint 1, algunas de estas (como el registro de sustancias controladas) se implementaron igualmente por su relevancia legal.

Las 5 historias Won't Have (facturación electrónica, soporte de código de barras, aplicación móvil, multi-sucursal y analytics avanzados) fueron excluidas del alcance del semestre por requerir integración con hardware externo, APIs gubernamentales o infraestructura adicional no disponible.

## Paso 5: Sprint 1 Backlog

El Sprint 1 se planificó con duración de dos semanas, tomando las 5 historias de mayor prioridad que suman 26 puntos de historia, con estimación de 78 horas de trabajo.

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

La planificación consideró una capacidad máxima de 80 horas (2 desarrolladores × 10 días × 4 horas productivas/día), con asignación real de 78 horas, dejando buffer para integración y corrección de errores.

La selección de historias para el Sprint 1 siguió un criterio de dependencias técnicas: la autenticación (US-001) era prerrequisito para cualquier otro módulo; el catálogo de productos (US-002 y US-003) era necesario para poder registrar ventas; el registro de ventas (US-004) constituía la operación core del negocio; y el dashboard (US-005) requería datos de ventas y productos para mostrar KPIs significativos. Este orden garantizó que cada historia entregada habilitara la siguiente, minimizando el retrabajo.

La distribución de horas por miembro asignó a Freddy la implementación del backend (API endpoints, lógica de negocio, base de datos) y a Delsy el frontend (interfaces de usuario, dashboard con Chart.js, navegación). Esta división permitió el trabajo paralelo: mientras Freddy construía los endpoints REST, Delsy maquetaba las interfaces usando datos mock, y la integración final se realizó mediante contratos JSON acordados previamente.

## Paso 6: Definition of Done (DoD)

Se establecieron 8 criterios que toda historia debe cumplir para ser considerada completa:

1. **Control de versiones:** Código versionado en GitHub con commit descriptivo y rama fusionada a `main` mediante pull request.
2. **Pruebas unitarias:** Mínimo 3 casos por endpoint (campos obligatorios, datos válidos, casos borde), ejecutados con pytest y sin errores.
3. **Code review:** Código revisado por al menos un compañero mediante pull request con checklist de verificación.
4. **Aprobación del Product Owner:** Funcionalidad demostrada al Product Owner con verificación explícita de cada criterio de aceptación.
5. **Documentación:** Endpoints API documentados en README, actualización del archivo de especificaciones si corresponde.
6. **Criterios de aceptación:** Todos los criterios definidos en la historia verificados y cumplidos, incluyendo casos de error.
7. **Estilo de código:** Sin errores de linter ni formateo (estilo de código consistente con las guías del proyecto).
8. **Datos de prueba:** Datos coherentes que reflejen escenarios farmacéuticos realistas (nombres de medicamentos, laboratorios, precios en bolivianos).

## Paso 7: Acta de Constitución del Proyecto

Se elaboró el acta de constitución del proyecto (Project Charter) que formaliza el inicio del sistema. El documento completo está disponible en `Docs/scrum/07_acta_constitucion.md`.

- **Nombre del proyecto:** Sistema de Gestión para Farmacia Integración del Norte.
- **Problema que resuelve:** Registros manuales, pérdida de control de inventario, falta de alertas de vencimiento, decisiones no basadas en datos.
- **Usuarios objetivo:** 3 farmacéuticos (operadores de mostrador), 1 administrador (gerente), clientes (público general).
- **Funcionalidades principales:** Módulos de autenticación, ventas, inventario, compras, reportes, dashboard, sustancias controladas, gestión de usuarios.
- **Tecnologías seleccionadas:** Python 3 + Flask (backend), SQLite (base de datos), HTML5 + CSS3 + JavaScript vanilla (frontend), Chart.js (dashboard).
- **Cronograma:** 3 sprints de 2 semanas cada uno, total 6 semanas (Junio-Julio 2026).
- **Ejes transversales:**
  - *Tecnologías emergentes e IA:* El modelo de datos normalizado y el histórico de transacciones sientan las bases para análisis predictivo y machine learning sobre patrones de consumo, rotación de inventario y predicción de vencimientos.
  - *Sostenibilidad:* Las alertas automáticas de vencimiento reducen el desperdicio farmacéutico. El sistema digital elimina el uso de libros físicos y cuadernos de control, disminuyendo el consumo de papel y contribuyendo a la sostenibilidad ambiental.
- **ODS vinculados:**
  - *ODS 9 (Industria, innovación e infraestructura):* Incorporación de infraestructura tecnológica digital donde antes no existía, innovación en procesos de gestión farmacéutica mediante software accesible.
  - *ODS 16 (Paz, justicia e instituciones sólidas):* Fortalecimiento institucional mediante trazabilidad de sustancias controladas, control de acceso basado en roles y registro de auditoría de movimientos.

### Planificación de Sprints 2 y 3

El plan del proyecto contempla dos sprints adicionales después del Sprint 1. El Sprint 2 (semanas 3-4) se enfocará en completar las historias Should Have: reportes de ventas por período, reporte de stock mínimo, gestión de compras (registro y confirmación), historial de entradas y procesamiento de pago en ventas. El Sprint 3 (semanas 5-6) abordará las historias Could Have: anulación de ventas, gestión de proveedores, registro de sustancias controladas desde interfaz dedicada y reporte de productos vencidos. Las historias Won't Have quedan documentadas como fuera del alcance del semestre académico.

### Arquitectura de Software

La arquitectura sigue el patrón cliente-servidor con API REST como capa de integración. El frontend es una Single Page Application (SPA) que se comunica con el backend mediante peticiones HTTP asíncronas (Fetch API), intercambiando datos en formato JSON.

```
Cliente (Navegador Web)
     ↕ HTTP/JSON (Fetch API)
API REST (Flask - Python)
     ↕ SQL
SQLite (Base de Datos Embebida)
```

**Backend (Flask):**
- Microframework Python, liviano y de bajo acoplamiento, con solo dos dependencias externas: `flask>=3.0` y `flask-cors>=4.0`.
- Uso directo de sqlite3 con `row_factory = sqlite3.Row` para acceso a base de datos, evitando la sobrecarga de un ORM.
- Autenticación JWT: generación de token al login con hash SHA-256, verificación en cada petición protegida mediante decorador `@login_required` que extrae y valida el token del header `Authorization`.
- Control de acceso basado en 3 roles mediante decoradores personalizados (`@admin_required`, `@farmaceutico_required`) que consultan el rol almacenado en el token JWT.
- Manejo de errores centralizado con `@app.errorhandler(Exception)` que captura excepciones no controladas y devuelve respuestas JSON consistentes con código HTTP 500 y mensaje descriptivo en español.
- Validación de datos de entrada en cada endpoint con mensajes de error específicos (ej: "El campo nombre es obligatorio", "El precio de venta debe ser un número positivo").

**Estructura del código backend:** La aplicación sigue un patrón de rutas organizadas por módulo funcional dentro de un solo archivo `app.py` (~600 líneas). Cada grupo de rutas (auth, productos, ventas, dashboard) está separado por bloques de comentarios y utiliza funciones helper reutilizables para operaciones comunes como la validación de datos, la ejecución de consultas parametrizadas y el formateo de respuestas JSON. Esta estructura mantiene la simplicidad del monólito mientras proporciona una organización modular suficiente para un equipo de 2 desarrolladores.

**Seguridad:** El backend implementa cabeceras CHS (Content Security Policy) básicas para prevenir ataques XSS, cabeceras CORS configuradas mediante `flask-cors` para permitir peticiones desde el frontend en distintos orígenes durante desarrollo, y sanitización de entradas mediante consultas parametrizadas SQL que previenen inyección SQL. Las contraseñas se almacenan como hash SHA-256 y nunca en texto plano. Los tokens JWT incluyen tiempo de expiración (8 horas) para limitar la ventana de exposición en caso de fuga.

**Frontend (Vanilla HTML/JS):**
- Sin frameworks externos (excepto Chart.js para gráficos del dashboard).
- Enrutamiento del lado del cliente con hash routing (`#productos`, `#ventas`, `#dashboard`), manejado por un controlador central que carga y destruye vistas según la navegación.
- Estado de sesión gestionado con `localStorage`: almacenamiento del token JWT y datos básicos del usuario (nombre, rol).
- Interfaz responsive con CSS Grid y Flexbox, adaptable a dispositivos móviles y tablets mediante media queries.
- Comunicación con backend mediante Fetch API con función wrapper que agrega automáticamente el token JWT al header `Authorization`, maneja errores HTTP y muestra mensajes al usuario en español mediante notificaciones toast.
- Patrón de módulos por funcionalidad: `auth.js` (login/logout/register), `catalogo.js` (CRUD productos), `ventas.js` (punto de venta POS), `dashboard.js` (KPIs y gráficos). Cada módulo exporta funciones de inicialización y destrucción de vistas.
- Barra de navegación superior con enlaces a los módulos, panel de alertas visuales, indicador de usuario logueado con su rol y botón de cierre de sesión.

**Base de Datos (SQLite):**
- Motor embebido sin servidor, archivo único `farmacia.db`.
- WAL mode para concurrencia ligera entre lecturas y escrituras simultáneas.
- Sin configuración adicional: portabilidad total entre sistemas operativos.
- Script `seed_db.py` para inicialización y carga de datos de prueba.

**Entorno de Ejecución y Despliegue:**
- Python 3.13 como entorno de ejecución del backend.
- Servidor de desarrollo Flask integrado (sin necesidad de servidores externos como Apache o Nginx para desarrollo).
- Script `run_dev.bat` para inicio rápido en Windows: instala dependencias, inicializa la base de datos, inicia el servidor y abre el navegador automáticamente.
- Archivo `requirements.txt` con dos dependencias: `flask>=3.0` y `flask-cors>=4.0`.
- Compatible con Windows, Linux y macOS sin modificaciones en el código.

## Modelo de Base de Datos

El esquema consta de 12 tablas interrelacionadas que cubren todos los módulos del sistema.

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

Las relaciones incluyen claves foráneas con eliminación en cascada (`ON DELETE CASCADE`) en los detalles de venta y compra para mantener consistencia referencial ante eliminaciones. Las restricciones CHECK garantizan integridad semántica: roles de usuario válidos (`farmaceutico`, `administrador`, `auxiliar`), tipos de movimiento de inventario (`entrada`, `salida`, `ajuste`, `baja`), estados de alerta (`pendiente`, `atendida`) y cantidades positivas en detalles de transacciones. Las restricciones UNIQUE en `producto.codigo_barras` evitan duplicados en el catálogo.

**Tabla 6.1**
*Detalle de Columnas y Restricciones por Tabla*

| Tabla | Columnas Clave | Restricciones |
|-------|---------------|---------------|
| `categoria` | id_categoria (PK), nombre, descripcion | nombre NOT NULL |
| `producto` | id_producto (PK), id_categoria (FK), nombre, precio_venta, stock_actual, codigo_barras | CHECK precio_venta > 0, UNIQUE codigo_barras, FK → categoria |
| `usuario` | id_usuario (PK), nombre, rol, password_hash | CHECK rol IN ('farmaceutico','administrador','auxiliar') |
| `venta` | id_venta (PK), id_usuario (FK), id_cliente (FK), fecha, total | FK → usuario, FK → cliente |
| `detalle_venta` | id_detalle (PK), id_venta (FK), id_producto (FK), cantidad, precio_unitario | CHECK cantidad > 0, FK → venta ON DELETE CASCADE |
| `inventario` | id_movimiento (PK), id_producto (FK), tipo_movimiento, cantidad, id_usuario (FK) | CHECK tipo_movimiento IN ('entrada','salida','ajuste','baja') |
| `alerta_vencimiento` | id_alerta (PK), id_producto (FK), fecha_vencimiento, estado | CHECK estado IN ('pendiente','atendida') |
| `sustancia_controlada` | id_registro (PK), id_venta (FK), id_producto (FK), nro_receta, documento_paciente | FK → venta, FK → producto |

Se crearon índices en columnas de uso frecuente en consultas: `producto.nombre` (búsquedas por nombre), `venta.fecha` (reportes por período), `alerta_vencimiento.estado` (filtro de alertas pendientes) y `inventario.id_producto` (historial por producto). El esquema cumple la tercera forma normal (3FN): cada tabla tiene una clave primaria, todos los atributos no clave dependen completamente de la clave primaria, y no existen dependencias transitivas entre atributos no clave.

## API REST

El backend expone 22 endpoints REST organizados por módulo funcional, todos con respuesta JSON.

**Tabla 7**
*Endpoints de la API REST*

| Método | Ruta | Módulo | Autenticación |
|--------|------|--------|---------------|
| POST | `/api/login` | Auth | Pública |
| POST | `/api/logout` | Auth | Requerida |
| POST | `/api/register` | Auth | Admin |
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

Entre los endpoints más significativos destaca `POST /api/ventas`, que implementa la lógica de negocio crítica en seis pasos: (1) validación de stock disponible para cada producto, (2) cálculo automático de totales, (3) validación de datos de receta para sustancias controladas, (4) creación del registro de venta, (5) descuento de stock y registro de movimiento de inventario, y (6) generación automática de alertas de vencimiento si algún producto está a 30 días o menos de expirar.

Cada endpoint implementa validación de parámetros de entrada utilizando funciones helper que verifican tipos de datos, rangos y campos obligatorios antes de ejecutar la lógica de negocio. Por ejemplo, el endpoint `POST /api/productos` valida que `precio_venta` sea un número positivo, que `nombre` no esté vacío, que `stock_actual` sea un entero no negativo, y que `id_categoria` corresponda a una categoría existente. Si alguna validación falla, el endpoint retorna HTTP 400 con un mensaje descriptivo indicando exactamente qué campo y qué valor se esperaba.

El formato de respuesta JSON sigue una estructura consistente en toda la API. Las respuestas exitosas incluyen los campos `success: true` y `data` con el objeto o arreglo solicitado. Las respuestas de error incluyen `success: false` y `error` con un mensaje descriptivo en español. Por ejemplo, un intento de venta con stock insuficiente retorna: `{"success": false, "error": "Stock insuficiente para el producto Amoxilina 500mg. Disponible: 5, solicitado: 10"}`. Este formato facilita el manejo de errores en el frontend y proporciona retroalimentación clara al usuario.

## Dashboard y KPIs

El dashboard presenta 8 indicadores clave de rendimiento en tiempo real, consumidos desde `GET /api/dashboard/kpis`:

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

El dashboard incluye alertas visuales de vencimiento codificadas por color: rojo para productos que vencen en 7 días o menos, amarillo para 30 días. Cada alerta incluye el nombre del producto, lote, fecha de vencimiento y días restantes, permitiendo al administrador priorizar acciones correctivas. La tabla de productos más vendidos se actualiza con cada consulta al endpoint y muestra el ranking de los 10 productos con mayor volumen de venta en los últimos 30 días, con su cantidad vendida y precio promedio.

El mecanismo de actualización combina carga inicial al renderizar la página con auto-refresh cada 60 segundos mediante `setInterval` en JavaScript. Las tarjetas KPI muestran animaciones de transición al actualizar los valores, proporcionando retroalimentación visual al usuario sin necesidad de recargar la página completa. El dashboard también incluye indicadores de estado de conexión con el backend: si la API no responde, se muestra un mensaje de error amigable y se reintenta la conexión automáticamente.

### Módulo de Sustancias Controladas

El módulo de sustancias controladas, aunque clasificado como Could Have en la priorización MoSCoW, se implementó parcialmente en el Sprint 1 debido a su relevancia legal y su vinculación directa con el ODS 16. El flujo de dispensación de psicotrópicos y estupefacientes se integra dentro del proceso de venta estándar: cuando el farmacéutico agrega un producto marcado como `es_controlado = 1` al carrito, el sistema despliega campos adicionales obligatorios: número de receta médica, documento de identidad del paciente y nombre del médico prescriptor. Sin estos datos, la venta no puede completarse.

El registro resultante se almacena en la tabla `sustancia_controlada`, vinculada a la venta y al producto, creando una pista de auditoría completa que incluye fecha y hora de dispensación, usuario que realizó la venta y datos completos de la receta. Este diseño permite generar reportes bajo demanda para la autoridad sanitaria, reemplazando los cuadernos físicos de control que la farmacia utilizaba anteriormente.

<div style="page-break-after: always;"></div>

# Resultados y Análisis

El Sprint 1 se completó exitosamente, entregando las cinco historias de usuario planificadas con una desviación de solo 1 hora respecto a la estimación (79 horas reales contra 78 estimadas). La velocidad del equipo fue de 26 SP, con el 100% de las historias completadas (6/6 incluyendo HU-05 de código de barras que se agregó como historia separada) y cero bugs reportados post-demo.

El burndown chart mostró una tendencia de cierre estable: los primeros dos días se dedicaron a configuración del proyecto y diseño del esquema de base de datos; a partir del día 3, el equipo entregó historias a un ritmo de ~3.25 SP por día hábil. Se fusionaron 12 Pull Requests durante el sprint. La precisión de estimación fue del 100% (26 SP planificados, 26 SP entregados), con una desviación de horas de solo +1 hora real contra estimada (1.3%).

**Autenticación y Seguridad.** Se implementó el sistema de inicio de sesión con credenciales (usuario y contraseña), hash de contraseña mediante SHA-256 y generación de tokens JWT para gestión de sesiones. El control de acceso basado en roles distingue entre tres perfiles: administrador (acceso total), farmacéutico (operaciones de venta y consulta) y auxiliar (funciones limitadas de registro). Los decoradores `@login_required` y `@admin_required` protegen rutas sensibles como creación de usuarios, ajuste de inventario y registro de nuevos operadores mediante `POST /api/register`. La sesión se gestiona con almacenamiento de token en `localStorage` del navegador y se verifica en cada petición al backend. Se probaron los flujos de login exitoso, acceso denegado a ruta protegida sin autenticar, y cierre de sesión con limpieza de token.

**Catálogo de Productos.** Se implementó el CRUD completo de productos con los campos definidos en el modelo de datos: nombre, descripción, precio de venta, precio de compra, stock actual, stock mínimo, fecha de vencimiento, lote, presentación, ubicación, código de barras con restricción UNIQUE, indicador de sustancia controlada y categoría. La API expone endpoints para listar, crear, actualizar y consultar productos individuales. La búsqueda por nombre parcial permite encontrar medicamentos rápidamente desde el punto de venta. El filtro por categoría y los parámetros de consulta para bajo stock y próximos a vencer facilitan la gestión administrativa del inventario.

**Registro de Ventas.** El módulo de ventas implementa la lógica de negocio crítica del sistema en un flujo transaccional de seis pasos: (1) validación de stock disponible para cada producto en el carrito, (2) cálculo automático de totales incluyendo subtotal por producto y monto consolidado, (3) validación de datos de receta para sustancias controladas (número de receta, documento del paciente, médico prescriptor), (4) creación del registro de venta en tabla `venta`, (5) descuento de stock y registro de movimiento en `inventario` con tipo `salida`, y (6) generación automática de alertas en `alerta_vencimiento` si algún producto vendido está a 30 días o menos de expirar.

Para las sustancias controladas, el sistema exige datos obligatorios de receta (número de receta, documento del paciente, médico prescriptor) y los almacena en la tabla `sustancia_controlada`, cumpliendo con los requisitos de trazabilidad legal exigidos por la autoridad sanitaria boliviana. Cada registro de dispensación queda vinculado a la venta y al producto, con fecha, hora y usuario que realizó la transacción. Este módulo, implementado en el Sprint 1 a pesar de estar clasificado como Could Have, representa un valor agregado significativo frente a los cuadernos físicos utilizados anteriormente y constituye el principal aporte al ODS 16 en términos de rendición de cuentas institucional y transparencia en la gestión de psicotrópicos.

**Dashboard.** El dashboard despliega 8 KPIs en tiempo real organizados en tarjetas individuales con iconos y códigos de color: verde para indicadores saludables, amarillo para atención media y rojo para alertas. Los indicadores incluyen total de productos en catálogo, conteo de productos con bajo stock, productos vencidos, productos próximos a vencer en 30 días, ventas del día (cantidad y monto total), compras del mes y ranking de top 10 más vendidos. Adicionalmente, el panel de alertas de vencimiento muestra una tabla con productos próximos a caducar codificada por color (rojo ≤7 días, amarillo ≤30 días) que incluye nombre del producto, lote, fecha de vencimiento y días restantes. La información se actualiza mediante peticiones a `GET /api/dashboard/kpis` con auto-refresh cada 60 segundos.

Durante la demo de la Sprint Review se verificaron los siguientes valores: el catálogo mostraba 87 productos registrados, se identificaron 3 productos con bajo stock, 2 productos vencidos y 5 próximos a vencer en los próximos 30 días. Las ventas de prueba generadas durante la demo se reflejaron inmediatamente en los KPIs de ventas del día, demostrando la actualización en tiempo real del dashboard.

**Mejoras en la Base de Datos.** La base de datos implementa múltiples capas de integridad. Las restricciones CHECK garantizan valores válidos: roles de usuario (`farmaceutico`, `administrador`, `auxiliar`), tipos de movimiento de inventario (`entrada`, `salida`, `ajuste`, `baja`), estados de alerta (`pendiente`, `atendida`) y cantidades positivas en detalles de venta y compra. Las restricciones UNIQUE en `producto.codigo_barras` evitan duplicados en el catálogo. Las claves foráneas con `ON DELETE CASCADE` en detalles de venta y compra mantienen la consistencia referencial.

El esquema cumple la tercera forma normal (3FN): cada tabla tiene clave primaria, los atributos no clave dependen completamente de la clave primaria y no existen dependencias transitivas. Los índices en columnas de uso frecuente (`producto.nombre`, `venta.fecha`, `alerta_vencimiento.estado`) optimizan el rendimiento de las consultas más comunes.

La base de datos semilla incluye más de 87 registros con datos del contexto farmacéutico latinoamericano: productos con nombres comerciales reales (Amoxilina 500mg, Ibuprofeno 400mg, Losartán 50mg, Metformina 850mg, Omeprazol 20mg), laboratorios reconocidos en la región, precios en bolivianos (Bs.), categorías en español (Analgésicos, Antibióticos, Antihipertensivos, Vitaminas) y fechas de vencimiento escalonadas para probar todos los estados de alerta. Los datos de pacientes y clientes incluyen nombres bolivianos y documentos de identidad (Cédula de Identidad, NIT) del contexto local.

El diagrama entidad-relación (DER) correspondiente está disponible en `Docs/DER.png` y documenta visualmente las 12 tablas, sus atributos, tipos de datos, claves y relaciones organizadas en paquetes funcionales.

**Validación de Integridad.** Las claves foráneas con `ON DELETE CASCADE` aseguran la consistencia referencial ante eliminaciones de registros padre. Los 22 endpoints de la API devuelven respuestas JSON consistentes con códigos HTTP estándar (200, 201, 400, 401, 403, 404, 409, 500) y manejo centralizado de errores mediante `@app.errorhandler(Exception)`. Cada endpoint incluye validación de datos de entrada con mensajes de error específicos en español.

**Pruebas.** El archivo `backend/test_app.py` contiene pruebas unitarias ejecutadas con pytest, cubriendo los endpoints críticos del sistema. Las pruebas se organizan en tres grupos: (1) autenticación: login exitoso con credenciales válidas, rechazo con credenciales inválidas, acceso denegado a ruta protegida sin token, cierre de sesión; (2) operaciones CRUD de productos: creación con datos válidos, consulta por ID y por nombre, actualización de precio y stock, rechazo de datos inválidos; (3) registro de ventas: venta exitosa con descuento de stock verificado, rechazo por stock insuficiente, rechazo por producto no encontrado. Las pruebas se ejecutan contra una base de datos SQLite en memoria para evitar efectos secundarios entre ejecuciones y garantizar reproducibilidad. Para ejecutarlas: `pytest backend/test_app.py -v`.

**Control de Versiones y GitHub.** El proyecto se gestionó con Git y GitHub con una estrategia de ramas simple: cada historia de usuario se desarrolló en una rama feature (ej: `feature/HU-22-login`, `feature/HU-04-consulta-medicamentos`), se integró mediante Pull Request y se fusionó a `main` tras aprobación del compañero. Se documentaron 12 Pull Requests fusionados durante el sprint, cada uno con su descripción de cambios y verificación de calidad. El repositorio público en GitHub ([https://github.com/manudev-desing/demofarmacia](https://github.com/manudev-desing/demofarmacia)) contiene el código fuente completo, documentación y scripts de configuración.

**Sprint Review.** La Sprint Review (documentada en `Docs/scrum/11_sprint_review.md`) se realizó el 24 de junio de 2026 con ambos miembros del equipo. La demo incluyó: inicio de sesión con credenciales de administrador, búsqueda de medicamentos por nombre parcial, creación y edición de productos en el catálogo, flujo completo de venta POS con validación de stock y cálculo automático de totales, y dashboard con 8 KPIs, alertas de vencimiento y top 10 de productos más vendidos. El Product Owner aprobó formalmente el incremento, declarando que las cinco historias cumplen con los criterios de aceptación y la Definition of Done.

**Retrospectiva.** La retrospectiva (`Docs/scrum/12_retrospective.md`) identificó tres categorías de acciones. *Start Doing:* implementar daily standups de 5 minutos, establecer política de ramas con Pull Requests obligatorios, escribir pruebas antes del desarrollo (TDD ligero) y documentar decisiones técnicas a medida que se toman. *Stop Doing:* trabajar en el mismo archivo sin coordinación, saltarse pruebas cuando se atrasa el cronograma y asumir interpretaciones sin consultar al otro. *Continue Doing:* división clara frontend/backend por persona, comunicación fluida por WhatsApp, uso de Trello para seguimiento y reuniones de planificación detalladas. El equipo se autoevaluó con un promedio de 4.3/5 en health check, destacando moral alta (5) y cumplimiento de plazos (5).

<div style="page-break-after: always;"></div>

# Conclusiones

El desarrollo del Sistema de Gestión para Farmacia Integración del Norte permite extraer las siguientes conclusiones:

**Primera.** El sistema cumple los objetivos planteados en el acta de constitución. Al finalizar el Sprint 1, la farmacia cuenta con una plataforma digital funcional que reemplaza los registros manuales de ventas, centraliza la información de inventario, automatiza las alertas de vencimiento y proporciona un dashboard con indicadores clave para la toma de decisiones.

**Segunda.** La metodología Scrum demostró ser adecuada para el contexto académico del proyecto. Las iteraciones cortas (sprints de dos semanas) permitieron entregar valor incremental, recibir retroalimentación temprana del docente y adaptar el alcance según la capacidad real del equipo (2 desarrolladores, 78 horas por sprint).

**Tercera.** La combinación de tecnologías simples (Flask, SQLite, JavaScript vanilla, Chart.js) resultó apropiada para el contexto de una PyME farmacéutica boliviana. La ausencia de dependencias externas costosas, la portabilidad de SQLite y el uso de Python como lenguaje del pensum minimizan la barrera de adopción y mantenimiento. La arquitectura cliente-servidor con API REST proporciona separación de capas clara que facilita la extensibilidad futura.

**Cuarta.** El sistema se vincula con el ODS 9 (Industria, innovación e infraestructura) al incorporar infraestructura tecnológica donde antes no existía, digitalizando procesos críticos y sentando las bases para innovaciones futuras como análisis predictivo de inventarios. La adopción de tecnologías accesibles (Flask, SQLite, JavaScript vanilla) y la priorización MoSCoW demostraron que la innovación en PyMEs no requiere grandes inversiones, sino soluciones ajustadas a la realidad del negocio (Budiarto & Nordin, 2024; González-Cruz et al., 2025). El caso de la Farmacia Integración del Norte ejemplifica cómo una microempresa boliviana puede dar el salto a la digitalización con recursos mínimos cuando se aplica una metodología disciplinada como Scrum y se seleccionan tecnologías apropiadas al contexto.

**Quinta.** El sistema contribuye al ODS 16 (Paz, justicia e instituciones sólidas) mediante la trazabilidad de sustancias controladas y la gobernanza de datos implementada. El registro de auditoría de movimientos de inventario (tabla `inventario` con usuario, fecha, tipo y motivo), el control de acceso basado en tres roles con autenticación JWT y la tabla dedicada a sustancias controladas (`sustancia_controlada` con datos de receta, paciente y médico prescriptor) constituyen mecanismos concretos de rendición de cuentas institucional (Kalkman et al., 2019). La capacidad de generar reportes de dispensación de psicotrópicos bajo demanda fortalece la posición de la farmacia frente a la autoridad sanitaria, reemplazando los cuadernos manuscritos por un registro digital trazable, auditable y resistente a alteraciones.

**Sexta.** El sistema contribuye a la sostenibilidad ambiental mediante la reducción de desperdicio farmacéutico. Las alertas automáticas de vencimiento (30 días de anticipación) permiten al administrador tomar acciones correctivas: devoluciones a proveedores, promociones de liquidación o donaciones, evitando que medicamentos caduquen en los estantes (Shashi, 2023). Esta funcionalidad, integrada en el dashboard y en el flujo de ventas, tiene un impacto directo en la reducción de residuos farmacéuticos.

**Séptima.** Como trabajo futuro, quedan identificadas las historias clasificadas como Could Have y Won't Have. Entre ellas destacan la facturación electrónica (requiere integración con API de autoridad tributaria), el soporte de código de barras (hardware externo), la aplicación móvil y los módulos avanzados de análisis predictivo basados en machine learning (Sultana et al., 2023). El diseño actual del sistema, con su arquitectura limpia y base de datos normalizada, facilita la incorporación de estas funcionalidades en iteraciones posteriores.

**Octava.** El sistema desarrollado tiene potencial de transferencia a otras farmacias comunitarias bolivianas y latinoamericanas que enfrentan problemas similares de gestión manual. La combinación de tecnologías de costo cero (Flask, SQLite, JavaScript vanilla) y la metodología Scrum documentada constituyen un modelo replicable para la digitalización de microempresas farmacéuticas en contextos de recursos limitados. El código fuente está disponible públicamente en GitHub para su adopción y mejora colaborativa.

**Nota sobre la defensa oral.** De acuerdo con los lineamientos de la asignatura, la defensa oral es OBLIGATORIA para validar la autoría del trabajo. El docente, Requena Llorentty Jimmy Nataniel, podrá formular preguntas a cualquier integrante del equipo sobre cualquier aspecto del informe, incluyendo metodología Scrum, arquitectura, modelo de datos, endpoints API, lógica de negocio y decisiones de priorización MoSCoW.

<div style="page-break-after: always;"></div>

# Referencias

Budiarto, D. S., & Nordin, N. (2024). Technology transformation, innovation, and digital economy development in developing countries: A systematic literature review. *Journal of Telecommunications and the Digital Economy*, *12*(1), 148–171. https://doi.org/10.18080/jtde.v12n1.802

Clegg, D., & Barker, R. (1994). *Case Method Fast-Track: A RAD Approach*. Addison-Wesley.

Cohn, M. (2004). *User Stories Applied: For Agile Software Development*. Addison-Wesley.

González-Cruz, T., Clemente-Almendros, J.-A., Castillo-Martínez, J.-C., & Díaz-Pelaez, A. (2025). Linking environmental sustainability, digital transformation, and innovation: Evidence from micro-enterprises and SMEs. *Journal of Innovation & Knowledge*, *10*(6), 100849. https://doi.org/10.1016/j.jik.2025.100849

Kalkman, S., Mostert, M., Gerlinger, C., van Delden, J. J. M., & van Thiel, G. J. M. W. (2019). Responsible data sharing in international health research: A systematic review of principles and norms. *BMC Medical Ethics*, *20*, 21. https://doi.org/10.1186/s12910-019-0359-9

Nwoba, A. C., Donbesuur, F., Olabode, O., Adefe, K., Adusei, C., & Adeola, O. (2025). Institutional stimulus and firm innovativeness: Examining the roles of digital technologies adoption and inbound openness. *R&D Management*, *55*(5), 1533–1545. https://doi.org/10.1111/radm.12772

Schwaber, K., & Sutherland, J. (2020). *The Scrum Guide: The Definitive Guide to Scrum: The Rules of the Game*. https://scrumguides.org/

Shashi, M. (2023). Sustainable digitalization in pharmaceutical supply chains using theory of constraints: A qualitative study. *Sustainability*, *15*(11), 8752. https://doi.org/10.3390/su15118752

Sultana, A., Maseera, R., Rahamanulla, A., & Misiriya, A. (2023). Emerging of artificial intelligence and technology in pharmaceuticals: Review. *Future Journal of Pharmaceutical Sciences*, *9*, 65. https://doi.org/10.1186/s43094-023-00517-w

<div style="page-break-after: always;"></div>

# Anexos

## Anexo A: Diagrama Entidad-Relación (DER)

El diagrama entidad-relación del sistema está disponible en `Docs/DER.png` (generado desde `Docs/DER.puml`). Modela las 12 tablas de la base de datos con sus atributos, tipos de datos, claves primarias (PK), claves foráneas (FK) y relaciones. El diagrama está organizado en cuatro paquetes funcionales representados con distintos colores:

- **Catálogo** (verde): `categoria` y `producto`, con relación 1:N donde cada categoría contiene múltiples productos.
- **Actores** (azul): `usuario`, `cliente` y `proveedor`, entidades que interactúan con el sistema.
- **Transacciones** (naranja): `venta`, `detalle_venta`, `compra` y `detalle_compra`, con composiciones fuerte-débil entre cabeceras y detalles.
- **Control** (rojo): `inventario`, `alerta_vencimiento` y `sustancia_controlada`, tablas de auditoría y cumplimiento legal.

El diagrama incluye las restricciones CHECK sobre columnas como `rol` en usuario y `tipo_movimiento` en inventario, así como las restricciones UNIQUE sobre `producto.codigo_barras`. Las líneas de relación indican multiplicidad (1:N o N:M resuelta) y el tipo de cascada configurado. El diagrama fue generado desde el archivo fuente `Docs/DER.puml` utilizando PlantUML, lo que permite regenerarlo automáticamente ante cambios en el esquema de base de datos y mantener la documentación sincronizada con la implementación.

## Anexo B: Diagrama de Casos de Uso

El diagrama de casos de uso (`Docs/diagrama_casos_uso.png`) modela los requisitos funcionales del sistema con 2 actores principales y 10 casos de uso:

- **Actor Farmacéutico:** responsable de las operaciones de mostrador. Sus casos de uso incluyen registrar venta (con validación de stock y cálculo automático), consultar medicamento por nombre o código, y registrar venta de sustancia controlada con datos de receta obligatorios.
- **Actor Administrador:** responsable de la gestión global del sistema. Sus casos de uso incluyen gestionar inventario (altas, bajas, ajustes), registrar entrada de productos, gestionar el catálogo de productos (CRUD completo), gestionar usuarios del sistema, gestionar compras a proveedores, generar reportes de ventas, generar reportes de stock mínimo y visualizar alertas de vencimiento en el dashboard.
- **Relaciones:** Se modelaron relaciones de inclusión (`<<include>>`) entre casos de uso complejos, como la verificación de stock antes de registrar una venta, y relaciones de extensión (`<<extend>>`) para el registro de sustancias controladas como flujo alternativo dentro del registro de venta estándar.

El diagrama incluye también el actor secundario Sistema de Alertas, que actúa como iniciador de los casos de uso de generación de alertas de vencimiento y notificaciones de stock crítico.

## Anexo C: Diagrama de Clases

El diagrama de clases (`Docs/diagrama_clases.png`) modela la estructura estática del sistema con 12 clases de entidad que corresponden a las tablas de la base de datos. Las relaciones modeladas incluyen:

- **Asociaciones 1:N** entre Categoría y Producto, Usuario y Venta, Cliente y Venta, Proveedor y Compra.
- **Composiciones** entre Venta y DetalleVenta (una venta contiene uno o más detalles que no existen sin la venta), y entre Compra y DetalleCompra (misma relación).
- **Dependencias funcionales** entre los módulos de inventario y ventas (la venta descuenta stock), entre alertas y productos (las alertas consultan fechas de vencimiento), y entre sustancias controladas y ventas (el registro de psicotrópicos depende de la venta).

## Anexo D: Esquema de Base de Datos

El archivo `backend/schema.sql` contiene la definición completa del esquema con las 12 tablas, incluyendo tipos de datos, restricciones CHECK, claves foráneas con ON DELETE CASCADE, restricciones UNIQUE e índices. El esquema fue diseñado siguiendo los principios de normalización hasta tercera forma normal (3FN), garantizando la mínima redundancia y la máxima integridad de los datos. A continuación se reproduce el esquema principal:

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
    codigo_barras TEXT UNIQUE,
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
    rol TEXT NOT NULL CHECK (rol IN ('farmaceutico', 'administrador', 'auxiliar')),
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

CREATE TABLE detalle_venta (
    id_detalle INTEGER PRIMARY KEY,
    id_venta INTEGER NOT NULL,
    id_producto INTEGER NOT NULL,
    cantidad INTEGER NOT NULL CHECK (cantidad > 0),
    precio_unitario REAL NOT NULL,
    subtotal REAL,
    FOREIGN KEY (id_venta) REFERENCES venta(id_venta) ON DELETE CASCADE,
    FOREIGN KEY (id_producto) REFERENCES producto(id_producto)
);

CREATE TABLE compra (
    id_compra INTEGER PRIMARY KEY,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    total REAL,
    id_usuario INTEGER NOT NULL,
    id_proveedor INTEGER NOT NULL,
    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario),
    FOREIGN KEY (id_proveedor) REFERENCES proveedor(id_proveedor)
);

CREATE TABLE detalle_compra (
    id_detalle INTEGER PRIMARY KEY,
    id_compra INTEGER NOT NULL,
    id_producto INTEGER NOT NULL,
    cantidad INTEGER NOT NULL CHECK (cantidad > 0),
    precio_unitario REAL NOT NULL,
    subtotal REAL,
    FOREIGN KEY (id_compra) REFERENCES compra(id_compra) ON DELETE CASCADE,
    FOREIGN KEY (id_producto) REFERENCES producto(id_producto)
);

CREATE INDEX idx_producto_nombre ON producto(nombre);
CREATE INDEX idx_venta_fecha ON venta(fecha);
CREATE INDEX idx_alerta_estado ON alerta_vencimiento(estado);
CREATE INDEX idx_inventario_producto ON inventario(id_producto);
```

## Anexo E: Endpoints Principales de la API

Los endpoints más relevantes de la API REST:

| Endpoint | Método | Función |
|----------|--------|---------|
| `/api/ventas` | POST | Registra una venta con validación de stock, control de sustancias controladas y generación de alertas de vencimiento |
| `/api/dashboard/kpis` | GET | Retorna 8 KPIs del dashboard en un solo llamado |
| `/api/productos/vencimientos` | GET | Lista productos con fecha de vencimiento y días restantes, ordenados por urgencia |
| `/api/reportes/stock-minimo` | GET | Reporte de productos críticos ordenados por diferencia stock mínimo |
| `/api/inventario/ajuste` | POST | Ajuste manual de inventario con registro de auditoría (usuario, fecha, motivo) |
| `/api/register` | POST | Registro de nuevos usuarios del sistema (solo administradores) |
| `/api/productos` | GET | Listado de productos con filtros opcionales por categoría, nombre y estado |

## Anexo F: Capturas del Dashboard

El dashboard del sistema (pantalla principal de la SPA) despliega los siguientes componentes visuales:

1. **Barra de navegación superior** con enlaces a Dashboard, Productos, Ventas, Inventario y Compras, más indicador de usuario logueado y botón de cierre de sesión. Los enlaces se resaltan según la sección activa mediante CSS.
2. **KPIs en tarjetas** con 8 indicadores organizados en una grilla responsive de 4 columnas en desktop y 2 en tablet. Cada tarjeta incluye icono representativo, valor numérico grande, etiqueta descriptiva y código de color de estado (verde/amarillo/rojo).
3. **Panel de alertas de vencimiento** con tabla de productos próximos a vencer, codificados por color (rojo ≤7 días, amarillo ≤30 días). Incluye columnas: producto, lote, fecha de vencimiento, días restantes y acción sugerida.
4. **Panel de productos más vendidos** con gráfico de barras horizontal (Chart.js) mostrando el top 10 de los últimos 30 días, con nombre del producto y cantidad vendida.
5. **Footer** con información de la farmacia, versión del sistema y enlace al repositorio GitHub.

Las capturas de pantalla del sistema funcional están disponibles en `Docs/screenshots/`: `login.png`, `dashboard.png`, `catalogo.png`, `venta.png` y `detalle_producto.png`.

## Anexo G: Documentos Scrum

Todos los documentos Scrum se encuentran en `Docs/scrum/` del repositorio. A continuación se describen los contenidos de cada archivo:

| Documento | Archivo | Contenido |
|-----------|---------|-----------|
| Roles Scrum | `01_roles.md` | Definición de roles, responsabilidades y justificación de asignación |
| Product Backlog (25 user stories) | `02_user_stories.md` | Lista completa de historias con formato, criterios de aceptación y prioridad |
| Planning Poker | `03_planning_poker.md` | Resultados de estimación por historia, divergencias y consensos alcanzados |
| Priorización MoSCoW | `04_moscow.md` | Clasificación de las 25 historias en las 4 categorías con justificación |
| Sprint 1 Backlog | `05_sprint_backlog.md` | Detalle de las 5 historias seleccionadas para el Sprint 1 con horas asignadas |
| Definition of Done | `06_dod.md` | 8 criterios de calidad para considerar una historia completa |
| Acta de Constitución | `07_acta_constitucion.md` | Project Charter con objetivos, alcance, tecnologías, ODS y ejes transversales |
| Sprint Review | `11_sprint_review.md` | Resultados de la demo, burndown chart, métricas del sprint y aceptación del PO |
| Sprint Retrospective | `12_retrospective.md` | Acciones Start/Stop/Continue, plan de acción y health check del equipo |

## Anexo H: Datos de Prueba y Repositorio

La base de datos incluye más de 87 registros de datos de prueba con nombres comerciales del contexto farmacéutico latinoamericano: marcas comercializadas en Bolivia y la región (Amoxilina, Ibuprofeno, Paracetamol, Losartán, Metformina, Omeprazol, entre otros), categorías en español (Analgésicos, Antibióticos, Antihipertensivos, Antiinflamatorios, Vitaminas) y datos de pacientes, clientes y proveedores con nombres y documentos de identidad bolivianos (Cédula de Identidad, NIT).

El script de carga (`backend/seed_db.py`) genera:
- **Usuarios preconfigurados:** Administrador Principal (admin), Farmacéutico Juan Pérez (farmaceutico), Auxiliar María García (auxiliar), cada uno con contraseña `farmacia123`.
- **Productos con fechas escalonadas:** incluyendo productos ya vencidos (para probar alertas), próximos a vencer en 7 y 30 días (para probar codificación por color), y productos con vigencia superior a 6 meses.
- **Productos controlados:** Al menos 3 productos marcados como `es_controlado = 1` para probar el flujo de sustancias controladas con exigencia de receta.
- **Transacciones históricas:** Ventas de los últimos 30 días con diferentes montos y productos para poblar los KPIs del dashboard y la tabla de más vendidos.

El repositorio completo del proyecto está disponible en GitHub:
[https://github.com/manudev-desing/demofarmacia](https://github.com/manudev-desing/demofarmacia)

<div style="page-break-after: always;"></div>

<p style="text-align: center; font-size: 0.9em; color: #666;">Documento elaborado como parte del proyecto final de la materia Sistemas de Información II, Universidad Privada Domingo Savio. Santa Cruz de la Sierra, Bolivia — Junio 2026.</p>
