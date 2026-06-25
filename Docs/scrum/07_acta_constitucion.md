# Acta de Constitución del Proyecto

## Datos Generales

| Campo | Detalle |
|-------|---------|
| **Nombre del proyecto** | Sistema de Gestión para Farmacia Integración del Norte |
| **Institución** | Universidad Privada Domingo Savio |
| **Carrera** | Ingeniería de Sistemas |
| **Materia** | Sistemas de Información II |
| **Docente** | Requena Llorentty Jimmy Nataniel |
| **Lugar y fecha** | Tarija, junio de 2026 |

---

## 1. Nombre del Proyecto

**Sistema de Gestión para Farmacia Integración del Norte**

---

## 2. Problema que Resuelve

La Farmacia Integración del Norte opera actualmente sin un sistema informático. Todos los procesos se registran de forma manual en libros físicos: ventas, inventario, compras y control de medicamentos. Esta metodología presenta problemas concretos:

- **Pérdida de conteo de existencias.** Los registros manuales no se actualizan en tiempo real, lo que genera discrepancias entre el inventario físico y lo anotado. El personal descubre faltantes o sobrantes solo al hacer inventarios periódicos, y no hay trazabilidad clara de dónde ocurrió el error.
- **Desconocimiento de productos próximos a vencer.** No existe un sistema de alertas. Los medicamentos vencidos se detectan al momento de la venta o al revisar físicamente los estantes, lo que representa pérdida económica y riesgo para los clientes.
- **Decisiones basadas en experiencia, no en datos.** El administrador decide qué productos reponer, cuáles descontinuar y cómo fijar precios basándose en su criterio personal, sin reportes que muestren tendencias de venta, rentabilidad por producto o rotación de inventario.
- **Dificultad en el control de sustancias controladas.** Los registros de psicotrópicos y estupefacientes se llevan en cuadernos separados, sin mecanismos que garanticen la integridad de la información ni la generación de reportes para la autoridad sanitaria.
- **Procesos lentos y propensos a error.** Una venta requiere buscar precios en listas impresas, calcular totales a mano y registrar la transacción en el libro de ventas. El proceso toma varios minutos y está expuesto a errores aritméticos.

El sistema propuesto sustituye los registros manuales por una plataforma digital que centraliza la información, automatiza cálculos y alertas, y proporciona datos confiables para la toma de decisiones.

---

## 3. Usuarios Objetivo

| Tipo de Usuario | Cantidad | Descripción |
|-----------------|----------|-------------|
| **Farmacéuticos (operadores de mostrador)** | 3 | Atienden al público por turnos. Registrarán ventas, consultarán stock y recibirán alertas. Necesitan una interfaz rápida e intuitiva. |
| **Administrador (gerente)** | 1 | Supervisa la operación, gestiona compras, administra usuarios, revisa reportes y KPIs. Requiere acceso a dashboard y reportes consolidados. |
| **Clientes** | Público general | Beneficiarios indirectos. Recibirán facturación correcta, atención más rápida y acceso a productos no vencidos. |

---

## 4. Funcionalidades Principales

### Módulo de Autenticación y Seguridad
- Inicio de sesión con credenciales (usuario y contraseña).
- Control de acceso basado en roles (administrador, farmacéutico).
- Protección de rutas del sistema.

### Módulo de Ventas
- Registro de ventas con selección de productos, cantidades y cálculo automático de totales.
- Generación de comprobante de venta.
- Consulta de historial de ventas por fecha, producto o cliente.

### Módulo de Inventario
- Catálogo de productos con código, descripción, precio, laboratorio, lote, fecha de vencimiento y stock actual.
- Control de entradas y salidas de inventario.
- Alertas automáticas de stock mínimo y productos próximos a vencer.

### Módulo de Compras
- Registro de órdenes de compra a proveedores.
- Actualización automática del inventario al recibir mercadería.
- Historial de compras por proveedor y producto.

### Módulo de Reportes
- Reporte de stock actual y productos críticos.
- Reporte de ventas por período, producto y vendedor.
- Exportación de reportes (formato a definir).

### Dashboard de KPIs
- Indicadores visuales en tiempo real: ventas del día, productos más vendidos, nivel de stock general, alertas activas.
- Gráficos interactivos con Chart.js.

### Módulo de Sustancias Controladas
- Registro especial para psicotrópicos y estupefacientes con campos adicionales (número de receta, datos del médico, datos del paciente).
- Numeración correlativa de transacciones.
- Reporte para presentación ante autoridades sanitarias.

