# Sprint 3 Backlog

## Sprint Info
- **Duration**: 2 semanas
- **Team**: Delsy Cuellar + Freddy Ponce
- **Velocity**: 46 SP | **Hours**: ~99h (capacidad: 80h)
- **Tech**: Flask + SQLite + HTML/CSS/JS vanilla
- **Prerequisito**: Sprint 1 + Sprint 2 completos

## Sprint Goal
> Completar el sistema: proveedores, usuarios/roles, reportes de ventas e inventario, órdenes de compra y cumplimiento normativo (sustancias controladas)

> ⚠️ **46 SP en 80h es inviable sin priorización.** HU-20 y HU-21 son Could Have (baja prioridad MoSCoW). Sin ellas: 33 SP, ~75h — factible.

---

### HU-25: Gestionar Proveedores (Freddy) — 2 SP, 5h 🟡 Should Have

| ID | Task | h |
|----|------|---|
| T-089 | Schema DB: tabla `proveedores` (id, ruc, razon_social, direccion, telefono, email, contacto, activo) | 1 |
| T-090 | Endpoints CRUD: GET /api/proveedores (?search=, ?activo=), POST (validar RUC único), PUT, PATCH toggle | 3 |
| T-091 | Página proveedores: tabla (ruc, razón social, teléfono, estado) + búsqueda + formulario crear/editar | 2 |
| T-092 | Test: crear, editar, desactivar, RUC duplicado rechazado, búsqueda | 1 |

---

### HU-18: Crear Usuario del Sistema (Delsy) — 3 SP, 8h 🟡 Should Have

| ID | Task | h |
|----|------|---|
| T-093 | Actualizar tabla `users`: columnas nombre_completo, email, activo (si no existen) | 1 |
| T-094 | Endpoints: GET /api/usuarios (admin only), POST (validar email/username único, password ≥8 chars) | 3 |
| T-095 | Endpoints: PUT /api/usuarios/<id> (editar), PATCH toggle (activar/desactivar) | 2 |
| T-096 | Página usuarios: tabla (nombre, email, username, rol, estado) + formulario crear/editar con dropdown rol | 2 |
| T-097 | Validación client-side password (min 8 chars, confirmación) + test integral | 2 |

---

### HU-19: Gestionar Roles y Permisos (Freddy) — 3 SP, 6h 🟡 Should Have

| ID | Task | h |
|----|------|---|
| T-098 | Tabla auditoría `cambios_rol` (id, usuario_id, rol_anterior, rol_nuevo, cambiado_por, fecha) | 1 |
| T-099 | Middleware: bloquear usuarios desactivados en login + rechazar requests mid-session | 2 |
| T-100 | Dropdown "Cambiar Rol" + modal confirmación en lista usuarios; registrar cambio en auditoría | 1 |
| T-101 | Mostrar historial cambios_rol en vista detalle usuario | 1 |
| T-102 | Test: cambiar rol, auditoría registrada, desactivado bloqueado, rutas admin protegidas | 1 |

---

### HU-12: Reporte de Ventas por Período (Delsy) — 5 SP, 12h 🟡 Should Have

| ID | Task | h |
|----|------|---|
| T-103 | Endpoint GET /api/reportes/ventas-periodo (?fecha_desde=, ?fecha_hasta=): total_ventas, monto_total, ticket_promedio, desglose por método pago | 3 |
| T-104 | Endpoint GET /api/reportes/ventas-periodo/detalle (lista completa transacciones) + GET export (CSV) | 2 |
| T-105 | Página reporte: date range picker + tarjetas resumen (ventas, monto, ticket promedio) | 2 |
| T-106 | Sección desglose método pago (tabla) + tabla detalle transacciones + botón exportar | 3 |
| T-107 | Test: rango válido, rango vacío, resumen coincide con DB, export descarga | 2 |

---

### HU-13: Reporte de Ventas por Producto (Freddy) — 5 SP, 12h 🟡 Should Have

| ID | Task | h |
|----|------|---|
| T-108 | Endpoint GET /api/reportes/ventas-producto (?fecha_desde=, ?fecha_hasta=): agrupado por producto (cantidad_vendida, ingreso_total, % del total) | 3 |
| T-109 | Endpoint GET /api/reportes/ventas-producto/top?n= (top N) + GET export (CSV) | 2 |
| T-110 | Página reporte: date range + tabla (producto, cantidad, ingreso, %) + ordenamiento | 2 |
| T-111 | Gráfico barras horizontal top 10 productos (Chart.js o CSS bars vanilla) | 2 |
| T-112 | Test: agregación correcta, % suman ~100%, filtro fecha funciona, export | 2 |

---

### HU-14: Reporte de Stock Mínimo (Delsy) — 5 SP, 10h 🟡 Should Have

| ID | Task | h |
|----|------|---|
| T-113 | Endpoint GET /api/reportes/stock-minimo (productos con stock_actual < stock_minimo; incluir diferencia, proveedor) | 2 |
| T-114 | Endpoint GET /api/reportes/stock-minimo/export (CSV) | 1 |
| T-115 | Página reporte: tabla (producto, stock_actual, stock_minimo, déficit, última entrada) | 2 |
| T-116 | Indicador visual: fila roja si stock=0, amarilla si bajo mínimo; botón "Generar Orden de Compra" → pre-llenar HU-16 | 2 |
| T-117 | Test: productos correctos, cambios stock reflejados, export, link a orden compra | 2 |

---

### HU-16: Registrar Orden de Compra (Freddy) — 5 SP, 12h 🟡 Should Have

