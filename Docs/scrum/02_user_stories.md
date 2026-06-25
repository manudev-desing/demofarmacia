# User Stories - Sistema de Gestión de Farmacia

## Product Backlog

### HU-01: Registrar venta con productos
**Como** Farmacéutico, **quiero** registrar una venta seleccionando productos del inventario **para** calcular el total y generar el comprobante.

**Criterios de Aceptación:**
1. Buscar y agregar productos por nombre o código de barras
2. Mostrar precio unitario, cantidad disponible y subtotal por línea
3. Calcular total automático con impuestos incluidos
4. Confirmar venta descontando stock en tiempo real
5. Generar comprobante (ticket/factura) en PDF

### HU-02: Procesar pago en venta
**Como** Farmacéutico, **quiero** registrar el método de pago (efectivo/tarjeta/transferencia) **para** cerrar la transacción.

**Criterios de Aceptación:**
1. Seleccionar método de pago antes de finalizar
2. Calcular cambio si pago en efectivo
3. Rechazar venta si el monto recibido es menor al total
4. Registrar el pago en el historial de ventas

### HU-03: Anular venta
**Como** Administrador, **quiero** anular una venta registrada **para** revertir el descuento de stock ante errores o devoluciones.

**Criterios de Aceptación:**
1. Buscar venta por número de comprobante o fecha
2. Solicitar confirmación antes de anular
3. Reintegrar productos al inventario automáticamente
4. Registrar motivo de anulación en el historial
5. Restringir anulación solo a usuarios con rol Administrador

### HU-04: Consultar medicamento por nombre
**Como** Farmacéutico, **quiero** buscar un medicamento por nombre comercial o genérico **para** ver su información y disponibilidad.

**Criterios de Aceptación:**
1. Buscar por nombre comercial o principio activo
2. Mostrar resultados mientras se escribe (búsqueda incremental)
3. Mostrar: stock actual, precio, laboratorio, fecha de vencimiento
4. Indicar si el medicamento requiere receta médica

### HU-05: Consultar medicamento por código de barras
**Como** Farmacéutico, **quiero** escanear o ingresar un código de barras **para** obtener la ficha completa del producto.

**Criterios de Aceptación:**
1. Ingresar código de barras manualmente o con scanner
2. Mostrar ficha completa si el código existe
3. Mostrar mensaje claro si el código no está registrado

### HU-06: Visualizar inventario completo
**Como** Administrador, **quiero** ver la lista completa del inventario **para** conocer el estado de todos los productos.

**Criterios de Aceptación:**
1. Mostrar tabla con: nombre, código, stock actual, stock mínimo, precio, vencimiento
2. Filtrar por nombre, laboratorio o categoría
3. Ordenar por cualquier columna
4. Exportar lista a CSV o Excel

### HU-07: Ajustar stock manualmente
**Como** Administrador, **quiero** ajustar el stock de un producto **para** corregir diferencias por mermas, caducidad o error de inventario.

**Criterios de Aceptación:**
1. Seleccionar producto y modificar cantidad
2. Ingresar motivo del ajuste (obligatorio)
3. Registrar auditoría con usuario, fecha y motivo
4. Validar que stock no quede negativo

### HU-08: Registrar entrada de productos
**Como** Administrador, **quiero** registrar una entrada de productos al inventario **para** reponer stock de compras realizadas.

**Criterios de Aceptación:**
1. Seleccionar proveedor de la lista registrada
2. Agregar productos con cantidad, lote y fecha de vencimiento
3. Calcular costo total de la entrada
4. Confirmar entrada actualizando stock automáticamente
5. Generar comprobante de ingreso

### HU-09: Consultar historial de entradas
**Como** Administrador, **quiero** ver el historial de entradas de productos **para** rastrear cuándo y de quién se recibió cada lote.

**Criterios de Aceptación:**
1. Listar entradas ordenadas por fecha descendente
2. Filtrar por proveedor, producto o rango de fecha
3. Ver detalle de cada entrada (productos, cantidades, lotes, vencimientos)