### Gestión de Usuarios
- Administración de cuentas de usuario (crear, modificar, desactivar).
- Asignación de roles y permisos.

---

## 5. Tecnologías Seleccionadas

| Componente | Tecnología | Justificación |
|------------|------------|---------------|
| **Backend** | Python 3 + Flask (API REST) | Python es el lenguaje principal del pensum. Flask es ligero, flexible y permite construir APIs REST de forma rápida y con una curva de aprendizaje baja. |
| **Base de datos** | SQLite | Base de datos embebida que no requiere servidor separado. Suficiente para el volumen de datos de una farmacia pequeña. Portabilidad y facilidad de configuración. |
| **Frontend** | HTML5 + CSS3 + JavaScript vanilla | Stack estándar de la web. Sin dependencias de frameworks pesados. El conocimiento de JavaScript vanilla es parte de la formación académica. |
| **Dashboard** | Chart.js | Librería de gráficos liviana, fácil de integrar con JavaScript vanilla y que cubre las necesidades de visualización de KPIs. |
| **Control de versiones** | Git + GitHub | Estándar de la industria. Permite trabajo colaborativo, trazabilidad de cambios y respaldo remoto del código. |
| **Gestión del proyecto** | Trello | Tablero Scrum para seguimiento de sprints, tareas y backlog. Herramienta accesible y de uso gratuito. |

### Arquitectura General

```
Cliente (Browser)
    ↕ HTTP (JSON)
API REST (Flask)
    ↕ SQLAlchemy
SQLite Database
```

La comunicación entre frontend y backend se realiza mediante peticiones HTTP asíncronas (fetch API). El backend expone endpoints REST que procesan la lógica de negocio y persisten los datos en SQLite a través de SQLAlchemy como ORM.

---

## 6. Cronograma de Sprints

El proyecto se desarrolla en 3 sprints de 2 semanas cada uno, siguiendo la metodología Scrum.

### Sprint 1 (Semanas 1-2): Fundaciones

**Objetivo:** Construir la base del sistema con las funcionalidades esenciales operativas.

| Tarea | Duración |
|-------|----------|
| Configuración del proyecto (Flask, SQLite, estructura de directorios) | 2 días |
| Diseño de base de datos: modelo entidad-relación | 2 días |
| Implementación de autenticación (login/logout, roles) | 2 días |
| CRUD de productos (catálogo) | 2 días |
| Registro de ventas (funcionalidad básica) | 2 días |
| Dashboard básico con indicadores principales | 2 días |
| Pruebas internas y correcciones | 2 días |

**Entregable:** Sistema con autenticación, catálogo de productos funcional, registro básico de ventas y dashboard inicial.

### Sprint 2 (Semanas 3-4): Inventario y Reportes

**Objetivo:** Completar la gestión de inventario, compras y reportes operativos.

| Tarea | Duración |
|-------|----------|
| Control de inventario (entradas, salidas, ajustes) | 3 días |
| Alertas de stock mínimo y vencimiento | 2 días |
| Módulo de compras (órdenes, recepción) | 2 días |
| Reportes de stock y ventas | 2 días |
| Dashboard completo con Chart.js | 2 días |
| Pruebas internas y correcciones | 3 días |

**Entregable:** Sistema con inventario completo, alertas activas, módulo de compras funcional, reportes exportables y dashboard completo.

### Sprint 3 (Semanas 5-6): Sustancias Controladas y Refinamiento

**Objetivo:** Implementar el control de sustancias controladas, gestión de usuarios y realizar las pruebas finales.

| Tarea | Duración |
|-------|----------|
| Módulo de sustancias controladas | 3 días |
| Gestión de usuarios (CRUD completo) | 2 días |
| Refinamiento de interfaz de usuario | 2 días |
| Pruebas de integración y regresión | 2 días |
| Corrección de errores | 2 días |
| Preparación de documentación y entrega | 1 día |

**Entregable:** Sistema completo y funcional con todos los módulos operativos, documentación técnica y manual de usuario.

---

## 7. Ejes Transversales

### Emprendedurismo Responsable

El proyecto no se limita a resolver un problema técnico; busca fortalecer un emprendimiento local mediante la incorporación de tecnología accesible. La Farmacia Integración del Norte es un negocio familiar que, con este sistema, podrá tomar decisiones informadas, reducir pérdidas por vencimientos y optimizar su operación diaria. El sistema se desarrolla con conciencia del presupuesto limitado de una microempresa, priorizando tecnologías gratuitas y de bajo costo de mantenimiento.

