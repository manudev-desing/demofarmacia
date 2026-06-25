# Guía Completa de Configuración del Tablero Trello

> **Proyecto:** Sistema de Gestión para Farmacia Integración del Norte
> **Equipo:** Delsy Cuellar (PO/Frontend) + Freddy Ponce (SM/Backend)
> **Plataforma:** Trello (gratuito) — [trello.com](https://trello.com)

---

## 1. Crear el Tablero

1. Ir a [trello.com](https://trello.com) e iniciar sesión (o registrarse gratis).
2. Click **"Crear tablero"** (esquina superior derecha).
3. Configurar:

   | Campo | Valor |
   |-------|-------|
   | Título | `Farmacia Integración del Norte - Scrum` |
   | Visibilidad | **Privado** (solo miembros invitados) |
   | Background | El que prefieran |

4. Click **"Crear"**.

---

## 2. Crear las Listas

Crear 5 listas en este orden (izquierda a derecha):

| # | Nombre de Lista | Propósito |
|---|-----------------|-----------|
| 1 | **Product Backlog** | Las 25 historias de usuario priorizadas |
| 2 | **Sprint 1 Backlog** | Las 5 historias seleccionadas para el Sprint 1 |
| 3 | **Sprint 2 Backlog** | Las 9 historias seleccionadas para el Sprint 2 |
| 4 | **Sprint 3 Backlog** | Las 10 historias seleccionadas para el Sprint 3 |
| 5 | **In Progress** | Tareas en desarrollo activo |
| 6 | **Review** | Pendiente de validación del PO |
| 7 | **Done** | Completadas según la Definition of Done |

---

## 3. Configurar Etiquetas (Labels)

| Etiqueta | Color | Prioridad |
|----------|-------|-----------|
| `Must Have` | **Rojo** | Imprescindible. El sistema falla sin esto. |
| `Should Have` | **Amarillo** | Importante. Se puede diferir si es necesario. |
| `Could Have` | **Azul** | Deseable. Se implementa si hay tiempo. |

---

## 4. Tarjetas del Product Backlog (25 Tarjetas Completas)

Crear CADA tarjeta en la lista **"Product Backlog"** con el formato:

**Título:** `HU-XX: Como [rol], quiero [acción] para [beneficio]`

**Cómo crear:** Click "Añadir tarjeta" al pie de la lista → pegar título → click en la tarjeta → "Editar descripción" → pegar criterios → Añadir etiqueta.

---

### HU-22: Iniciar Sesión en el Sistema 🟡 Sprint 1

| Campo | Valor |
|-------|-------|
| **Título** | `HU-22: Como Farmacéutico o Administrador, quiero iniciar sesión con usuario y contraseña para acceder al sistema según mi rol` |
| **Etiqueta** | 🔴 Must Have |

**Descripción (criterios de aceptación):**
```
1. Ingresar usuario y contraseña en pantalla de login
2. Validar credenciales contra base de datos
3. Redirigir al dashboard según el rol del usuario
4. Bloquear acceso tras 3 intentos fallidos por 15 minutos
5. Mostrar mensaje de error sin revelar si usuario existe
```

---

### HU-01: Registrar Venta con Productos 🟡 Sprint 1

| Campo | Valor |
|-------|-------|
| **Título** | `HU-01: Como Farmacéutico, quiero registrar una venta seleccionando productos del inventario para calcular el total y generar el comprobante` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Buscar y agregar productos por nombre o código de barras
2. Mostrar precio unitario, cantidad disponible y subtotal por línea
3. Calcular total automático con impuestos incluidos
4. Confirmar venta descontando stock en tiempo real
5. Generar comprobante (ticket/factura) en PDF
```

---

### HU-02: Procesar Pago en Venta

| Campo | Valor |
|-------|-------|
| **Título** | `HU-02: Como Farmacéutico, quiero registrar el método de pago (efectivo/tarjeta/transferencia) para cerrar la transacción` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Seleccionar método de pago antes de finalizar
2. Calcular cambio si pago en efectivo
3. Rechazar venta si el monto recibido es menor al total
4. Registrar el pago en el historial de ventas
```

---

### HU-03: Anular Venta

| Campo | Valor |
|-------|-------|
| **Título** | `HU-03: Como Administrador, quiero anular una venta registrada para revertir el descuento de stock ante errores o devoluciones` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Buscar venta por número de comprobante o fecha
2. Solicitar confirmación antes de anular
3. Reintegrar productos al inventario automáticamente
4. Registrar motivo de anulación en el historial
5. Restringir anulación solo a usuarios con rol Administrador
```

---

### HU-04: Consultar Medicamento por Nombre 🟡 Sprint 1

| Campo | Valor |
|-------|-------|
| **Título** | `HU-04: Como Farmacéutico, quiero buscar un medicamento por nombre comercial o genérico para ver su información y disponibilidad` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Buscar por nombre comercial o principio activo
2. Mostrar resultados mientras se escribe (búsqueda incremental)
3. Mostrar: stock actual, precio, laboratorio, fecha de vencimiento
4. Indicar si el medicamento requiere receta médica
```

---

### HU-05: Consultar Medicamento por Código de Barras

| Campo | Valor |
|-------|-------|
| **Título** | `HU-05: Como Farmacéutico, quiero escanear o ingresar un código de barras para obtener la ficha completa del producto` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Ingresar código de barras manualmente o con scanner
2. Mostrar ficha completa si el código existe
3. Mostrar mensaje claro si el código no está registrado
```

---

### HU-06: Visualizar Inventario Completo

| Campo | Valor |
|-------|-------|
| **Título** | `HU-06: Como Administrador, quiero ver la lista completa del inventario para conocer el estado de todos los productos` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Mostrar tabla con: nombre, código, stock actual, stock mínimo, precio, vencimiento
2. Filtrar por nombre, laboratorio o categoría
3. Ordenar por cualquier columna
4. Exportar lista a CSV o Excel
```

---

### HU-07: Ajustar Stock Manualmente

| Campo | Valor |
|-------|-------|
| **Título** | `HU-07: Como Administrador, quiero ajustar el stock de un producto para corregir diferencias por mermas, caducidad o error de inventario` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Seleccionar producto y modificar cantidad
2. Ingresar motivo del ajuste (obligatorio)
3. Registrar auditoría con usuario, fecha y motivo
4. Validar que stock no quede negativo
```

---

### HU-08: Registrar Entrada de Productos

| Campo | Valor |
|-------|-------|
| **Título** | `HU-08: Como Administrador, quiero registrar una entrada de productos al inventario para reponer stock de compras realizadas` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Seleccionar proveedor de la lista registrada
2. Agregar productos con cantidad, lote y fecha de vencimiento
3. Calcular costo total de la entrada
4. Confirmar entrada actualizando stock automáticamente
5. Generar comprobante de ingreso
```

---

### HU-09: Consultar Historial de Entradas

| Campo | Valor |
|-------|-------|
| **Título** | `HU-09: Como Administrador, quiero ver el historial de entradas de productos para rastrear cuándo y de quién se recibió cada lote` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Listar entradas ordenadas por fecha descendente
2. Filtrar por proveedor, producto o rango de fecha
3. Ver detalle de cada entrada (productos, cantidades, lotes, vencimientos)
```

---

### HU-10: Recibir Alerta de Productos Próximos a Vencer

| Campo | Valor |
|-------|-------|
| **Título** | `HU-10: Como Administrador, quiero recibir una alerta automática para retirar productos próximos a vencer antes de que caduquen` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Generar alerta cuando un producto está a 30 días de vencer
2. Mostrar alerta en dashboard y en pantalla de inventario
3. Incluir: nombre, lote, fecha de vencimiento, días restantes
4. Marcar alerta como revisada
```

---

### HU-11: Generar Reporte de Productos Vencidos

| Campo | Valor |
|-------|-------|
| **Título** | `HU-11: Como Administrador, quiero generar un reporte de productos ya vencidos para gestionar su baja del inventario` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Listar todos los productos con fecha de vencimiento pasada
2. Incluir: nombre, lote, cantidad, fecha de vencimiento, días vencido
3. Opción para dar de baja productos vencidos en lote
4. Exportar reporte a PDF
```

---

### HU-23: Visualizar Dashboard con KPIs 🟡 Sprint 1

| Campo | Valor |
|-------|-------|
| **Título** | `HU-23: Como Administrador, quiero ver un dashboard con indicadores clave para monitorear el estado del negocio de un vistazo` |
| **Etiqueta** | 🔴 Must Have |

**Descripción:**
```
1. Mostrar: ventas del día, ventas del mes, total productos, alertas activas
2. Gráfico de ventas de los últimos 7 días
3. Top 5 productos más vendidos del mes
4. Alertas de stock mínimo y vencimiento visibles
5. Actualizar datos en tiempo real o al recargar
```

---

### HU-12: Generar Reporte de Ventas por Período

| Campo | Valor |
|-------|-------|
| **Título** | `HU-12: Como Administrador, quiero generar un reporte de ventas en un rango de fechas para analizar ingresos y tendencias` |
| **Etiqueta** | 🟡 Should Have |

**Descripción:**
```
1. Seleccionar fecha inicio y fin
2. Mostrar: total de ventas, monto total, ticket promedio
3. Desglose por método de pago
4. Lista detallada de cada transacción
5. Exportar a PDF o Excel
```

---

### HU-13: Generar Reporte de Ventas por Producto

| Campo | Valor |
|-------|-------|
| **Título** | `HU-13: Como Administrador, quiero ver las ventas agrupadas por producto para identificar los más vendidos y los de menor rotación` |
| **Etiqueta** | 🟡 Should Have |

**Descripción:**
```
1. Agrupar ventas por producto en el período seleccionado
2. Mostrar: cantidad vendida, ingreso total, porcentaje del total
3. Ordenar por cantidad vendida descendente
4. Incluir indicador de rentabilidad por producto
```

---

### HU-14: Generar Reporte de Stock Mínimo

| Campo | Valor |
|-------|-------|
| **Título** | `HU-14: Como Administrador, quiero generar un reporte de productos con stock por debajo del mínimo para planificar reposiciones` |
| **Etiqueta** | 🟡 Should Have |

**Descripción:**
```
1. Listar productos donde stock actual < stock mínimo
2. Mostrar: stock actual, stock mínimo, diferencia, proveedor sugerido
3. Opción de generar orden de compra desde el reporte
4. Exportar reporte a PDF
```

---

### HU-15: Configurar Stock Mínimo por Producto

| Campo | Valor |
|-------|-------|
| **Título** | `HU-15: Como Administrador, quiero definir el nivel de stock mínimo por producto para que el sistema detecte automáticamente cuándo reponer` |
| **Etiqueta** | 🟡 Should Have |

**Descripción:**
```
1. Editar stock mínimo en la ficha del producto
2. Validar que stock mínimo sea menor o igual al stock actual
3. Guardar configuración con registro de auditoría
```

---

### HU-16: Registrar Orden de Compra

| Campo | Valor |
|-------|-------|
| **Título** | `HU-16: Como Administrador, quiero crear una orden de compra a un proveedor para solicitar productos faltantes o próximos a agotarse` |
| **Etiqueta** | 🟡 Should Have |

**Descripción:**
```
1. Seleccionar proveedor de la lista
2. Agregar productos con cantidad solicitada y precio unitario acordado
3. Calcular total de la orden automáticamente
4. Guardar orden con estado "Pendiente"
5. Editar orden mientras esté en estado Pendiente
```

---

### HU-17: Confirmar Recepción de Compra

| Campo | Valor |
|-------|-------|
| **Título** | `HU-17: Como Administrador, quiero confirmar la recepción de una orden de compra para transformarla en entrada de inventario` |
| **Etiqueta** | 🟡 Should Have |

**Descripción:**
```
1. Buscar orden de compra por número o proveedor
2. Marcar orden como "Recibida"
3. Crear entrada de inventario automática con los productos recibidos
4. Registrar lote y fecha de vencimiento al recibir
5. Actualizar estado de la orden a "Completada"
```

---

### HU-18: Crear Usuario del Sistema

| Campo | Valor |
|-------|-------|
| **Título** | `HU-18: Como Administrador, quiero crear usuarios con rol y contraseña para controlar el acceso al sistema` |
| **Etiqueta** | 🟡 Should Have |

**Descripción:**
```
1. Ingresar: nombre, email, usuario, contraseña, rol (Farmacéutico/Administrador)
2. Validar que email y usuario no existan
3. Exigir contraseña con mínimo 8 caracteres
4. Crear usuario con estado Activo por defecto
```

---

### HU-19: Gestionar Roles y Permisos

| Campo | Valor |
|-------|-------|
| **Título** | `HU-19: Como Administrador, quiero editar roles y desactivar usuarios para mantener la seguridad del sistema` |
| **Etiqueta** | 🟡 Should Have |

**Descripción:**
```
1. Cambiar rol de un usuario existente
2. Desactivar usuario sin eliminarlo
3. Bloquear sesión de usuario desactivado al próximo intento de login
4. Registrar cambios en bitácora de auditoría
```

---

### HU-24: Gestionar Catálogo de Productos 🟡 Sprint 1

| Campo | Valor |
|-------|-------|
| **Título** | `HU-24: Como Administrador, quiero crear y editar productos en el catálogo para mantener la base de datos actualizada` |
| **Etiqueta** | 🟡 Should Have |

**Descripción:**
```
1. Crear producto con: nombre, código de barras, laboratorio, presentación, precio, stock mínimo, categoría
2. Editar campos de un producto existente
3. Activar o desactivar producto (sin eliminar)
4. Validar código de barras único por producto
```

---

### HU-25: Gestionar Proveedores

| Campo | Valor |
|-------|-------|
| **Título** | `HU-25: Como Administrador, quiero registrar y gestionar proveedores para tenerlos disponibles al crear órdenes de compra` |
| **Etiqueta** | 🟡 Should Have |

**Descripción:**
```
1. Registrar proveedor con: RUC, razón social, dirección, teléfono, email, contacto
2. Editar datos de proveedor existente
3. Activar o desactivar proveedor
4. Buscar proveedor por RUC o razón social
5. Ver historial de compras por proveedor
```

---

### HU-20: Registrar Venta de Sustancia Controlada

| Campo | Valor |
|-------|-------|
| **Título** | `HU-20: Como Farmacéutico, quiero registrar una venta de sustancia controlada con datos del comprador para cumplir la normativa legal` |
| **Etiqueta** | 🔵 Could Have |

**Descripción:**
```
1. Solicitar: nombre, documento, dirección y firma del comprador
2. Registrar dosis y cantidad exacta vendida
3. Asociar la venta al lote específico del producto
4. Marcar la transacción en el reporte de controlados
5. Rechazar venta si faltan datos obligatorios del comprador
```

---

### HU-21: Generar Reporte de Sustancias Controladas

| Campo | Valor |
|-------|-------|
| **Título** | `HU-21: Como Administrador, quiero generar un reporte mensual de ventas de sustancias controladas para presentar a la autoridad sanitaria` |
| **Etiqueta** | 🔵 Could Have |

**Descripción:**
```
1. Seleccionar mes y año del reporte
2. Listar todas las transacciones de controlados en el período
3. Incluir: producto, cantidad, datos del comprador, lote, fecha
4. Formato compatible con requisitos de DIGEMID
5. Exportar a PDF firmado digitalmente
```

---

## 5. Sprint 1 Backlog — 5 Tarjetas con Checklist Técnico

Mover estas 5 tarjetas de "Product Backlog" a **"Sprint 1 Backlog"**. Para cada una, añadir el checklist de tareas técnicas en la descripción.

---

### 🟡 HU-22: Iniciar Sesión en el Sistema (3 SP, 12h)

**Checklist técnico — Asignado: Freddy**
```
[ ] T-001: Setup Flask project structure, config, requirements.txt (2h)
[ ] T-002: Ejecutar schema.sql en SQLite — tabla usuario (1h)
[ ] T-003: Implementar hash_password + check_password con sha256 (2h)
[ ] T-004: Build POST /api/login route + token generation (3h)
[ ] T-005: Build login page HTML + CSS + JS (2h)
[ ] T-006: Add @login_required decorator middleware (1h)
[ ] T-007: Test: login flow, credenciales inválidas, sesión expirada, rutas protegidas (1h)
```

---

### 🟡 HU-04: Consultar Medicamento por Nombre (2 SP, 13h)

**Checklist técnico — Asignado: Delsy**
```
[ ] T-008: Crear endpoint GET /api/productos con filtro ?search= (2h)
[ ] T-009: Implementar búsqueda incremental con LIKE en SQLite (3h)
[ ] T-010: Build página de búsqueda con input + results table (2h)
[ ] T-011: Mostrar stock, precio, presentación, fecha vencimiento en resultados (3h)
[ ] T-012: Agregar filtro por categoría (dropdown) (2h)
[ ] T-013: Test: búsqueda exacta, parcial, vacía, filtro combinado (1h)
```

---

### 🟡 HU-24: Gestionar Catálogo de Productos (5 SP, 16h)

**Checklist técnico — Asignado: Freddy**
```
[ ] T-014: Build POST /api/productos (create) route + validación admin (3h)
[ ] T-015: Build PUT /api/productos/<id> (update) route (2h)
[ ] T-016: Build página de catálogo: tabla con todos los productos (3h)
[ ] T-017: Build formulario crear/editar producto (modal o página) (3h)
[ ] T-018: Validación client-side (campos requeridos, precio > 0, stock >= 0) (2h)
[ ] T-019: Validar código de barras único (backend + mensaje error) (1h)
[ ] T-020: Test: crear, editar, desactivar producto, campos inválidos (2h)
```

---

### 🟡 HU-01: Registrar Venta (8 SP, 19h)

**Checklist técnico — Asignado: Delsy + Freddy**

**Delsy:**
```
[ ] T-021: Build POST /api/ventas — recibir items, calcular totales (4h)
[ ] T-022: Validar stock suficiente antes de confirmar venta (3h)
[ ] T-023: Si producto es_controlado, exigir receta con campos obligatorios (2h)
[ ] T-024: Verificar fechas vencimiento y crear alerta_vencimiento si ≤30d (2h)
```
**Freddy:**
```
[ ] T-025: Build página de venta (POS): búsqueda, carrito, cantidades, total (4h)
[ ] T-026: Decrementar stock + crear registro en inventario (tipo='salida') (2h)
[ ] T-027: Generar vista de comprobante post-venta (2h)
[ ] T-028: Test: venta normal, stock insuficiente, controlado sin receta, alerta vencimiento (3h)
```

---

### 🟡 HU-23: Dashboard con KPIs (8 SP, 18h)

**Checklist técnico — Asignado: Freddy**
```
[ ] T-029: Build GET /api/dashboard/kpis — 8 indicadores (3h)
[ ] T-030: Build GET /api/productos/vencimientos — productos near-expiry (2h)
[ ] T-031: Build página dashboard: 4 KPI cards (total productos, bajo stock, vencidos, ventas hoy) (3h)
[ ] T-032: Build tabla de alertas de vencimiento con color coding (rojo ≤7d, naranja ≤30d) (2h)
[ ] T-033: Build tabla top 10 productos más vendidos (últimos 30 días) (2h)
[ ] T-034: Integrar Chart.js: gráfico de barras vencimientos por timeframe (1h)
[ ] T-035: Integrar Chart.js: gráfico horizontal top 5 ventas (1h)
[ ] T-036: Auto-refresh dashboard cada 60 segundos (1h)
[ ] T-037: Test: KPIs coinciden con queries directas, fechas correctas, responsive (3h)
```

---

## 5B. Sprint 2 Backlog — 9 Tarjetas con Checklist Técnico

Mover estas 9 tarjetas de "Product Backlog" a **"Sprint 2 Backlog"** (crear lista si no existe). Para cada una, añadir el checklist de tareas técnicas en la descripción.

---

### 🟡 HU-06: Visualizar Inventario Completo (8 SP, 16h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-038: Build GET /api/inventario con filtros (?nombre=, ?laboratorio=, ?categoria=) y ordenamiento (3h)
[ ] T-039: Agregar paginación (?page=, ?per_page=) (1h)
[ ] T-040: Build página inventario: tabla completa con todas las columnas (3h)
[ ] T-041: Agregar controles de filtro: input nombre, dropdown laboratorio, dropdown categoría (2h)
[ ] T-042: Implementar ordenamiento por columna (click header → asc/desc) (2h)
[ ] T-043: Build GET /api/inventario/export endpoint (descarga CSV) (2h)
[ ] T-044: Botón "Exportar CSV" + trigger descarga en frontend (1h)
[ ] T-045: Test: filtros combinados, ordenamiento, paginación, CSV, inventario vacío (2h)
```

---

### 🟡 HU-08: Registrar Entrada de Productos (8 SP, 15h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-081: Crear tabla entradas (id, proveedor_id, fecha, total, usuario_id) (1h)
[ ] T-082: Crear tabla entrada_detalles (id, entrada_id, producto_id, cantidad, lote, vencimiento, precio_compra) (1h)
[ ] T-083: Build POST /api/entradas: recibir proveedor_id + array items, insertar en transacción (4h)
[ ] T-084: Auto-actualizar medicamentos.stock al crear entrada (stock += cantidad) (1h)
[ ] T-085: Build página registro entrada: selector proveedor + líneas de producto dinámicas (3h)
[ ] T-086: Agregar inputs lote + fecha_vencimiento por línea de producto (1h)
[ ] T-087: Calcular total costo automáticamente (suma cantidad × precio_compra) (1h)
[ ] T-088: Build vista comprobante post-creación de entrada (1h)
[ ] T-089: Test: crear entrada, stock incrementa, lote registrado, rollback en error (2h)
```

---

### 🟡 HU-07: Ajustar Stock Manualmente (5 SP, 14h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-046: Crear tabla ajustes_inventario (id, producto_id, cant_antes, cant_despues, motivo, usuario_id) (2h)
[ ] T-047: Build POST /api/inventario/ajustar (producto_id, nueva_cantidad, motivo) con registro auditoría (3h)
[ ] T-048: Validar stock no negativo en backend (rechazar si nueva_cantidad < 0) (1h)
[ ] T-049: Build modal ajuste stock: selector producto + input cantidad + motivo (2h)
[ ] T-050: Dropdown motivo (merma, caducidad, error_inventario, otro) + textarea notas (1h)
[ ] T-051: Build GET /api/inventario/ajustes?producto_id= (historial por producto) (2h)
[ ] T-052: Mostrar historial de ajustes en vista detalle de producto (1h)
[ ] T-053: Test: ajustar arriba, ajustar abajo, negativo rechazado, auditoría correcta, motivo obligatorio (2h)
```

---

### 🟡 HU-02: Procesar Pago en Venta (5 SP, 11h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-066: Agregar columnas metodo_pago, monto_recibido, cambio a tabla ventas (1h)
[ ] T-067: Actualizar POST /api/ventas para aceptar metodo_pago + monto_recibido (2h)
[ ] T-068: Calcular cambio cuando metodo_pago = 'efectivo' (cambio = monto_recibido - total) (1h)
[ ] T-069: Validar monto_recibido >= total; rechazar si insuficiente (1h)
[ ] T-070: Agregar paso método pago en flujo POS: radio buttons (efectivo/tarjeta/transferencia) (2h)
[ ] T-071: Mostrar input monto_recibido + cálculo cambio cuando efectivo seleccionado (1h)
[ ] T-072: Mostrar info de pago en comprobante de venta (1h)
[ ] T-073: Test: efectivo exacto, efectivo con cambio, insuficiente, tarjeta, transferencia (2h)
```

---

### 🟡 HU-03: Anular Venta (5 SP, 11h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-074: Agregar columnas estado, motivo_anulacion, anulado_por, fecha_anulacion a ventas (1h)
[ ] T-075: Build PATCH /api/ventas/<id>/anular (solo admin, motivo obligatorio) (2h)
[ ] T-076: Reintegrar stock al anular: incrementar medicamentos.stock por cada venta_detalle (2h)
[ ] T-077: Agregar columna estado + botón "Anular" en lista historial ventas (2h)
[ ] T-078: Build modal anulación: textarea motivo + confirmación (1h)
[ ] T-079: Ocultar botón "Anular" para usuarios no-admin (verificar rol en sesión) (1h)
[ ] T-080: Test: anular venta (stock restaurado), anular ya anulada (rechazar), no-admin bloqueado (2h)
```

---

### 🟡 HU-09: Consultar Historial de Entradas (3 SP, 10h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-060: Build GET /api/entradas con filtros (?fecha_desde=, ?fecha_hasta=, ?proveedor_id=) (2h)
[ ] T-061: Build GET /api/entradas/<id> detalle (cabecera + líneas + lotes) (1h)
[ ] T-062: Build página historial entradas: lista ordenada por fecha con proveedor, total (2h)
[ ] T-063: Build vista detalle entrada (productos: nombre, cantidad, lote, vencimiento, precio_compra) (2h)
[ ] T-064: Agregar filtros: date range picker (inputs date HTML), dropdown proveedor (2h)
[ ] T-065: Test: listar entradas, filtrar por fecha y proveedor, detalle carga correcto (1h)
```

---

### 🟡 HU-10: Alertas de Vencimiento Mejoradas (3 SP, 7h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-090: Actualizar GET /api/dashboard/vencimientos: incluir tiers rojo (≤7d) y naranja (≤30d) (1h)
[ ] T-091: Agregar campo alerta_revisada boolean + fecha_revision (1h)
[ ] T-092: Build PATCH /api/dashboard/vencimientos/<id>/marcar (marcar alerta como revisada) (1h)
[ ] T-093: Reconstruir panel alertas: fila roja ≤7d, naranja ≤30d, botón "Marcar revisada" (2h)
[ ] T-094: Agregar badge/contador alertas en sección KPI del dashboard (1h)
[ ] T-095: Test: color coding correcto, marcar revisada persiste, badge contador actualiza (1h)
```

---

### 🟡 HU-11: Reporte de Productos Vencidos (3 SP, 11h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-096: Build GET /api/reportes/vencidos (listar donde fecha_vencimiento < hoy, incluir días_vencido) (1h)
[ ] T-097: Build POST /api/reportes/vencidos/dar-baja (marcar como dado_de_baja, decrementar stock) (2h)
[ ] T-098: Build página vencidos: tabla (nombre, lote, cantidad, fecha_vencimiento, días_vencido) (2h)
[ ] T-099: Botón "Dar de baja" por fila + selección múltiple (1h)
[ ] T-100: Build GET /api/reportes/vencidos/export (CSV) (2h)
[ ] T-101: Botón exportar en página vencidos (1h)
[ ] T-102: Test: listar vencidos, dar de baja individual, baja masiva, export descarga (2h)
```

---

### 🟡 HU-15: Configurar Stock Mínimo (2 SP, 6h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-054: Agregar columna stock_minimo a tabla medicamentos (default 0) (1h)
[ ] T-055: Actualizar POST/PUT /api/medicamentos para incluir campo stock_minimo (1h)
[ ] T-056: Agregar input stock_minimo en formulario crear/editar producto (1h)
[ ] T-057: Validar stock_minimo >= 0; mostrar warning si stock_minimo > stock_actual (1h)
[ ] T-058: Resaltar filas bajo stock en tabla inventario (stock_actual ≤ stock_minimo → rojo) (1h)
[ ] T-059: Test: set stock_minimo, actualizar, validación, resaltado bajo stock (1h)
```

---

## 5C. Sprint 3 Backlog — 10 Tarjetas con Checklist Técnico

Mover estas 10 tarjetas de "Product Backlog" a **"Sprint 3 Backlog"** (crear lista si no existe). Para cada una, añadir el checklist de tareas técnicas en la descripción.

**⚠️ HU-20 y HU-21 son "Could Have" — diferir si Sprint 3 va ajustado de tiempo.**

---

### 🟡 HU-25: Gestionar Proveedores (5 SP, 14h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-103: Crear tabla proveedores (id, ruc, razon_social, direccion, telefono, email, contacto, activo) (1h)
[ ] T-104: Build GET /api/proveedores (?search=, ?activo=) (2h)
[ ] T-105: Build POST /api/proveedores con validación RUC único (2h)
[ ] T-106: Build PUT /api/proveedores/<id> (actualizar) (1h)
[ ] T-107: Build PATCH /api/proveedores/<id>/toggle (activar/desactivar) (1h)
[ ] T-108: Build página proveedores: tabla (ruc, razón social, teléfono, estado) + búsqueda (2h)
[ ] T-109: Build formulario crear/editar proveedor (modal o página) (2h)
[ ] T-110: Botón toggle activar/desactivar por fila (1h)
[ ] T-111: Test: crear, editar, desactivar, RUC duplicado rechazado, búsqueda (2h)
```

---

### 🟡 HU-18: Crear Usuario del Sistema (5 SP, 16h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-112: Actualizar tabla users: agregar nombre_completo, email, activo (si no existen) (1h)
[ ] T-113: Build GET /api/usuarios (listar todos, solo admin) (2h)
[ ] T-114: Build POST /api/usuarios (solo admin, validar email/username único, password min 8 chars) (3h)
[ ] T-115: Build PUT /api/usuarios/<id> (editar nombre, email, rol) (2h)
[ ] T-116: Build PATCH /api/usuarios/<id>/toggle (activar/desactivar) (1h)
[ ] T-117: Build página usuarios: tabla (nombre, email, username, rol, estado) (2h)
[ ] T-118: Build formulario crear/editar usuario con dropdown rol (Farmacéutico/Administrador) (2h)
[ ] T-119: Validación client-side password (min 8 chars, confirmación) (1h)
[ ] T-120: Test: crear usuario, email duplicado rechazado, password corto rechazado, editar rol, desactivar, login bloqueado (2h)
```

---

### 🟡 HU-19: Gestionar Roles y Permisos (3 SP, 8h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-121: Crear tabla cambios_rol (id, usuario_id, rol_anterior, rol_nuevo, cambiado_por, fecha) (1h)
[ ] T-122: Actualizar PUT /api/usuarios/<id> para registrar cambio de rol en auditoría (1h)
[ ] T-123: Middleware: bloquear usuarios desactivados en login (actualizar @login_required) (1h)
[ ] T-124: Middleware: rechazar requests de sesiones desactivadas (verificar user.activo en cada request) (1h)
[ ] T-125: Dropdown "Cambiar Rol" + modal confirmación en lista usuarios (1h)
[ ] T-126: Mostrar historial cambios_rol en vista detalle usuario (1h)
[ ] T-127: Test: cambiar rol, auditoría registrada, desactivado bloqueado en login + mid-session, rutas admin protegidas (2h)
```

---

### 🟡 HU-12: Reporte de Ventas por Período (5 SP, 14h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-128: Build GET /api/reportes/ventas-periodo (?fecha_desde=, ?fecha_hasta=) — total_ventas, monto_total, ticket_promedio (2h)
[ ] T-129: Agregar desglose_por_metodo_pago (efectivo, tarjeta, transferencia) (1h)
[ ] T-130: Build GET /api/reportes/ventas-periodo/detalle (lista completa transacciones del período) (1h)
[ ] T-131: Build GET /api/reportes/ventas-periodo/export (CSV) (2h)
[ ] T-132: Build página reporte: date range picker + tarjetas resumen (total ventas, monto, ticket promedio) (2h)
[ ] T-133: Sección desglose método pago (tabla resumen) (1h)
[ ] T-134: Tabla detalle de transacciones debajo del resumen (2h)
[ ] T-135: Botón "Exportar" (descarga CSV) (1h)
[ ] T-136: Test: rango fechas válido, rango vacío, resumen coincide con DB, export descarga (2h)
```

---

### 🟡 HU-13: Reporte de Ventas por Producto (5 SP, 13h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-137: Build GET /api/reportes/ventas-producto (?fecha_desde=, ?fecha_hasta=) — agrupado por producto (2h)
[ ] T-138: Incluir: cantidad_vendida, ingreso_total, porcentaje_del_total por producto (1h)
[ ] T-139: Build GET /api/reportes/ventas-producto/top?n= (top N más vendidos) (1h)
[ ] T-140: Build GET /api/reportes/ventas-producto/export (CSV) (2h)
[ ] T-141: Build página reporte: date range + tabla resultados (producto, cantidad, ingreso, %) (2h)
[ ] T-142: Controles ordenamiento (por cantidad, por ingreso) (1h)
[ ] T-143: Gráfico barras horizontal: top 10 productos (Chart.js o CSS bars vanilla) (2h)
[ ] T-144: Test: agregación correcta, porcentajes suman ~100%, filtro fecha funciona, export (2h)
```

---

### 🟡 HU-14: Reporte de Stock Mínimo (5 SP, 9h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-145: Build GET /api/reportes/stock-minimo (productos donde stock_actual < stock_minimo) (1h)
[ ] T-146: Incluir: stock_actual, stock_minimo, diferencia, proveedor_sugerido (si vinculado) (1h)
[ ] T-147: Build GET /api/reportes/stock-minimo/export (CSV) (1h)
[ ] T-148: Build página reporte: tabla (producto, stock_actual, stock_minimo, déficit, última entrada) (2h)
[ ] T-149: Botón "Generar Orden de Compra" por fila → pre-llenar formulario HU-16 (1h)
[ ] T-150: Indicador visual: fila roja si stock_actual = 0, amarilla si bajo mínimo (1h)
[ ] T-151: Test: productos correctos listados, cambios stock reflejados, export, link a orden compra (2h)
```

---

### 🟡 HU-16: Registrar Orden de Compra (5 SP, 15h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-152: Crear tabla ordenes_compra (id, proveedor_id, fecha, total, estado, usuario_id) (1h)
[ ] T-153: Crear tabla orden_compra_detalles (id, orden_id, producto_id, cantidad_solicitada, precio_unitario) (1h)
[ ] T-154: Build POST /api/ordenes-compra (proveedor_id + array items) (3h)
[ ] T-155: Build PUT /api/ordenes-compra/<id> (editar solo si estado='pendiente') (2h)
[ ] T-156: Build GET /api/ordenes-compra (listar con ?estado= filter) (1h)
[ ] T-157: Build página orden compra: selector proveedor + líneas producto (búsqueda + agregar) (3h)
[ ] T-158: Calcular total automáticamente (suma cantidad_solicitada × precio_unitario) (1h)
[ ] T-159: Badge estado (Pendiente/Recibida/Completada) + botón editar si Pendiente (1h)
[ ] T-160: Test: crear orden, editar pendiente, rechazar edición en recibida/completada, total correcto (2h)
```

---

### 🟡 HU-17: Confirmar Recepción de Compra (5 SP, 11h)

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-161: Build PATCH /api/ordenes-compra/<id>/recibir (cambia estado a 'recibida') (1h)
[ ] T-162: En recepción: auto-crear entrada de inventario desde items de orden (con lote + vencimiento) (3h)
[ ] T-163: Cambiar estado orden a 'completada' después de crear entrada exitosamente (1h)
[ ] T-164: Build modal/página recepción: muestra items orden, agrega lote + vencimiento por línea, botón confirmar (2h)
[ ] T-165: Validar lote + fecha_vencimiento obligatorios en recepción antes de confirmar (1h)
[ ] T-166: Mostrar flujo estado orden: Pendiente → Recibida → Completada (timeline visual) (1h)
[ ] T-167: Test: recibir orden, entrada creada, stock actualizado, lote registrado, flujo estados completo (2h)
```

---

### 🔵 HU-20: Venta de Sustancia Controlada (3 SP, 11h) — Could Have

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-168: Agregar columna es_controlado boolean a medicamentos (default false) (1h)
[ ] T-169: Toggle es_controlado en formulario crear/editar producto (1h)
[ ] T-170: Agregar campos comprador (nombre, documento, direccion) a venta cuando incluye controlados (2h)
[ ] T-171: Actualizar POST /api/ventas: si item es controlado → exigir datos comprador, rechazar si faltan (2h)
[ ] T-172: Build modal captura datos comprador en flujo POS (aparece al agregar producto controlado) (2h)
[ ] T-173: Validar formato documento, campos obligatorios antes de permitir continuar venta (1h)
[ ] T-174: Test: venta controlado con datos comprador, sin datos (rechazada), no-controlado omite modal (2h)
```

---

### 🔵 HU-21: Reporte de Sustancias Controladas (3 SP, 12h) — Could Have

**Checklist técnico — Asignado: Freddy (backend) + Delsy (frontend)**

```
[ ] T-175: Build GET /api/reportes/controlados (?mes=, ?anio=) — listar ventas controlados del período (2h)
[ ] T-176: Incluir: producto, cantidad, lote, datos_comprador, fecha_venta en reporte (1h)
[ ] T-177: Build GET /api/reportes/controlados/export (PDF formato DIGEMID-compatible) (2h)
[ ] T-178: Build página reporte: selector mes/año + tabla resultados (2h)
[ ] T-179: Mostrar datos comprador inline (nombre, documento, dirección) (1h)
[ ] T-180: Botón "Exportar PDF" (formato oficial) (1h)
[ ] T-181: Test: filtro período correcto, todas las ventas controlados listadas, datos comprador presentes, PDF descarga (2h)
[ ] T-182: Test: mes sin ventas controlados muestra estado vacío (1h)
```

---

## 6. Tarjeta Fija: Definition of Done (DoD)

Crear UNA tarjeta fijada en **Product Backlog** (posición superior):

| Campo | Valor |
|-------|-------|
| **Título** | `📋 Definition of Done — Verificar antes de mover a Done` |
| **Descripción** | Checklist copiable a cada tarjeta Sprint |

```
[ ] 1. Código versionado en GitHub (commit descriptivo, branch merged a main)
[ ] 2. Pruebas unitarias básicas pasando (pytest, mínimo 3 tests por endpoint)
[ ] 3. Código revisado por al menos 1 compañero (PR aprobado)
[ ] 4. Funcionalidad demostrada al PO (demo en vivo, aprobación explícita)
[ ] 5. Documentación actualizada (endpoints documentados, README si cambió)
[ ] 6. Criterios de aceptación cumplidos (verificados uno por uno)
[ ] 7. Sin errores de linter/formateo
[ ] 8. Datos de prueba coherentes (seed data realista)
```

**Tip:** Fijar al tope de la lista. Copiar este checklist y pegarlo en la descripción de cada tarjeta del Sprint 1.

---

## 7. Planning Poker — Power-Up o Alternativa Manual

**Opción A (Power-Up):**
1. Click **"Mostrar menú"** → **"Power-Ups"** → **"Añadir Power-Ups"**
2. Buscar **"Planning Poker"** → **"Añadir"** → autorizar
3. El power-up agrega botón de votación en cada tarjeta

**Opción B (Manual — sin instalar nada):**
1. Abrir [planningpoker.live](https://planningpoker.live) en otra pestaña
2. Crear sala, compartir link con Delsy y Freddy
3. Cada miembro vota en privado usando Fibonacci: **1, 2, 3, 5, 8, 13, 21**
4. Si diferencia > 2 puntos: el que votó más alto y más bajo explican su razonamiento
5. Re-votación hasta consenso
6. Anotar el voto final en la descripción de la tarjeta Trello

**Resultados del Planning Poker (ya realizados):**

| Sprint | Puntos | Historias |
|--------|--------|-----------|
| Sprint 1 | 26 SP | HU-22, HU-04, HU-24, HU-01, HU-23 |
| Sprint 2 | 42 SP | HU-06, HU-07, HU-15, HU-09, HU-02, HU-03, HU-08, HU-10, HU-11 |
| Sprint 3 | 42 SP | HU-25, HU-18, HU-19, HU-12, HU-13, HU-14, HU-16, HU-17, HU-20, HU-21 |
| **Total** | **110 SP** | |

---

## 8. Invitar Miembros del Equipo

1. Click **"Compartir"** en la cabecera del tablero
2. Ingresar emails:

| Miembro | Rol |
|---------|-----|
| Delsy Noelia Cuellar Chung | Product Owner / Frontend |
| Freddy Emmanuel Ponce | Scrum Master / Backend |

3. Click **"Invitar"** para cada uno

---

## 9. URL del Tablero

```
https://trello.com/b/XXXXXXXX/farmacia-scrum
```

Reemplazar `XXXXXXXX` con el ID real que Trello asigne al crear el tablero.

---

## 10. Flujo de Trabajo Diario

```
Product Backlog → Sprint N Backlog → In Progress → Review → Done
```

| Movimiento | Quién | Cuándo |
|------------|-------|--------|
| Product Backlog → Sprint N Backlog | PO + SM | Sprint Planning |
| Sprint N Backlog → In Progress | Developer | Al comenzar tarea |
| In Progress → Review | Developer | Al completar checklist técnico |
| Review → Done | PO | Después de verificar DoD y dar aprobación |
| Review → In Progress | Developer | Si PO solicita cambios |

---

*Documento generado el 2026-06-19. Basado en `02_user_stories.md`, `04_moscow.md`, `05_sprint_backlog.md`, `06_dod.md` y `03_planning_poker.md`.*
