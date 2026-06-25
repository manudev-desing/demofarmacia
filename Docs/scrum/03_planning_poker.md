# Planning Poker - Estimacion de Historias de Usuario

**Equipo:** 2 desarrolladores (Delsy Noelia Cuellar Chung, Freddy Emmanuel Ponce)
**Proyecto:** Farmacia - Sistema de Gestion
**Sprints totales:** 3
**Secuencia:** Fibonacci (1, 2, 3, 5, 8, 13, 21)
**Herramienta:** planningpoker.live

---

## Proceso de Planning Poker

### 1. Preparacion

- Product Owner (docente) presenta cada historia de usuario.
- Equipo accede a sala en planningpoker.live con baraja virtual.
- Solo se usan cartas: 1, 2, 3, 5, 8, 13, 21.

### 2. Ronda de Estimacion

Por cada historia:

1. **Discusion breve** (2-3 min). PO aclara dudas. Equipo habla de alcance tecnico.
2. **Voto privado.** Cada miembro vota en planningpoker.live sin ver el voto del otro.
3. **Revelacion simultanea.** Planningpoker.live muestra ambos votos al mismo tiempo.

### 3. Manejo de Divergencias

Regla: si diferencia entre voto mayor y menor > 2 puntos:

1. **Voto mayor** explica por que.
2. **Voto menor** explica por que.
3. Discusion abierta (2 min).
4. **Re-votacion** en planningpoker.live.
5. Si persiste divergencia, equipo negocia hasta consenso. PO puede decidir si romper empate.

### 4. Criterios para Estimacion

| Puntos | Significado | Ejemplo |
|--------|-------------|---------|
| 1 | Trivial. Una pantalla, CRUD sin joins. | Consulta simple |
| 2 | Sencillo. CRUD con validacion basica. | Gestion proveedores, categorias |
| 3 | Medio-bajo. Logica adicional o joins. | Login con roles, historial de entradas |
| 5 | Medio. Transacciones, varias tablas. | Venta con stock, entrada producto, reportes |
| 8 | Complejo. Multiples componentes o logica externa. | Dashboard, inventario, alertas, controlados |
| 13 | Muy complejo. Fuera de alcance para proyecto universitario. | Integracion externa, IA, blockchain |

---

## Backlog de Historias con Estimaciones