### Tecnologías Emergentes e Inteligencia Artificial

Aunque el alcance del proyecto se centra en un sistema de gestión transaccional, se contempla una base de datos estructurada que, en el mediano plazo, pueda alimentar herramientas de análisis predictivo. La información histórica de ventas y rotación de inventario que genere el sistema podrá utilizarse para pronosticar demanda, optimizar pedidos a proveedores y detectar patrones de consumo mediante técnicas de machine learning. El diseño del modelo de datos considera esta proyección, con campos normalizados que faciliten futuras integraciones.

---

## 8. ODS Vinculados

### ODS 8: Trabajo Decente y Crecimiento Económico

El sistema contribuye a la eficiencia operativa de la farmacia, reduciendo pérdidas por productos vencidos y optimizando la gestión de inventario. Esto se traduce en mayor rentabilidad del negocio y, por ende, en la posibilidad de generar empleos de calidad. La digitalización de procesos libera al personal de tareas administrativas repetitivas, permitiéndoles enfocarse en la atención al cliente y en actividades de mayor valor.

**Metas ODS 8 vinculadas:**
- Meta 8.2: Lograr niveles más altos de productividad económica mediante la diversificación, la modernización tecnológica y la innovación.
- Meta 8.3: Promover políticas orientadas al desarrollo que apoyen las actividades productivas, la creación de empleo decente y el emprendimiento.

### ODS 9: Industria, Innovación e Infraestructura

El proyecto representa la incorporación de infraestructura tecnológica en un negocio que operaba con métodos analógicos. La implementación de un sistema de información formal constituye una innovación incremental que moderniza la operación y sienta las bases para futuras mejoras tecnológicas. Se promueve el acceso a la tecnología como herramienta de desarrollo empresarial.

**Metas ODS 9 vinculadas:**
- Meta 9.5: Aumentar la investigación científica y mejorar la capacidad tecnológica de los sectores industriales.
- Meta 9.c: Aumentar el acceso a las tecnologías de la información y las comunicaciones.

### ODS 17: Alianzas para Lograr los Objetivos

El proyecto se desarrolla en el marco de la alianza entre la Universidad Privada Domingo Savio y el sector empresarial local. Los estudiantes aplican sus conocimientos en un caso real, la farmacia recibe una solución tecnológica que de otro modo no podría costear, y la universidad fortalece su vínculo con la comunidad. Esta colaboración tripartita refleja el espíritu del ODS 17.

**Metas ODS 17 vinculadas:**
- Meta 17.16: Mejorar la Alianza Mundial para el Desarrollo Sostenible, complementada por alianzas entre múltiples interesados.
- Meta 17.17: Fomentar y promover la constitución de alianzas eficaces en las esferas pública, público-privada y de la sociedad civil.

---

## 9. Equipo y Roles

Para consultar la matriz detallada de roles, responsabilidades y perfil de cada miembro del equipo, véase el documento:

**[01_roles.md](./01_roles.md)**

### Resumen del Equipo

| Miembro | Rol Principal |
|---------|---------------|
| **Delsy Noelia Cuellar Chung** | Product Owner / Frontend Developer |
| **Freddy Emmanuel Ponce** | Scrum Master / Backend Developer / Tester |

### Estructura de Participación

- **Delsy Noelia Cuellar Chung:** Representa al cliente (administrador de la farmacia), define requisitos y prioriza el backlog. Desarrolla los componentes frontend del sistema, incluyendo la interfaz de usuario, los formularios y la integración con Chart.js para el dashboard.
- **Freddy Emmanuel Ponce:** Facilita las ceremonias Scrum, elimina impedimentos y asegura que el equipo siga la metodología. Desarrolla la API REST en Flask, modela la base de datos, implementa la lógica de negocio y realiza las pruebas del sistema.

Ambos miembros participan en la definición del backlog, las estimaciones, las revisiones y las retrospectivas. La colaboración es permanente y las responsabilidades se ajustan según las necesidades de cada sprint.

---

## 10. Firmas

| Rol | Nombre | Firma |
|-----|--------|-------|
| **Product Owner / Desarrolladora Frontend** | Delsy Noelia Cuellar Chung | |
| **Scrum Master / Desarrollador Backend** | Freddy Emmanuel Ponce | |
| **Docente** | Requena Llorentty Jimmy Nataniel | |

---

**Lugar y fecha:** Tarija, junio de 2026

---

*Documento elaborado como parte del proyecto final de la materia Sistemas de Información II, Universidad Privada Domingo Savio.*
