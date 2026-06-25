# Tabla de Trazabilidad

La Tabla 3 presenta la matriz de trazabilidad entre las clases del modelo conceptual y los casos de uso del sistema. Cada fila vincula una clase con los casos de uso en los que participa, justificando brevemente la razón de dicha participación. Esta matriz asegura que cada clase del dominio tiene una responsabilidad identificable dentro de los flujos funcionales del sistema.

**Tabla 3**
*Matriz de Trazabilidad entre Clases y Casos de Uso*

| Clase | Casos de Uso | Justificación |
|-------|-------------|---------------|
| Producto | CU01 Registrar Venta, CU02 Consultar Medicamento, CU03 Gestionar Inventario, CU04 Registrar Entrada de Productos, CU05 Generar Alerta de Vencimiento, CU06 Generar Reporte de Ventas, CU07 Generar Reporte de Stock Mínimo, CU08 Gestionar Compras, CU10 Registrar Sustancia Controlada | Clase central del dominio; participa en toda operación que involucre medicamentos. |
| Categoria | CU02 Consultar Medicamento, CU03 Gestionar Inventario | Clasifica productos para filtrado en consultas y organización de inventario. |
| Venta | CU01 Registrar Venta, CU06 Generar Reporte de Ventas, CU10 Registrar Sustancia Controlada | Representa la transacción comercial; requerida en registro, reportes y control de sustancias. |
| DetalleVenta | CU01 Registrar Venta, CU06 Generar Reporte de Ventas | Descompone cada venta en sus líneas de producto para cálculo y reporte. |
| Cliente | CU01 Registrar Venta, CU10 Registrar Sustancia Controlada | Identifica al comprador en la transacción y en el registro de sustancias controladas. |
| Usuario | CU01 Registrar Venta, CU03 Gestionar Inventario, CU04 Registrar Entrada de Productos, CU08 Gestionar Compras, CU09 Gestionar Usuarios | Clase abstracta que define la interfaz común de operadores; requiere autenticación y registro de acción. |
| Farmaceutico | CU01 Registrar Venta, CU02 Consultar Medicamento, CU10 Registrar Sustancia Controlada | Subclase de Usuario; ejecuta funciones de venta, consulta y registro de sustancias controladas. |
| Administrador | CU03 Gestionar Inventario, CU04 Registrar Entrada de Productos, CU06 Generar Reporte de Ventas, CU07 Generar Reporte de Stock Mínimo, CU08 Gestionar Compras, CU09 Gestionar Usuarios | Subclase de Usuario; ejecuta funciones administrativas, reportes y gestión de compras. |
| Proveedor | CU04 Registrar Entrada de Productos, CU08 Gestionar Compras | Origen de los productos en entradas y contraparte en órdenes de compra. |
| Compra | CU04 Registrar Entrada de Productos, CU08 Gestionar Compras | Documenta la adquisición de stock y sustenta el ingreso de productos. |
| DetalleCompra | CU04 Registrar Entrada de Productos, CU08 Gestionar Compras | Especifica productos, cantidades y costos dentro de cada orden de compra. |
| Inventario | CU03 Gestionar Inventario, CU04 Registrar Entrada de Productos, CU05 Generar Alerta de Vencimiento, CU07 Generar Reporte de Stock Mínimo | Controla existencias; se actualiza en entradas y dispara alertas por vencimiento o stock bajo. |
| AlertaVencimiento | CU05 Generar Alerta de Vencimiento, CU07 Generar Reporte de Stock Mínimo | Notifica productos próximos a vencer y aquellos con stock mínimo. |
| SustanciaControlada | CU01 Registrar Venta, CU10 Registrar Sustancia Controlada | Marca productos sujetos a control legal; requiere registro especial en venta. |