| # | Historia | Pts | Votos Iniciales | Voto Final | Racional |
|---|----------|-----|-----------------|------------|----------|
| 1 | HU-22: Iniciar sesion en el sistema | 3 | 3, 3 | **3** | Autenticacion usuario/contrasena, redirect por rol, bloqueo 3 intentos. Sin JWT complejo. |
| 2 | HU-04: Consultar medicamento por nombre | 2 | 2, 2 | **2** | Busqueda incremental read-only. Mostrar stock, precio, laboratorio, vencimiento. |
| 3 | HU-05: Consultar medicamento por codigo de barras | 2 | 2, 2 | **2** | Escanear o tipear codigo. Mostrar ficha producto. Read-only. |
| 4 | HU-24: Gestionar catalogo de productos | 5 | 5, 5 | **5** | CRUD productos con codigo de barras, laboratorio, presentacion, precio. Validacion unique. |
| 5 | HU-25: Gestionar proveedores | 2 | 2, 2 | **2** | CRUD proveedores con RUC, contacto. Sin logica adicional. |
| 6 | HU-06: Visualizar inventario completo | 3 | 3, 3 | **3** | Tabla con filtros y ordenacion. Exportacion CSV/Excel. Sin logica transaccional. |
| 7 | HU-07: Ajustar stock manualmente | 5 | 5, 5 | **5** | Ajuste con motivo obligatorio. Auditoria y validacion stock no negativo. |
| 8 | HU-01: Registrar venta con productos | 8 | 5, 8 | **8** | Ver Detalle de Divergencias abajo. Validacion stock en tiempo real, calculo impuestos, PDF comprobante. |
| 9 | HU-02: Procesar pago en venta | 3 | 3, 3 | **3** | Seleccion metodo pago, calculo cambio, rechazar si monto insuficiente. |
| 10 | HU-03: Anular venta | 5 | 5, 5 | **5** | Anular transaccion, reintegrar stock, bitacora de auditoria. Restriccion solo Admin. |
| 11 | HU-08: Registrar entrada de productos | 5 | 5, 5 | **5** | Seleccionar proveedor, agregar productos con lote y vencimiento. Actualizar stock automatico. |
| 12 | HU-09: Consultar historial de entradas | 2 | 2, 2 | **2** | Listar entradas por fecha descendente. Filtros por proveedor, producto o rango fecha. |
| 13 | HU-10: Recibir alerta de productos proximos a vencer | 8 | 5, 13 | **8** | Ver Detalle de Divergencias abajo. Alerta a 30 dias, dashboard widget, marcar como revisada. |
| 14 | HU-11: Generar reporte de productos vencidos | 3 | 3, 3 | **3** | Listar vencidos, opcion baja en lote, exportar PDF. Consulta con filtro fecha. |
| 15 | HU-12: Generar reporte de ventas por periodo | 5 | 5, 5 | **5** | Rango fechas, total ventas, ticket promedio, desglose por metodo pago. Exportacion. |
| 16 | HU-13: Generar reporte de ventas por producto | 5 | 5, 5 | **5** | Agrupar por producto, cantidad vendida, ingreso total, rentabilidad. |
| 17 | HU-14: Generar reporte de stock minimo | 5 | 5, 5 | **5** | Listar productos con stock bajo, diferencia, proveedor. Opcion orden de compra. |
| 18 | HU-15: Configurar stock minimo por producto | 2 | 2, 2 | **2** | Editar stock minimo en ficha producto. Validacion basica. Auditoria. |
| 19 | HU-16: Registrar orden de compra | 5 | 5, 5 | **5** | Crear orden con proveedor, productos, cantidades. Calculo total automatico. Estado Pendiente. |
| 20 | HU-17: Confirmar recepcion de compra | 5 | 5, 5 | **5** | Marcar orden como Recibida, crear entrada inventario automatica, lotes y vencimientos. |
| 21 | HU-18: Crear usuario del sistema | 3 | 3, 3 | **3** | Formulario con nombre, email, usuario, contrasena, rol. Validacion email unico. |
| 22 | HU-19: Gestionar roles y permisos | 3 | 3, 3 | **3** | Editar roles, desactivar usuarios, bloquear sesion. Bitacora de auditoria. |
| 23 | HU-20: Registrar venta de sustancia controlada | 8 | 5, 13 | **8** | Ver Detalle de Divergencias abajo. Datos comprador, dosis, lote, flag regulatorio, rechazo si datos incompletos. |
| 24 | HU-21: Generar reporte de sustancias controladas | 5 | 5, 5 | **5** | Reporte mensual formato DIGEMID. Listar transacciones, datos comprador. Exportar PDF. |
| 25 | HU-23: Visualizar dashboard con KPIs | 8 | 13, 8 | **8** | Ver Detalle de Divergencias abajo. Ventas dia/mes, top 5 productos, alertas, grafico 7 dias. |

**Total de puntos:** 110

---

## Detalle de Divergencias

### Divergencia 1: HU-01 - Registrar venta con productos (8 pts)

**Delsy (5):** "Es un INSERT con descuento de stock. Similar a otras operaciones. Select de producto, insert en venta, update stock."

**Freddy (8):** "Tiene validacion de stock en tiempo real. Si 2 usuarios venden el mismo producto, hay condicion de carrera. Tambien calculo de impuestos automatico y generacion de PDF del comprobante. Son 3 componentes distintos que deben coordinarse en una transaccion."

**Resolucion:** Delsy acepta que la concurrencia y la generacion de PDF agregan complejidad no evidente a simple vista. Re-votacion: Delsy 8, Freddy 8. **Consenso: 8.**

### Divergencia 2: HU-10 - Recibir alerta de productos proximos a vencer (8 pts)

