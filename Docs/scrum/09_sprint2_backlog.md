# Sprint 2 Backlog

## Sprint Info
- **Duration**: 2 semanas
- **Team**: Delsy Cuellar + Freddy Ponce
- **Velocity**: 36 SP | **Hours**: ~81h (capacidad: 80h)
- **Tech**: Flask + SQLite + HTML/CSS/JS vanilla
- **Prerequisito**: Sprint 1 completo

## Sprint Goal
> Consolidar operaciones: inventario completo con ajustes y entradas, flujo de pago y anulación en ventas, alertas de vencimiento y reporte de caducidad

---

### HU-06: Visualizar Inventario Completo (Delsy) — 3 SP, 8h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-038 | Endpoint GET /api/inventario con filtros (?nombre=, ?laboratorio=, ?categoria=) y ordenamiento (?sort=, ?order=) | 3 |
| T-039 | Paginación (?page=, ?per_page=) | 1 |
| T-040 | Página inventario: tabla completa (nombre, código, stock, stock_mínimo, precio, vencimiento, laboratorio) | 2 |
| T-041 | Filtros (input nombre, dropdowns laboratorio/categoría) + ordenamiento por columna | 2 |
| T-042 | Endpoint GET /api/inventario/export (CSV) + botón descarga | 2 |
| T-043 | Test: filtros combinados, sort, paginación, CSV, inventario vacío | 2 |

---

### HU-07: Ajustar Stock Manualmente (Freddy) — 5 SP, 12h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-044 | Schema DB: tabla `ajustes_inventario` (id, producto_id, cant_antes, cant_despues, motivo, usuario_id, created_at) | 2 |
| T-045 | Endpoint POST /api/inventario/ajustar (producto_id, nueva_cantidad, motivo) con registro auditoría | 3 |
| T-046 | Validación stock no negativo + endpoint GET /api/inventario/ajustes?producto_id= | 2 |
| T-047 | Modal ajuste stock en página inventario: selector producto, input cantidad, dropdown motivo (merma/caducidad/error/otro) | 2 |
| T-048 | Historial ajustes visible en vista detalle producto | 1 |
| T-049 | Test: ajustar arriba/abajo, negativo rechazado, auditoría correcta, motivo obligatorio | 2 |

---

### HU-15: Configurar Stock Mínimo (Delsy) — 2 SP, 4h 🟡 Should Have

| ID | Task | h |
|----|------|---|
| T-050 | Columna `stock_minimo` en `medicamentos` (default 0); actualizar POST/PUT endpoints | 1 |
| T-051 | Input stock_minimo en formulario crear/editar producto + validación >= 0 | 1 |
| T-052 | Resaltar filas bajo stock en inventario (stock_actual ≤ stock_minimo → rojo) | 1 |
| T-053 | Test: set stock_minimo, actualizar, validación, resaltado visual | 1 |

---

### HU-09: Consultar Historial de Entradas (Freddy) — 2 SP, 5h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-054 | Endpoint GET /api/entradas con filtros (?fecha_desde=, ?fecha_hasta=, ?proveedor_id=) | 2 |
| T-055 | Endpoint GET /api/entradas/<id> detalle (cabecera + líneas + lotes) | 1 |
| T-056 | Página historial entradas: lista ordenada por fecha + filtros (date range, proveedor) | 2 |
| T-057 | Vista detalle entrada: productos, cantidades, lotes, vencimientos, precio_compra | 1 |
| T-058 | Test: listar, filtrar por fecha/proveedor, detalle carga correcto | 1 |

---

### HU-02: Procesar Pago en Venta (Delsy) — 3 SP, 8h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-059 | Columnas `metodo_pago` (efectivo/tarjeta/transferencia), `monto_recibido`, `cambio` en tabla `ventas` | 1 |
| T-060 | Actualizar POST /api/ventas: aceptar metodo_pago + monto_recibido; calcular cambio si efectivo | 2 |
| T-061 | Validar monto_recibido >= total; rechazar si insuficiente | 1 |
| T-062 | Paso método pago en flujo POS: radio buttons + input monto_recibido + cálculo cambio | 2 |
| T-063 | Mostrar info pago en comprobante venta | 1 |
| T-064 | Test: efectivo exacto, con cambio, insuficiente, tarjeta, transferencia | 2 |

---

### HU-03: Anular Venta (Freddy) — 5 SP, 10h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-065 | Columnas `estado` (activa/anulada), `motivo_anulacion`, `anulado_por`, `fecha_anulacion` en `ventas` | 1 |
| T-066 | Endpoint PATCH /api/ventas/<id>/anular (solo admin, motivo obligatorio) | 2 |
| T-067 | Reintegrar stock al anular: incrementar medicamentos.stock por cada venta_detalle | 2 |
| T-068 | Columna estado + botón "Anular" en historial ventas; modal motivo + confirmación | 2 |
| T-069 | Ocultar botón anular para no-admin (verificar rol sesión) | 1 |
| T-070 | Test: anular venta (stock restaurado), anular ya anulada (rechazar), no-admin bloqueado | 2 |