| ID | Task | h |
|----|------|---|
| T-118 | Schema DB: `ordenes_compra` (id, proveedor_id, fecha, total, estado, usuario_id) + `orden_compra_detalles` (id, orden_id, producto_id, cantidad_solicitada, precio_unitario) | 2 |
| T-119 | Endpoint POST /api/ordenes-compra (proveedor_id + items[]); GET /api/ordenes-compra (?estado=) | 3 |
| T-120 | Endpoint PUT /api/ordenes-compra/<id> (editar solo si estado='pendiente') | 1 |
| T-121 | Página orden compra: selector proveedor + líneas producto dinámicas (búsqueda + agregar) | 3 |
| T-122 | Cálculo automático total + badge estado (Pendiente/Recibida/Completada) + botón editar | 1 |
| T-123 | Test: crear orden, editar pendiente, rechazar edición en recibida/completada, total correcto | 2 |

---

### HU-17: Confirmar Recepción de Compra (Delsy) — 5 SP, 10h 🟡 Should Have

| ID | Task | h |
|----|------|---|
| T-124 | Endpoint PATCH /api/ordenes-compra/<id>/recibir (cambia estado a 'recibida') | 1 |
| T-125 | Auto-crear entrada de inventario desde items de orden (con inputs lote + fecha_vencimiento); cambiar estado a 'completada' | 3 |
| T-126 | Modal/página recepción: muestra items orden, agrega lote + vencimiento por línea, botón confirmar | 2 |
| T-127 | Validar lote + fecha_vencimiento obligatorios; mostrar timeline Pendiente → Recibida → Completada | 1 |
| T-128 | Test: recibir orden, entrada creada, stock actualizado, lote registrado, flujo estados completo | 2 |

---

### HU-20: Venta de Sustancia Controlada (Freddy) — 8 SP, 14h 🔵 Could Have

| ID | Task | h |
|----|------|---|
| T-129 | Columna `es_controlado` boolean en `medicamentos` (default false) + toggle en form crear/editar | 1 |
| T-130 | Campos comprador en venta (nombre_comprador, documento, direccion) cuando incluye controlados | 2 |
| T-131 | Actualizar POST /api/ventas: si item es controlado → exigir datos comprador, rechazar si faltan | 3 |
| T-132 | Validar formato documento, campos obligatorios antes de permitir continuar venta | 2 |
| T-133 | Modal captura datos comprador en flujo POS (aparece al agregar producto controlado) | 2 |
| T-134 | Registrar venta controlado en tabla/reporte separado para trazabilidad | 2 |
| T-135 | Test: venta controlado con/sin datos, no-controlado omite modal, trazabilidad correcta | 2 |

---

### HU-21: Reporte de Sustancias Controladas (Delsy) — 5 SP, 10h 🔵 Could Have

| ID | Task | h |
|----|------|---|
| T-136 | Endpoint GET /api/reportes/controlados (?mes=, ?anio=): listar ventas controlados del período | 2 |
| T-137 | Incluir: producto, cantidad, lote, datos_comprador, fecha_venta en reporte | 1 |
| T-138 | Endpoint GET /api/reportes/controlados/export (PDF o CSV, formato compatible DIGEMID) | 3 |
| T-139 | Página reporte: selector mes/año + tabla resultados con datos comprador inline | 2 |
| T-140 | Botón "Exportar" (PDF/CSV) + test: filtro período, datos correctos, mes vacío muestra estado vacío | 2 |

---

## Sprint Summary

| User Story | SP | h | Assignee | Prioridad |
|------------|----|---|----------|-----------|
| HU-25: Proveedores | 2 | 5 | Freddy | Must Have |
| HU-18: Crear Usuario | 3 | 8 | Delsy | Should Have |
| HU-19: Roles y Permisos | 3 | 6 | Freddy | Should Have |
| HU-12: Reporte Ventas Período | 5 | 12 | Delsy | Should Have |
| HU-13: Reporte Ventas Producto | 5 | 12 | Freddy | Should Have |
| HU-14: Reporte Stock Mínimo | 5 | 10 | Delsy | Should Have |
| HU-16: Orden de Compra | 5 | 12 | Freddy | Should Have |
| HU-17: Recepción Compra | 5 | 10 | Delsy | Should Have |
| HU-20: Venta Controlada | 8 | 14 | Freddy | 🔵 Could Have |
| HU-21: Reporte Controlados | 5 | 10 | Delsy | 🔵 Could Have |
| **Total** | **46** | **99** | | |
| **Sin Could Have** | **33** | **75** | | ✅ factible |

### Plan de capacidad

- **Must-do** (8 historias, 33 SP, 75h): factible en 80h con 5h buffer
- **Stretch** (HU-20 + HU-21, 13 SP, 24h): solo si Sprint 3 va adelantado al día 7
- **Decisión día 7**: si < 40h completadas → diferir HU-20/HU-21 a release futura

### Dependencias
- T-089 (proveedores table) → requerido por T-118 (ordenes_compra FK)
- T-118 (ordenes schema) → requerido por T-124 (recibir orden)
- T-093 (users update) → requerido por T-096 (usuarios UI)
- HU-16 (orden compra) → requerido por HU-17 (recepción compra)
- Sprint 1 auth completo → requerido por HU-18/HU-19 (user management)

### Riesgos
| Riesgo | Mitigación |
|--------|-----------|
| 99h estimado vs 80h capacidad | HU-20/HU-21 diferibles; simplificar exports a CSV |
| PDF generación (reportlab/weasyprint) | Usar CSV para todos los exports; PDF solo si requerido explícitamente |
| DIGEMID compliance (HU-20/HU-21) | Investigar requisitos formato día 1; diferir si no hay claridad |
| User/role management rompe auth existente | Columnas nullable primero; test full auth flow tras cada cambio schema |
| Orden compra → entrada automation bugs | Usar transacciones DB; test rollback en fallo parcial |
