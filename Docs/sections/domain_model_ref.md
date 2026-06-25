# Domain Model Reference — Farmacia Integración del Norte

> Derivado exclusivamente de Contexto.txt (entrevista + diagnóstico)

## Actores (3)

| Actor | Descripción | Fuente (Contexto.txt) |
|-------|-------------|----------------------|
| **Farmacéutico (Cajero/Vendedor)** | Personal de mostrador. Registra ventas, consulta medicamentos, atiende clientes. Opera en turnos. 3 operadores. | Pregunta 5: "3 operadores organizados por turnos" |
| **Administrador (Gerente)** | Gestiona inventario, compras, reportes, usuarios. Acceso a funciones administrativas y financieras. | Pregunta 6: "diferenciar funciones de ventas... tareas administrativas y financieras reservadas para gerencia" |
| **Sistema de Facturación** | Sistema externo para facturación electrónica (futuro). Inicialmente: comprobantes de Control Interno. | Pregunta 8: "facturación electrónica de la autoridad tributaria" |

## Casos de Uso (10)

| # | Caso de Uso | Descripción | Actor Primario | Fuente |
|---|-------------|-------------|----------------|--------|
| CU01 | **Registrar Venta** | Registrar dispensación de medicamentos a cliente. Calcular total, generar comprobante interno, descontar stock. | Farmacéutico | Pregunta 4 (proceso de ventas), Sección II.4 |
| CU02 | **Consultar Medicamento** | Buscar fármaco por nombre. Ver precio, stock disponible, fechas de vencimiento, ubicación. | Farmacéutico | Sección II.5: "acceso inmediato a denominación, existencias, costos" |
| CU03 | **Gestionar Inventario** | Controlar stock: entradas, salidas, ajustes. Conciliar inventario físico vs sistema. | Administrador | Pregunta 1, Sección II.2, II.8 |
| CU04 | **Registrar Entrada de Productos** | Ingresar nueva mercancía al sistema tras recepción física. Registrar lote, fecha vencimiento, cantidad, proveedor. | Administrador | Sección II.1: "transcripción manual de facturas antes del almacenamiento" |
| CU05 | **Generar Alerta de Vencimiento** | Sistema emite alertas visuales automáticas sobre productos próximos a caducar o vencidos. | Sistema (automático) | Preguntas 7, 10; Sección II.3 |
| CU06 | **Generar Reporte de Ventas** | Producir reporte: productos más vendidos, ventas por período, tendencias de demanda. | Administrador | Pregunta 7 (reportería), Sección II.7 |
| CU07 | **Generar Reporte de Stock Mínimo** | Listar productos bajo stock mínimo. Apoyar planificación de compras. | Administrador | Sección II.7: "optimizar planificación de compras mediante reportes de stock mínimo" |
| CU08 | **Gestionar Compras** | Planificar y registrar compras a proveedores basado en datos (stock mínimo, demanda). | Administrador | Sección II.6: "adquisiciones basadas en observación visual... sin respaldo estadístico" |
| CU09 | **Gestionar Usuarios** | Crear y administrar perfiles de acceso (ventas vs administración/gerencia). | Administrador | Pregunta 6: "perfiles o niveles de seguridad para el acceso" |
| CU10 | **Registrar Sustancia Controlada** | Registrar dispensación de medicamentos con control especial. Vincular receta, documento paciente. | Farmacéutico | Pregunta 9: "sustancias de control especial que demandan registro diferenciado y riguroso" |

## Relaciones entre Casos de Uso

