# Sprint 1 Backlog

## Sprint Info
- **Duration**: 2 semanas
- **Team**: Delsy Cuellar + Freddy Ponce
- **Velocity**: 28 SP | **Hours**: ~68h (capacidad: 80h)
- **Tech**: Flask + SQLite + HTML/CSS/JS vanilla

## Sprint Goal
> Núcleo del sistema: autenticación, consulta de medicamentos (nombre y código de barras), catálogo CRUD, registro de ventas y dashboard con KPIs

---

### HU-22: Iniciar Sesión (Freddy) — 3 SP, 12h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-001 | Setup Flask: estructura, config, virtualenv, requirements.txt | 2 |
| T-002 | Schema DB: tabla `users` (id, username, password_hash, rol, created_at) | 1 |
| T-003 | Modelo User + password hashing (werkzeug.security) | 2 |
| T-004 | Ruta POST /login + GET /logout (session management) | 3 |
| T-005 | Página login (HTML + CSS + JS vanilla) | 2 |
| T-006 | Decorator `@login_required` para rutas protegidas | 1 |
| T-007 | Test: flujo login, credenciales inválidas, sesión expirada, rutas protegidas | 1 |

---

### HU-04: Consultar Medicamento por Nombre (Delsy) — 2 SP, 8h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-008 | Schema DB: tabla `medicamentos` (id, nombre, descripcion, presentacion, laboratorio, precio, stock, lote, fecha_vencimiento) | 2 |
| T-009 | Modelo Medicamento + queries (get_by_id, search_by_name con LIKE) | 3 |
| T-010 | Endpoint GET /api/medicamentos/search?q= (JSON) | 2 |
| T-011 | Página búsqueda: input search, tabla resultados (stock, precio, presentación, vencimiento) | 3 |
| T-012 | Vista detalle medicamento (info card completa) | 2 |
| T-013 | Test: búsqueda parcial, vacía, detalle carga correcto | 1 |

> **Subtotal HU-04: 13h** (estimación original conservada; tareas T-008/T-009 son schema + modelo compartido con HU-05/HU-24)

---

### HU-05: Consultar Medicamento por Código de Barras (Delsy) — 2 SP, 4h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-013a | Endpoint GET /api/medicamentos/codigo?barras= (consulta exacta por código) | 1 |
| T-013b | Input código de barras + soporte scanner en página de búsqueda | 2 |
| T-013c | Test: código existe, código inválido, código vacío, scanner simulado | 1 |

---

### HU-24: Catálogo de Productos CRUD (Freddy) — 5 SP, 12h 🟡 Should Have

| ID | Task | h |
|----|------|---|
| T-014 | Ruta POST /api/medicamentos (crear) + validación server-side | 3 |
| T-015 | Ruta PUT /api/medicamentos/<id> (editar) + validación | 2 |
| T-016 | Ruta DELETE /api/medicamentos/<id> (soft delete: activo=false) | 1 |
| T-017 | Página catálogo: tabla con todos los productos + acciones editar/eliminar | 3 |
| T-018 | Formulario crear/editar medicamento (modal) con validación client-side | 3 |
| T-019 | Validación código de barras único (backend + frontend) | 1 |
| T-020 | Test: crear, editar, eliminar, código duplicado, campos inválidos | 2 |

---

### HU-01: Registrar Venta (Freddy) — 8 SP, 16h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-021 | Schema DB: tablas `ventas` + `venta_detalles` (id, usuario_id, total, fecha; id, venta_id, medicamento_id, cantidad, precio_unitario) | 2 |
| T-022 | Modelo Venta + VentaDetalle con soporte transaccional | 3 |
| T-023 | Endpoint POST /api/ventas (recibe items[], auto-calc total, decrementa stock) | 4 |
| T-024 | Endpoints GET /api/ventas (listar) + GET /api/ventas/<id> (detalle) | 2 |
| T-025 | Página venta estilo POS: búsqueda producto, carrito, cantidades, total | 3 |
| T-026 | Validación stock suficiente antes de confirmar venta | 1 |
| T-027 | Vista confirmación + comprobante post-venta | 2 |
| T-028 | Test: venta normal, stock insuficiente, stock parcial, historial ventas | 2 |

---

### HU-23: Dashboard con KPIs (Delsy) — 8 SP, 16h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-029 | Endpoint GET /api/dashboard/resumen (ventas hoy, total productos, bajo stock, vencimientos próximos) | 3 |
| T-030 | Endpoint GET /api/dashboard/vencimientos (productos ≤30 días, ordenados por fecha) | 2 |
| T-031 | Endpoint GET /api/dashboard/ventas-recientes (últimas 10 ventas) | 1 |
| T-032 | Página dashboard: 4 tarjetas KPI (ventas día, productos, stock bajo, alertas) | 2 |
| T-033 | Componente mini-tabla ventas recientes | 2 |
| T-034 | Panel alertas vencimiento con color coding (rojo ≤7d, amarillo ≤30d) | 3 |
| T-035 | Auto-refresh dashboard (setInterval 60s o botón manual) | 1 |
| T-036 | Estilo responsive (CSS grid/flexbox) | 2 |
| T-037 | Test: KPIs coinciden con DB, fechas correctas, responsive | 2 |

---

## Sprint Summary

| User Story | SP | h | Assignee | Prioridad |
|------------|----|---|----------|-----------|
| HU-22: Login/Auth | 3 | 12 | Freddy | 🔴 Must Have |
| HU-04: Consultar Medicamento (nombre) | 2 | 13 | Delsy | 🔴 Must Have |
| HU-05: Consultar por Código de Barras | 2 | 4 | Delsy | 🔴 Must Have |
| HU-24: Catálogo Productos CRUD | 5 | 12 | Freddy | 🟡 Should Have |
| HU-01: Registrar Venta | 8 | 16 | Freddy | 🔴 Must Have |
| HU-23: Dashboard + KPIs | 8 | 16 | Delsy | 🔴 Must Have |
| **Total** | **28** | **73** | | |

> ⚠️ 73h estimadas vs 80h capacidad — 7h buffer para integración, fixes, code review.

### Dependencias
- T-008 (medicamentos schema) → requerido por T-014 (CRUD), T-013a (código barras)
- T-021 (ventas schema) → requerido por T-022 (modelo venta)
- T-004/T-006 (auth) → requerido por cualquier ruta protegida
- APIs deben existir antes que sus páginas frontend

### Riesgos
| Riesgo | Mitigación |
|--------|-----------|
| SQLite concurrencia en ventas | Modo WAL; test con escrituras simultáneas |
| Complejidad JS del POS | Reutilizar componente búsqueda de HU-04 |
| Scope creep dashboard KPIs | Limitar a 4 KPIs definidos |
| HU-04 y HU-05 comparten schema | Hacer T-008/T-009 primero para desbloquear ambas |