### HU-10: Recibir alerta de productos próximos a vencer
**Como** Administrador, **quiero** recibir una alerta automática **para** retirar productos próximos a vencer antes de que caduquen.

**Criterios de Aceptación:**
1. Generar alerta cuando un producto está a 30 días de vencer
2. Mostrar alerta en dashboard y en pantalla de inventario
3. Incluir: nombre, lote, fecha de vencimiento, días restantes
4. Marcar alerta como revisada

### HU-11: Generar reporte de productos vencidos
**Como** Administrador, **quiero** generar un reporte de productos ya vencidos **para** gestionar su baja del inventario.

**Criterios de Aceptación:**
1. Listar todos los productos con fecha de vencimiento pasada
2. Incluir: nombre, lote, cantidad, fecha de vencimiento, días vencido
3. Opción para dar de baja productos vencidos en lote
4. Exportar reporte a PDF

### HU-12: Generar reporte de ventas por período
**Como** Administrador, **quiero** generar un reporte de ventas en un rango de fechas **para** analizar ingresos y tendencias.

**Criterios de Aceptación:**
1. Seleccionar fecha inicio y fin
2. Mostrar: total de ventas, monto total, ticket promedio
3. Desglose por método de pago
4. Lista detallada de cada transacción
5. Exportar a PDF o Excel

### HU-13: Generar reporte de ventas por producto
**Como** Administrador, **quiero** ver las ventas agrupadas por producto **para** identificar los más vendidos y los de menor rotación.

**Criterios de Aceptación:**
1. Agrupar ventas por producto en el período seleccionado
2. Mostrar: cantidad vendida, ingreso total, porcentaje del total
3. Ordenar por cantidad vendida descendente
4. Incluir indicador de rentabilidad por producto

### HU-14: Generar reporte de stock mínimo
**Como** Administrador, **quiero** generar un reporte de productos con stock por debajo del mínimo **para** planificar reposiciones.

**Criterios de Aceptación:**
1. Listar productos donde stock actual < stock mínimo
2. Mostrar: stock actual, stock mínimo, diferencia, proveedor sugerido
3. Opción de generar orden de compra desde el reporte
4. Exportar reporte a PDF

### HU-15: Configurar stock mínimo por producto
**Como** Administrador, **quiero** definir el nivel de stock mínimo por producto **para** que el sistema detecte automáticando cuándo reponer.

**Criterios de Aceptación:**
1. Editar stock mínimo en la ficha del producto
2. Validar que stock mínimo sea menor o igual al stock actual
3. Guardar configuración con registro de auditoría

### HU-16: Registrar orden de compra
**Como** Administrador, **quiero** crear una orden de compra a un proveedor **para** solicitar productos faltantes o próximos a agotarse.

**Criterios de Aceptación:**
1. Seleccionar proveedor de la lista
2. Agregar productos con cantidad solicitada y precio unitario acordado
3. Calcular total de la orden automáticamente
4. Guardar orden con estado "Pendiente"
5. Editar orden mientras esté en estado Pendiente

### HU-17: Confirmar recepción de compra
**Como** Administrador, **quiero** confirmar la recepción de una orden de compra **para** transformarla en entrada de inventario.

**Criterios de Aceptación:**
1. Buscar orden de compra por número o proveedor
2. Marcar orden como "Recibida"
3. Crear entrada de inventario automática con los productos recibidos
4. Registrar lote y fecha de vencimiento al recibir
5. Actualizar estado de la orden a "Completada"

### HU-18: Crear usuario del sistema
**Como** Administrador, **quiero** crear usuarios con rol y contraseña **para** controlar el acceso al sistema.

**Criterios de Aceptación:**
1. Ingresar: nombre, email, usuario, contraseña, rol (Farmacéutico/Administrador)
2. Validar que email y usuario no existan
3. Exigir contraseña con mínimo 8 caracteres
4. Crear usuario con estado Activo por defecto

### HU-19: Gestionar roles y permisos
**Como** Administrador, **quiero** editar roles y desactivar usuarios **para** mantener la seguridad del sistema.