**Delsy (5):** "Es una consulta SQL con filtro WHERE fecha_vencimiento <= GETDATE()+30. Una linea de codigo."

**Freddy (13):** "Requiere logica programada (background job) que se ejecute diariamente. Integracion con widget en dashboard. Indicador visual de dias restantes con codigo de colores. Funcionalidad de marcar como revisada. La consulta debe ser eficiente con miles de productos."

**Resolucion:** Freddy explica que no es solo la consulta sino el mecanismo de alerta recurrente y su presentacion en UI. Delsy argumenta que una vista agendada y un widget simple bastan para MVP. Acuerdan que es un feature autonomo de mediana complejidad con multiples capas. Re-votacion: Delsy 8, Freddy 8. **Consenso: 8.**

### Divergencia 3: HU-20 - Registrar venta de sustancia controlada (8 pts)

**Delsy (5):** "Son campos extra en el formulario de venta mas un flag. El core es el mismo que HU-01."

**Freddy (13):** "Implica cumplimiento normativo real ante DIGEMID. Validar estructura completa de receta, datos obligatorios del comprador (nombre, documento, direccion, firma). Reporte separado mensual. Si falta algun dato obligatorio, rechazar la transaccion. No es solo UI, es logica regulatoria con consecuencias legales."

**Resolucion:** Delsy reconoce que los requisitos legales agregan validaciones y flujos condicionales. Freddy acepta que el template de venta existente (HU-01) se reutiliza como base. Punto medio: flujo condicional sobre misma base con validaciones extras y reporte separado. Re-votacion: Delsy 8, Freddy 8. **Consenso: 8.**

### Divergencia 4: HU-23 - Visualizar dashboard con KPIs (8 pts)

**Delsy (13):** "Dashboard requiere multiples fuentes de datos: ventas del dia, ventas del mes, total productos, alertas activas, top 5 productos mas vendidos, grafico 7 dias. Varias consultas pesadas sobre tablas grandes. Podria necesitar cache y actualizacion en tiempo real."

**Freddy (8):** "Son 5-6 consultas de agregacion SELECT COUNT/SUM con GROUP BY. Una libreria de graficos basica. Para MVP no necesita tiempo real ni cache. Un boton de recargar o refresco al cargar pagina es suficiente."

**Resolucion:** Freddy convence a Delsy de que la primera version del dashboard no necesita tiempo real, cache, ni WebSockets. Una pagina con consultas agregadas y graficos simples de libreria estandar resuelve los KPIs solicitados. Re-votacion: Delsy 8, Freddy 8. **Consenso: 8.**

---

## Distribucion por Sprint

| Sprint | Capacidad Est. | Historias | Puntos |
|--------|---------------|-----------|--------|
| Sprint 1 | 26 pts | HU-22, HU-04, HU-24, HU-01, HU-23 (Must Have: auth, consulta medicamentos, catálogo, registrar venta, dashboard con alertas) | 26 |
| Sprint 2 | 42 pts | HU-06, HU-07, HU-15, HU-09, HU-02, HU-03, HU-08, HU-10, HU-11 (operaciones: inventario, compras, entradas, alertas vencimiento) | 42 |
| Sprint 3 | 42 pts | HU-25, HU-18, HU-19, HU-12, HU-13, HU-14, HU-16, HU-17, HU-20, HU-21 (reportes, proveedores, usuarios, sustancias controladas) | 42 |

*Nota: Sprint 2 exige coordinacion cercana por dependencias entre HU-01 y HU-02/HU-03. Sprint 3 incluye las historias mas autonomas (reportes y dashboard).*

---

## Reglas del Equipo

- **No hay estimaciones individuales.** El voto final es del equipo completo.
- **Referencia temporal:** 1 punto = 1-2 horas de trabajo real para 1 desarrollador.
- **Velocidad esperada:** 25-35 puntos por sprint (equipo 2 personas, 3 sprints).
- **Bucket:** historias > 13 puntos se descomponen en tareas mas pequenas (ninguna supera 13).
