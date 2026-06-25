# Trazabilidad General del Portafolio UML

La trazabilidad es un mecanismo de aseguramiento de la calidad que vincula cada elemento del modelo con los requisitos funcionales que lo justifican, garantizando que no existan artefactos sin propósito ni funcionalidades sin respaldo estructural (Booch, Rumbaugh & Jacobson, 2005). El presente capítulo consolida la matriz de trazabilidad completa del portafolio UML de Farmacia Integración del Norte, extendiendo la tabla presentada en el capítulo de trazabilidad inicial (Tabla 3 de la sección 5) y agregando nuevas dimensiones que conectan los diagramas de secuencia, actividad y despliegue con los casos de uso del sistema y las capas de la arquitectura. Este ejercicio de verificación cruzada asegura la coherencia horizontal del modelo: cada clase, cada interacción y cada nodo de infraestructura responde a una necesidad funcional o estructural identificada durante la fase de análisis.

**Tabla 1**
*Matriz de trazabilidad entre clases del modelo conceptual y casos de uso (ampliada)*

| Clase | Casos de Uso | Justificación |
|-------|-------------|---------------|
| Producto | CU01 Registrar Venta, CU02 Consultar Medicamento, CU03 Gestionar Inventario, CU04 Registrar Entrada de Productos, CU05 Generar Alerta de Vencimiento, CU06 Generar Reporte de Ventas, CU07 Generar Reporte de Stock Mínimo, CU08 Gestionar Compras, CU10 Registrar Sustancia Controlada | Clase central del dominio; participa en toda operación que involucre medicamentos, incluyendo reportes de ventas y compras. |
| Categoria | CU02 Consultar Medicamento, CU03 Gestionar Inventario | Clasifica productos para filtrado en consultas y organización del inventario. |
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

**Tabla 2**
*Matriz de trazabilidad entre diagramas de secuencia y casos de uso*

| Diagrama de Secuencia | Casos de Uso | Justificación |
|-----------------------|-------------|---------------|
| SD Registrar Venta (Figura 3) | CU01 Registrar Venta, CU02 Consultar Medicamento, CU05 Generar Alerta de Vencimiento, CU10 Registrar Sustancia Controlada | Modela el flujo temporal de la venta incluyendo la consulta obligatoria de medicamento (include), la alerta condicional de vencimiento (extend) y el registro condicional de sustancias controladas (extend). |
| SD Gestionar Inventario (Figura 4) | CU03 Gestionar Inventario, CU05 Generar Alerta de Vencimiento | Representa la interacción del administrador con el sistema para consultar y ajustar existencias, con verificación obligatoria de vencimientos integrada mediante include. |
| SD Gestionar Compras (Figura 5) | CU08 Gestionar Compras, CU07 Generar Reporte de Stock Mínimo | Modela la planificación y registro de órdenes de compra, cuyo paso inicial obligatorio es la generación del reporte de stock mínimo (include). |

**Tabla 3**
*Matriz de trazabilidad entre diagramas de actividad y casos de uso*

| Diagrama de Actividad | Casos de Uso | Justificación |
|-----------------------|-------------|---------------|
| AD Proceso Venta (Figura 6) | CU01 Registrar Venta, CU02 Consultar Medicamento, CU05 Generar Alerta de Vencimiento, CU10 Registrar Sustancia Controlada | Modela el flujo completo del proceso de dispensación en carriles, integrando las verificaciones de vencimiento y sustancias controladas como nodos de decisión. |
| AD Proceso Compra (Figura 7) | CU04 Registrar Entrada de Productos, CU07 Generar Reporte de Stock Mínimo, CU08 Gestionar Compras | Representa el flujo de aprovisionamiento desde la detección de stock mínimo hasta el registro de entrada, incluyendo el nodo de verificación de conformidad. |

**Tabla 4**
*Matriz de trazabilidad entre nodos del diagrama de despliegue y capas del sistema*

| Nodo del Diagrama de Despliegue | Capa del Sistema | Función |
|---------------------------------|-----------------|---------|
| Navegador Web (Cliente) | Capa de Presentación | Ejecuta la interfaz de usuario HTML5, CSS3 y JavaScript; canaliza las solicitudes del farmacéutico y administrador hacia el servidor de aplicaciones. |
| Servidor de Aplicaciones (Apache Tomcat 10 + Spring Boot 3) | Capa de Negocio | Aloja los controladores REST, servicios de dominio (ProductoService, VentaService, AlertaService, CompraService) y el motor de alertas programado. |
| Servidor de Base de Datos (PostgreSQL 15) | Capa de Datos | Persiste todas las entidades del modelo relacional (Producto, Venta, Cliente, Usuario, etc.) y garantiza transacciones ACID. |
| Impresora de Recibos | Capa de Periféricos | Genera los comprobantes físicos de venta y reportes administrativos mediante protocolo TCP/IP RAW. |

Las matrices presentadas en las Tablas 1 a 4 constituyen un instrumento de validación integral del portafolio UML. La Tabla 1 verifica que toda clase del modelo conceptual participa en al menos un caso de uso, descartando elementos superfluos o huérfanos. Las Tablas 2 y 3 confirman que los diagramas de comportamiento (secuencia y actividad) cubren los casos de uso críticos del sistema y no introducen flujos sin respaldo funcional. La Tabla 4, finalmente, vincula la infraestructura física propuesta con las capas lógicas de la arquitectura, asegurando que cada nodo de despliegue tiene una responsabilidad asignada dentro del modelo. En conjunto, este ejercicio de trazabilidad demuestra la coherencia interna del portafolio y su alineación con los requisitos identificados durante el análisis del dominio farmacéutico.