---

### HU-08: Registrar Entrada de Productos (Delsy) — 5 SP, 12h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-071 | Schema DB: `entradas` (id, proveedor_id, fecha, total, usuario_id) + `entrada_detalles` (id, entrada_id, producto_id, cantidad, lote, fecha_vencimiento, precio_compra) | 2 |
| T-072 | Endpoint POST /api/entradas: recibe proveedor_id + items[], inserta header + detalles en transacción | 4 |
| T-073 | Auto-actualizar medicamentos.stock al crear entrada (stock += cantidad) | 1 |
| T-074 | Página registro entrada: selector proveedor + líneas de producto dinámicas + inputs lote/vencimiento | 3 |
| T-075 | Cálculo automático total costo (suma cantidad × precio_compra) + vista comprobante | 1 |
| T-076 | Test: crear entrada, stock incrementa, lote registrado, rollback en error | 2 |

---

### HU-10: Alertas de Productos Próximos a Vencer (Freddy) — 8 SP, 14h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-077 | Actualizar GET /api/dashboard/vencimientos: tiers rojo (≤7d) y naranja (≤30d) | 2 |
| T-078 | Endpoint PATCH /api/dashboard/vencimientos/<id>/marcar (marcar alerta como revisada) | 2 |
| T-079 | Persistencia alertas: campo `alerta_revisada` + `fecha_revision` | 2 |
| T-080 | Reconstruir panel alertas: fila roja ≤7d, naranja ≤30d, botón "Marcar revisada" | 3 |
| T-081 | Badge/contador alertas en sección KPI del dashboard | 2 |
| T-082 | Job diario (o consulta fresh en cada carga) para regenerar alertas no revisadas | 1 |
| T-083 | Test: color coding correcto, marcar revisada persiste, badge actualiza, alertas nuevas tras vencer | 2 |

---

### HU-11: Reporte de Productos Vencidos (Delsy) — 3 SP, 8h 🔴 Must Have

| ID | Task | h |
|----|------|---|
| T-084 | Endpoint GET /api/reportes/vencidos (productos con fecha_vencimiento < hoy, incluir días_vencido) | 1 |
| T-085 | Endpoint POST /api/reportes/vencidos/dar-baja (marcar dado_de_baja, decrementar stock) | 2 |
| T-086 | Página vencidos: tabla (nombre, lote, cantidad, vencimiento, días_vencido) + botón dar de baja individual/masivo | 2 |
| T-087 | Endpoint GET /api/reportes/vencidos/export (CSV) + botón exportar | 2 |
| T-088 | Test: listar vencidos, dar de baja individual, baja masiva, export descarga | 1 |

---

## Sprint Summary

| User Story | SP | h | Assignee | Prioridad |
|------------|----|---|----------|-----------|
| HU-06: Inventario Completo | 3 | 8 | Delsy | 🔴 Must Have |
| HU-07: Ajustar Stock | 5 | 12 | Freddy | 🔴 Must Have |
| HU-15: Stock Mínimo | 2 | 4 | Delsy | 🟡 Should Have |
| HU-09: Historial Entradas | 2 | 5 | Freddy | 🔴 Must Have |
| HU-02: Procesar Pago | 3 | 8 | Delsy | 🔴 Must Have |
| HU-03: Anular Venta | 5 | 10 | Freddy | 🔴 Must Have |
| HU-08: Registrar Entrada | 5 | 12 | Delsy | 🔴 Must Have |
| HU-10: Alertas Vencimiento | 8 | 14 | Freddy | 🔴 Must Have |
| HU-11: Reporte Vencidos | 3 | 8 | Delsy | 🔴 Must Have |
| **Total** | **36** | **81** | | |

> ⚠️ 81h vs 80h capacidad — sin buffer. HU-09 (Historial Entradas, 5h) es candidato a simplificar si hay presión.

### Dependencias
- T-071 (entradas schema) → requerido por T-054 (historial entradas API)
- T-044 (ajustes schema) → requerido por T-045 (ajustar endpoint)
- HU-08 (registrar entrada) → requerido por HU-09 (historial entradas)
- Sprint 1 auth debe funcionar para rutas protegidas (anulación, ajustes)
- T-059 (pago schema) modifica tabla `ventas` de Sprint 1 → migración no destructiva

### Riesgos
| Riesgo | Mitigación |
|--------|-----------|
| 5 tablas nuevas en DB | Ejecutar migraciones días 1-3; test integral temprano |
| Flujo pago rompe ventas existentes | Campos nullable inicialmente; test end-to-end antes de forzar obligatoriedad |
| Anulación: bugs reintegración stock | Usar transacción DB; test con múltiples productos |
| HU-10 (8 SP) subestimado en esencia | Priorizar tier rojo (≤7d); naranja y persistencia son stretch |