**Criterios de Aceptación:**
1. Cambiar rol de un usuario existente
2. Desactivar usuario sin eliminarlo
3. Bloquear sesión de usuario desactivado al próximo intento de login
4. Registrar cambios en bitácora de auditoría

### HU-20: Registrar venta de sustancia controlada
**Como** Farmacéutico, **quiero** registrar una venta de sustancia controlada con datos del comprador **para** cumplir la normativa legal.

**Criterios de Aceptación:**
1. Solicitar: nombre, documento, dirección y firma del comprador
2. Registrar dosis y cantidad exacta vendida
3. Asociar la venta al lote específico del producto
4. Marcar la transacción en el reporte de controlados
5. Rechazar venta si faltan datos obligatorios del comprador

### HU-21: Generar reporte de sustancias controladas
**Como** Administrador, **quiero** generar un reporte mensual de ventas de sustancias controladas **para** presentar a la autoridad sanitaria.

**Criterios de Aceptación:**
1. Seleccionar mes y año del reporte
2. Listar todas las transacciones de controlados en el período
3. Incluir: producto, cantidad, datos del comprador, lote, fecha
4. Formato compatible con requisitos de DIGEMID
5. Exportar a PDF firmado digitalmente

### HU-22: Iniciar sesión en el sistema
**Como** Farmacéutico o Administrador, **quiero** iniciar sesión con usuario y contraseña **para** acceder al sistema según mi rol.

**Criterios de Aceptación:**
1. Ingresar usuario y contraseña en pantalla de login
2. Validar credenciales contra base de datos
3. Redirigir al dashboard según el rol del usuario
4. Bloquear acceso tras 3 intentos fallidos por 15 minutos
5. Mostrar mensaje de error sin revelar si usuario existe

### HU-23: Visualizar dashboard con KPIs
**Como** Administrador, **quiero** ver un dashboard con indicadores clave **para** monitorear el estado del negocio de un vistazo.

**Criterios de Aceptación:**
1. Mostrar: ventas del día, ventas del mes, total productos, alertas activas
2. Gráfico de ventas de los últimos 7 días
3. Top 5 productos más vendidos del mes
4. Alertas de stock mínimo y vencimiento visibles
5. Actualizar datos en tiempo real o al recargar

### HU-24: Gestionar catálogo de productos
**Como** Administrador, **quiero** crear y editar productos en el catálogo **para** mantener la base de datos actualizada.

**Criterios de Aceptación:**
1. Crear producto con: nombre, código de barras, laboratorio, presentación, precio, stock mínimo, categoría
2. Editar campos de un producto existente
3. Activar o desactivar producto (sin eliminar)
4. Validar código de barras único por producto

### HU-25: Gestionar proveedores
**Como** Administrador, **quiero** registrar y gestionar proveedores **para** tenerlos disponibles al crear órdenes de compra.

**Criterios de Aceptación:**
1. Registrar proveedor con: RUC, razón social, dirección, teléfono, email, contacto
2. Editar datos de proveedor existente
3. Activar o desactivar proveedor
4. Buscar proveedor por RUC o razón social
5. Ver historial de compras por proveedor

---

## Mapeo Use Case - User Story

| Use Case | User Stories |
|---|---|
| CU01 - Registrar Venta | HU-01, HU-02, HU-03 |
| CU02 - Consultar Medicamento | HU-04, HU-05 |
| CU03 - Gestionar Inventario | HU-06, HU-07 |
| CU04 - Registrar Entrada de Productos | HU-08, HU-09 |
| CU05 - Generar Alerta de Vencimiento | HU-10, HU-11 |
| CU06 - Generar Reporte de Ventas | HU-12, HU-13 |
| CU07 - Generar Reporte de Stock Mínimo | HU-14, HU-15 |
| CU08 - Gestionar Compras | HU-16, HU-17 |
| CU09 - Gestionar Usuarios | HU-18, HU-19 |
| CU10 - Registrar Sustancia Controlada | HU-20, HU-21 |
| Login / Autenticación | HU-22 |
| Dashboard / KPIs | HU-23 |
| Catálogo de Productos | HU-24 |
| Gestión de Proveedores | HU-25 |