| Relación | Origen | Destino | Tipo | Justificación |
|----------|--------|---------|------|---------------|
| R01 | Registrar Venta | Consultar Medicamento | <<include>> | Toda venta requiere consultar el medicamento (precio, stock) |
| R02 | Registrar Venta | Generar Alerta de Vencimiento | <<extend>> | Si el producto está próximo a vencer, se alerta al farmacéutico |
| R03 | Registrar Venta | Registrar Sustancia Controlada | <<extend>> | Si el producto es controlado, se requiere registro especial |
| R04 | Gestionar Inventario | Generar Alerta de Vencimiento | <<include>> | El control de inventario siempre verifica fechas de vencimiento |
| R05 | Gestionar Compras | Generar Reporte de Stock Mínimo | <<include>> | Las compras se basan en reportes de stock mínimo |
| R06 | Registrar Entrada de Productos | Gestionar Inventario | <<include>> | Toda entrada de productos actualiza el inventario |

## Clases (12)

### 1. Producto (Medicamento)
- **Propósito**: Representa cada medicamento o producto farmacéutico en el catálogo.
- **Atributos**: +idProducto: int, +nombre: String, +descripcion: String, +precioVenta: Decimal, +precioCompra: Decimal, +stockActual: int, +stockMinimo: int, +fechaVencimiento: Date, +lote: String, +presentacion: String, +ubicacion: String, +esControlado: boolean
- **Métodos**: +actualizarStock(cantidad: int): void, +verificarVencimiento(): int, +estaBajoStockMinimo(): boolean
- **Fuente**: Sección II.5 (denominación, existencias, costos, alertas), Pregunta 7

### 2. Categoria
- **Propósito**: Clasifica productos por tipo terapéutico o función.
- **Atributos**: +idCategoria: int, +nombre: String, +descripcion: String
- **Métodos**: +listarProductos(): List\<Producto\>
- **Fuente**: Inferido del dominio farmacéutico (organización de catálogo)

### 3. Venta
- **Propósito**: Registra cada transacción de venta en mostrador.
- **Atributos**: +idVenta: int, +fecha: DateTime, +total: Decimal, +tipoComprobante: String, +idUsuario: int, +idCliente: int
- **Métodos**: +calcularTotal(): Decimal, +generarComprobante(): String, +registrarDetalle(detalle: DetalleVenta): void
- **Fuente**: Sección II.4 (proceso de ventas, cálculos manuales, anotaciones), Pregunta 8 (comprobantes)

### 4. DetalleVenta
- **Propósito**: Línea individual dentro de una venta (producto + cantidad + precio).
- **Atributos**: +idDetalleVenta: int, +idVenta: int, +idProducto: int, +cantidad: int, +precioUnitario: Decimal, +subtotal: Decimal
- **Métodos**: +calcularSubtotal(): Decimal, +validarStockSuficiente(): boolean
- **Fuente**: Sección II.4 (cálculos manuales, verificación de precios)

### 5. Cliente
- **Propósito**: Registro básico de clientes (la mayoría de ventas son sin identificación).
- **Atributos**: +idCliente: int, +nombre: String, +documento: String, +telefono: String
- **Métodos**: +buscarPorDocumento(doc: String): Cliente
- **Fuente**: Inferido del dominio (ventas en mostrador, sustancias controladas requieren registro)

### 6. Usuario (Empleado)
- **Propósito**: Representa a los operadores del sistema (farmacéuticos y administrador).
- **Atributos**: +idUsuario: int, +nombre: String, +rol: String, +turno: String, +activo: boolean, +password: String
- **Métodos**: +autenticar(password: String): boolean, +tienePermiso(accion: String): boolean
- **Fuente**: Preguntas 5 (3 operadores), 6 (perfiles de acceso)

### 7. Proveedor
- **Propósito**: Registro de empresas que abastecen de medicamentos a la farmacia.
- **Atributos**: +idProveedor: int, +nombre: String, +contacto: String, +telefono: String, +direccion: String
- **Métodos**: +listarProductosSuministrados(): List\<Producto\>
- **Fuente**: Sección II.6 (adquisiciones, aprovisionamiento)

### 8. Compra
- **Propósito**: Registro de adquisiciones de mercancía a proveedores.
- **Atributos**: +idCompra: int, +fecha: DateTime, +total: Decimal, +nroFactura: String, +idProveedor: int, +idUsuario: int
- **Métodos**: +calcularTotal(): Decimal, +registrarDetalle(detalle: DetalleCompra): void
- **Fuente**: Sección II.1 (recepción de mercancía, transcripción de facturas)

