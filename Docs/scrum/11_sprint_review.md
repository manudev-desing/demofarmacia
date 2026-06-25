# Sprint 1 Review

**Proyecto:** Farmacia Integración del Norte
**Universidad:** Universidad Privada Domingo Savio
**Materia:** Sistemas de Información II

---

## Información General

| Campo | Detalle |
|-------|---------|
| **Sprint** | Sprint 1 — Fundaciones |
| **Duración** | 2 semanas (10 días hábiles) |
| **Fecha de Revisión** | 24 de junio de 2026 |
| **Participantes** | Delsy Noelia Cuellar Chung (Product Owner / Frontend), Freddy Emmanuel Ponce (Scrum Master / Backend) |

---

## Sprint Goal

> Núcleo del sistema: autenticación, consulta de medicamentos (nombre y código de barras), catálogo CRUD, registro de ventas y dashboard con KPIs.

---

## Historias de Usuario Completadas

| ID | Historia | SP | Horas Est. | Horas Reales | Asignación | Estado |
|----|----------|----|------------|--------------|------------|--------|
| HU-22 | Iniciar Sesión en el Sistema | 3 | 10 | 9 | Freddy | ✅ Done |
| HU-04 | Consultar Medicamento por Nombre | 2 | 10 | 11 | Delsy | ✅ Done |
| HU-05 | Consultar por Código de Barras | 1 | 4 | 3 | Delsy | ✅ Done |
| HU-24 | Gestionar Catálogo de Productos CRUD | 5 | 14 | 16 | Freddy | ✅ Done |
| HU-01 | Registrar Venta | 7 | 20 | 22 | Freddy | ✅ Done |
| HU-23 | Visualizar Dashboard con KPIs | 8 | 20 | 18 | Delsy | ✅ Done |
| **Total** | | **26** | **78** | **79** | | |

### Resumen de Velocidad

- **SP Planificados:** 26
- **SP Entregados:** 26
- **Velocidad del Sprint:** 26 SP
- **Horas Trabajadas:** ~79h (dentro del margen estimado)
- **Porcentaje de Cumplimiento:** 100%

---

## Demo Realizado

Se demostraron las funcionalidades completas del sistema en entorno local (http://localhost:5000). El flujo de la demo incluyó:

### 1. Autenticación (HU-22)
- Inicio de sesión con credenciales de administrador (`Admin Principal` / `farmacia123`).
- Verificación de redirección a dashboard tras login exitoso.
- Intento de acceso a ruta protegida sin autenticación → redirección a login.
- Cierre de sesión y limpieza de token.

### 2. Consulta de Medicamentos (HU-04 y HU-05)
- Búsqueda por nombre parcial (ej: "amoxi" → lista de amoxicilinas).
- Vista de detalle con información completa (precio, stock, laboratorio, lote, vencimiento).
- Búsqueda por código de barras (simulado con entrada manual).
- Mensaje informativo para código no encontrado.

### 3. Catálogo CRUD (HU-24)
- Listado completo de productos con paginación.
- Creación de nuevo producto con validación de campos obligatorios y código de barras único.
- Edición de producto existente (cambio de precio y stock).
- Eliminación (soft delete — producto marcado como inactivo).
- Verificación de consistencia tras cada operación.

### 4. Registro de Venta (HU-01)
- Flujo POS: búsqueda de producto, agregar al carrito, ajustar cantidades.
- Cálculo automático del total.
- Validación de stock insuficiente (intento de vender más stock del disponible → error controlado).
- Confirmación de venta y generación de vista de comprobante.
- Verificación de descuento de stock en catálogo post-venta.

### 5. Dashboard KPIs (HU-23)
- Visualización de 8 tarjetas KPI: total productos, bajo stock, vencidos, por vencer, ventas hoy (cantidad y monto), compras del mes.
- Panel de alertas de vencimiento con codificación por color (rojo ≤7 días, amarillo ≤30 días).
- Top 10 productos más vendidos en los últimos 30 días.
- Auto-refresh cada 60 segundos.

---

## Capturas de Pantalla

> Las capturas de pantalla del sistema funcional se encuentran disponibles en el directorio `Docs/screenshots/` del repositorio:
>
> - `login.png` — Pantalla de inicio de sesión
> - `dashboard.png` — Dashboard con KPIs y alertas
> - `catalogo.png` — Listado de productos con acciones CRUD
> - `venta.png` — Interfaz POS con carrito de compras
> - `detalle_producto.png` — Vista detalle de medicamento

---

## Historias NO Completadas

Todas las historias planificadas para el Sprint 1 fueron completadas exitosamente. No hubo historias pendientes ni canceladas.

---

## Aceptación del Product Owner

> **Delsy Noelia Cuellar Chung**, en su rol de Product Owner, declara que las cinco historias de usuario del Sprint 1 cumplen con los criterios de aceptación definidos y la Definition of Done establecida. El sistema es funcional, las interfaces son intuitivas y los KPIs del dashboard reflejan correctamente los datos de la base de datos. Se otorga la aprobación formal del incremento entregado.
>
> *Firma:* Delsy Noelia Cuellar Chung
> *Fecha:* 24 de junio de 2026

---

## Burndown Chart

| Día | SP Restantes |
|-----|-------------|
| 1 (Inicio) | 26 |
| 2 | 26 |
| 3 | 24 |
| 4 | 21 |
| 5 | 18 |
| 6 | 14 |
| 7 | 10 |
| 8 | 7 |
| 9 | 4 |
| 10 (Fin) | 0 |

El burndown muestra una tendencia de cierre estable. Los primeros dos días se dedicaron a configuración del proyecto, diseño de esquema de base de datos y setup del entorno. A partir del día 3, el equipo comenzó a entregar historias completadas de forma constante, manteniendo un ritmo de ~3.25 SP por día hábil. No se requirieron cambios en el alcance ni ajustes de emergencia.

---

## Métricas del Sprint

| Métrica | Valor |
|---------|-------|
| Velocidad del equipo | 26 SP |
| Precisión de estimación | 100% (26/26) |
| Diferencia horas est. vs reales | +1h (1.3% de desviación) |
| Historias completadas | 6/6 |
| Bugs reportados post-demo | 0 |
| Pull Requests fusionados | 12 |

---

## Lecciones Identificadas (para Retrospectiva)

- La división frontend/backend por persona funcionó bien pero generó cuellos de botella en integración.
- Las estimaciones fueron precisas gracias al Planning Poker detallado.
- HU-01 (Registrar Venta) requirió más horas de las estimadas debido a la complejidad del manejo transaccional y validación de stock.
- La reutilización del componente de búsqueda entre HU-04 y HU-05 ahorró tiempo de desarrollo.

---

*Documento elaborado como parte del proyecto final de la materia Sistemas de Información II, Universidad Privada Domingo Savio.*