### 9. DetalleCompra
- **Propósito**: Línea individual de una compra (producto + cantidad + precio de compra).
- **Atributos**: +idDetalleCompra: int, +idCompra: int, +idProducto: int, +cantidad: int, +precioUnitario: Decimal, +subtotal: Decimal
- **Métodos**: +calcularSubtotal(): Decimal
- **Fuente**: Sección II.1

### 10. Inventario
- **Propósito**: Registro de movimientos de stock (entradas, salidas, ajustes) para trazabilidad.
- **Atributos**: +idMovimiento: int, +idProducto: int, +tipoMovimiento: String, +cantidad: int, +fecha: DateTime, +motivo: String, +idUsuario: int
- **Métodos**: +registrarMovimiento(): void, +consultarHistorial(idProducto: int): List\<Inventario\>
- **Fuente**: Pregunta 1 (registro de transacciones e inventario), Sección II.8 (conciliación)

### 11. AlertaVencimiento
- **Propósito**: Registro de alertas generadas por productos próximos a caducar o vencidos.
- **Atributos**: +idAlerta: int, +idProducto: int, +fechaVencimiento: Date, +diasRestantes: int, +estado: String, +fechaGeneracion: DateTime
- **Métodos**: +generarAlertas(): List\<AlertaVencimiento\>, +marcarAtendida(): void
- **Fuente**: Preguntas 7, 10; Sección II.3 (detección aleatoria actual)

### 12. SustanciaControlada
- **Propósito**: Registro especial de dispensación de medicamentos con control legal.
- **Atributos**: +idRegistro: int, +idVenta: int, +idProducto: int, +nroReceta: String, +documentoPaciente: String, +medicoPrescriptor: String, +fechaDispensacion: DateTime
- **Métodos**: +validarReceta(): boolean, +generarRegistroLegal(): String
- **Fuente**: Pregunta 9: "sustancias de control especial que demandan registro diferenciado y riguroso"

## Relaciones entre Clases

| # | Origen | Destino | Tipo | Multiplicidad | Justificación |
|----|--------|---------|------|---------------|---------------|
| C01 | Producto | Categoria | Asociación | * → 1 | Cada producto pertenece a una categoría |
| C02 | Venta | Usuario | Asociación | * → 1 | Cada venta es realizada por un farmacéutico |
| C03 | Venta | Cliente | Asociación | * → 0..1 | Venta puede o no tener cliente registrado |
| C04 | Venta | DetalleVenta | Composición | 1 → 1..* | Venta se compone de detalles; detalles no existen sin venta |
| C05 | DetalleVenta | Producto | Asociación | * → 1 | Cada línea de venta refiere a un producto |
| C06 | Compra | Proveedor | Asociación | * → 1 | Cada compra es a un proveedor |
| C07 | Compra | Usuario | Asociación | * → 1 | Cada compra es registrada por un administrador |
| C08 | Compra | DetalleCompra | Composición | 1 → 1..* | Compra se compone de detalles de compra |
| C09 | DetalleCompra | Producto | Asociación | * → 1 | Cada línea de compra refiere a un producto |
| C10 | Inventario | Producto | Asociación | * → 1 | Cada movimiento refiere a un producto |
| C11 | Inventario | Usuario | Asociación | * → 1 | Cada movimiento es registrado por un usuario |
| C12 | AlertaVencimiento | Producto | Asociación | * → 1 | Cada alerta corresponde a un producto |
| C13 | SustanciaControlada | Venta | Asociación | * → 1 | Registro especial asociado a venta de producto controlado |
| C14 | SustanciaControlada | Producto | Asociación | * → 1 | Refiere al producto controlado específico |

## Jerarquía de Usuarios (Herencia)

```
Usuario (abstracta)
├── Farmaceutico (rol = "farmaceutico")
└── Administrador (rol = "administrador")
```
