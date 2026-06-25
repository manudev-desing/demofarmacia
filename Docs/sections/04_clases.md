# Diagrama de Clases

El diagrama de clases constituye el núcleo estructural del modelado orientado a objetos del sistema de gestión para la farmacia Integración del Norte. A partir del análisis del dominio, las entrevistas con los operadores y el diagnóstico de los procesos actuales documentados en *Contexto.txt*, se identificaron catorce clases que representan las abstracciones esenciales del negocio farmacéutico: doce clases de entidad y dos subclases por herencia (Farmaceutico y Administrador). El presente capítulo describe cada clase, sus atributos y métodos, las relaciones que las vinculan —incluyendo asociaciones, composiciones y una jerarquía de herencia— y culmina con el diagrama UML en notación PlantUML y una tabla de responsabilidades de estilo CRC (*Class-Responsibility-Collaboration*) que sintetiza la función de cada clase dentro del sistema.

## Clases del Sistema

La selección de las catorce clases (12 entidades + 2 subclases) responde a un proceso de abstracción guiado por el análisis de los diez casos de uso del sistema, los tres actores identificados (farmacéutico, administrador y sistema de facturación externo) y las necesidades expresadas por el personal de la farmacia durante la fase de relevamiento. Cada clase captura una entidad del mundo real o un concepto del dominio que requiere persistencia y comportamiento propio.

Las clases se agrupan en tres categorías conceptuales. En primer lugar, el **núcleo del catálogo**, compuesto por *Producto* y *Categoria*, modela el inventario de medicamentos disponibles para la venta y su clasificación terapéutica. En segundo lugar, el **ciclo transaccional** abarca las clases que registran el movimiento de mercancía: *Venta* y *DetalleVenta* por el lado de la dispensación al público, y *Compra* y *DetalleCompra* por el lado del aprovisionamiento desde proveedores. La clase *Inventario* actúa como registro centralizado de trazabilidad de todos los movimientos de stock, mientras que *Cliente* y *Proveedor* representan las entidades externas con las que interactúa la farmacia. En tercer lugar, el **subsistema de control** agrupa las clases que implementan funciones de seguridad y cumplimiento normativo: *Usuario* —con sus subclases *Farmaceutico* y *Administrador*— gestiona el acceso diferenciado al sistema; *AlertaVencimiento* automatiza la detección de productos caducos, una necesidad crítica manifestada reiteradamente en el diagnóstico; y *SustanciaControlada* habilita el registro diferenciado y riguroso que exigen las disposiciones legales bolivianas para medicamentos de control especial.

Esta división refleja la arquitectura de tres capas que subyace al diseño del sistema: los datos maestros (catálogo y entidades externas), las transacciones operativas (ventas y compras) y los mecanismos transversales de control (inventario, alertas, sustancias controladas y gestión de usuarios). La cantidad de catorce clases (doce de entidad más dos subclases por herencia) no es arbitraria: cada una corresponde a una responsabilidad claramente delimitada que no puede fusionarse con otra sin perder cohesión o introducir ambigüedad semántica en el modelo.

## Descripción de Clases

A continuación, se detalla cada una de las catorce clases del sistema (12 entidades + 2 subclases). Para cada clase se indica su propósito dentro del dominio, los atributos principales con sus tipos de dato y los métodos más relevantes con sus tipos de retorno. La especificación completa de todos los atributos y métodos se presenta en el diagrama UML de la sección siguiente.

### Producto

La clase *Producto* constituye la entidad central del sistema. Representa cada medicamento o producto farmacéutico disponible en el catálogo de la farmacia, incluyendo tanto medicamentos de venta libre como aquellos sujetos a control especial. Sus atributos capturan la información necesaria para la dispensación en mostrador —denominación, presentación, precio de venta y precio de compra— así como los datos logísticos imprescindibles para la gestión de inventario: stock actual, stock mínimo, número de lote, fecha de vencimiento y ubicación física en el almacén. El atributo booleano `esControlado` permite al sistema derivar automáticamente el flujo de dispensación hacia el registro especial cuando corresponde.

Los métodos de *Producto* implementan las tres operaciones más frecuentes sobre el catálogo. `actualizarStock(cantidad: int): void` ajusta el inventario tras una venta o una entrada de mercancía, `verificarVencimiento(): int` calcula los días restantes hasta la fecha de caducidad —retornando valores negativos para productos ya vencidos— y `estaBajoStockMinimo(): boolean` consulta si el producto requiere reposición, alimentando así el subsistema de compras.

### Categoria

*Categoria* proporciona una clasificación taxonómica de los productos por tipo terapéutico o función farmacológica (analgésicos, antibióticos, antihipertensivos, etc.). Esta clase, aunque sencilla en su estructura, es fundamental para la organización del catálogo y para las consultas que los farmacéuticos realizan durante la atención al cliente. Su método `listarProductos(): List<Producto>` recupera todos los medicamentos pertenecientes a una categoría, facilitando la búsqueda por familia terapéutica cuando el cliente no recuerda el nombre exacto del producto.

### Venta

*Venta* modela cada transacción de dispensación realizada en el mostrador de la farmacia. Registra la fecha y hora de la operación, el tipo de comprobante emitido (comprobante de control interno, y en el futuro factura electrónica) y el monto total calculado. La venta se asocia obligatoriamente al usuario farmacéutico que la realizó —garantizando trazabilidad de las operaciones— y opcionalmente a un cliente registrado, ya que la mayoría de las ventas en la farmacia son anónimas según lo relevado en el diagnóstico.

El método `calcularTotal(): Decimal` suma los subtotales de todas las líneas de detalle, `generarComprobante(): String` produce el texto del comprobante según el formato requerido por la farmacia, y `registrarDetalle(detalle: DetalleVenta): void` agrega una línea de producto a la venta en curso. Este último método invoca internamente `validarStockSuficiente()` sobre el detalle para prevenir ventas de productos sin existencias.

### DetalleVenta

*DetalleVenta* descompone una venta en sus líneas individuales, cada una correspondiente a un producto específico con su cantidad y precio unitario al momento de la transacción. El precio se copia desde *Producto* en el instante de la venta para preservar la integridad histórica —si el precio del producto cambia posteriormente, los detalles de ventas pasadas no se alteran—. El método `calcularSubtotal(): Decimal` multiplica cantidad por precio unitario y `validarStockSuficiente(): boolean` verifica que la cantidad solicitada no exceda el stock disponible del producto referenciado.

### Cliente

*Cliente* mantiene un registro básico de las personas que adquieren medicamentos en la farmacia. Aunque el diagnóstico reveló que la mayoría de las transacciones se realizan sin identificar al comprador, el registro de clientes es necesario para dos escenarios específicos: la dispensación de sustancias controladas, que exige documentar al paciente conforme a la normativa boliviana, y las ventas recurrentes a clientes frecuentes que solicitan comprobantes nominativos. El método estático `buscarPorDocumento(doc: String): Cliente` permite localizar rápidamente un cliente por su número de documento de identidad durante el proceso de venta.

### Usuario

*Usuario* es una clase abstracta que define la interfaz común para todos los operadores del sistema. Centraliza los atributos de identificación (`idUsuario`, `nombre`), las credenciales de acceso (`password`) y los atributos operativos (`rol`, `turno`, `activo`) que determinan qué funciones están disponibles para cada perfil. La farmacia cuenta con tres operadores organizados por turnos, más el gerente con acceso administrativo.

El método `autenticar(password: String): boolean` valida las credenciales contra el sistema, y `tienePermiso(accion: String): boolean` consulta si el usuario está autorizado para ejecutar una operación específica, implementando así el control de acceso basado en roles requerido por el cliente. De *Usuario* heredan dos subclases concretas: *Farmaceutico* (rol = "farmaceutico"), que accede a las funciones de venta, consulta de medicamentos y registro de sustancias controladas, y *Administrador* (rol = "administrador"), que accede además a las funciones de gestión de inventario, compras, reportes y administración de usuarios.

### Proveedor

*Proveedor* almacena los datos de las empresas que abastecen de medicamentos a la farmacia. La información de contacto —nombre de la persona de contacto, teléfono y dirección— es esencial para el proceso de compras, ya que el administrador necesita comunicarse con los proveedores para cotizar, negociar y coordinar entregas. El método `listarProductosSuministrados(): List<Producto>` recupera el catálogo de productos que un proveedor específico puede suministrar, facilitando la planificación de compras al contrastar necesidades de stock con la oferta disponible.

### Compra

*Compra* documenta cada adquisición de mercancía realizada a un proveedor. Además de los datos básicos de la transacción —fecha, número de factura del proveedor y monto total—, la clase registra qué usuario administrador autorizó y registró la compra, proporcionando trazabilidad administrativa. El proceso actual de la farmacia, descrito en el diagnóstico como "transcripción manual de facturas antes del almacenamiento", se automatiza mediante esta clase al digitalizar el ingreso de mercancía. El método `calcularTotal(): Decimal` suma los subtotales de los detalles y `registrarDetalle(detalle: DetalleCompra): void` agrega líneas de producto a la compra.

### DetalleCompra

*DetalleCompra* es la contraparte de *DetalleVenta* en el flujo de entrada de mercancía. Cada línea asocia un producto con la cantidad adquirida y el precio unitario de compra. El método `calcularSubtotal(): Decimal` obtiene el costo total de la línea. A diferencia del detalle de venta, el detalle de compra no requiere validación de stock —la compra justamente incrementa el stock—, pero sí actualiza el inventario del producto una vez registrada.

### Inventario

*Inventario* implementa un libro mayor de movimientos de stock que garantiza la trazabilidad completa de cada producto. Cada registro captura el tipo de movimiento —entrada por compra, salida por venta, ajuste por conciliación física o baja por vencimiento—, la cantidad afectada, la fecha, el motivo y el usuario responsable. Esta clase responde directamente a la necesidad expresada en la entrevista inicial: "se necesita un sistema informático para registro de transacciones e inventario". Los métodos `registrarMovimiento(): void` crean un nuevo asiento en el historial y `consultarHistorial(idProducto: int): List<Inventario>` recupera la trazabilidad completa de un producto, facilitando las conciliaciones periódicas entre el inventario físico y el registrado en el sistema.

### AlertaVencimiento

*AlertaVencimiento* automatiza una de las funciones más críticas identificadas en el diagnóstico: la detección de productos próximos a caducar. Actualmente, la farmacia realiza esta verificación de forma manual y aleatoria, lo que ha resultado en pérdidas por vencimiento de medicamentos no detectados a tiempo. La clase almacena para cada alerta el producto asociado, la fecha de vencimiento, los días restantes calculados y el estado (pendiente o atendida). El método de clase `generarAlertas(): List<AlertaVencimiento>` es invocado automáticamente por el sistema —típicamente mediante un proceso programado diario— y recorre el catálogo completo evaluando las fechas de vencimiento contra umbrales configurables. El método `marcarAtendida(): void` permite al administrador registrar que la alerta fue revisada y se tomó la acción correspondiente (retiro del producto, promoción por pronto vencimiento o devolución al proveedor).

### SustanciaControlada

*SustanciaControlada* materializa el requisito legal de registro diferenciado para medicamentos sujetos a control especial. Cada dispensación de un producto marcado como `esControlado = true` genera automáticamente un registro en esta clase, vinculando la venta y el producto con los datos exigidos por la normativa: número de receta médica, documento de identidad del paciente y nombre del médico prescriptor. El método `validarReceta(): boolean` verifica que los datos de la receta cumplan con los requisitos formales antes de permitir la dispensación, y `generarRegistroLegal(): String` produce un comprobante con el formato requerido para las auditorías de la autoridad sanitaria. Esta clase refleja la respuesta del sistema a la pregunta 9 del relevamiento, donde se identificó que las sustancias de control especial "demandan registro diferenciado y riguroso".

## Relaciones entre Clases

El modelo de clases establece catorce relaciones que conectan las doce entidades del sistema. Estas relaciones se clasifican en tres tipos según la semántica de UML: asociación simple, composición y herencia. Cada relación se describe a continuación con su multiplicidad y justificación de dominio.

### Relaciones de Agregación

La agregación modela una relación todo-parte donde las partes pueden existir independientemente del todo. El modelo incluye una relación de este tipo.

**Categoria → Producto.** Una categoría contiene múltiples productos. La multiplicidad es `1` (una categoría) a `*` (muchos productos): los productos pueden existir sin una categoría asignada, y una categoría puede agrupar cualquier cantidad de productos. Se representa con rombo vacío en el lado del contenedor.

### Relaciones de Asociación

Las asociaciones representan vínculos semánticos entre clases donde ambas entidades tienen un ciclo de vida independiente. Once de las catorce relaciones del modelo son de este tipo.

**Venta → Usuario.** Toda venta es realizada por un farmacéutico específico. La multiplicidad es `*` a `1`, ya que un usuario puede efectuar muchas ventas a lo largo de su turno, pero cada venta tiene exactamente un responsable. Esta asociación implementa la trazabilidad de las operaciones de mostrador.

**Venta → Cliente.** Una venta puede estar asociada opcionalmente a un cliente registrado. La multiplicidad es `*` a `0..1`, reflejando que la mayoría de las transacciones en la farmacia son anónimas, pero el sistema permite vincular un cliente cuando corresponde —por ejemplo, en ventas de sustancias controladas o cuando el cliente solicita comprobante nominativo—.

**DetalleVenta → Producto.** Cada línea de detalle de una venta refiere a un único producto del catálogo. La multiplicidad es `*` a `1`: un producto puede aparecer en múltiples líneas de detalle de distintas ventas, pero cada línea corresponde a un solo producto.

**Compra → Proveedor.** Cada compra se realiza a un único proveedor. La multiplicidad es `*` a `1`: un proveedor puede recibir múltiples compras, pero cada compra se asigna a un proveedor específico.

**Compra → Usuario.** Cada compra es registrada en el sistema por un administrador. La multiplicidad es `*` a `1`. Esta asociación garantiza que todas las adquisiciones tengan un responsable identificable para efectos de auditoría interna.

**DetalleCompra → Producto.** Análogamente a la venta, cada línea de detalle de una compra refiere a un único producto. La multiplicidad es `*` a `1`.

**Inventario → Producto.** Cada movimiento de inventario está asociado a un producto específico. La multiplicidad es `*` a `1`: un producto puede tener un historial extenso de movimientos, pero cada registro de movimiento corresponde a un solo producto.

**Inventario → Usuario.** Cada movimiento de inventario es registrado por un usuario del sistema (farmacéutico o administrador, según el tipo de operación). La multiplicidad es `*` a `1`.

**AlertaVencimiento → Producto.** Cada alerta de vencimiento corresponde a un producto específico del catálogo. La multiplicidad es `*` a `1`: un mismo producto puede generar múltiples alertas a lo largo del tiempo —por distintos lotes o por reingresos al inventario—, pero cada alerta se vincula a un único producto.

**SustanciaControlada → Venta.** Cada registro de sustancia controlada está asociado a la venta que motivó la dispensación. La multiplicidad es `*` a `1`: una venta puede contener múltiples productos controlados, generando múltiples registros de sustancia controlada, pero cada registro corresponde a una sola venta.

**SustanciaControlada → Producto.** Cada registro de sustancia controlada refiere al producto específico que motivó el control. La multiplicidad es `*` a `1`: un mismo producto controlado puede aparecer en múltiples registros de dispensación a lo largo del tiempo.

### Relaciones de Composición

La composición modela una relación de todo-parte donde las partes no pueden existir independientemente del todo. El modelo incluye dos relaciones de este tipo.

**Venta → DetalleVenta.** Una venta se compone de uno o más detalles de venta. La multiplicidad es `1` (una venta) a `1..*` (al menos un detalle): toda venta debe tener como mínimo una línea de producto, y los detalles no tienen existencia independiente de la venta que los contiene. Si se elimina una venta, todos sus detalles se eliminan en cascada.

**Compra → DetalleCompra.** Análogamente, una compra se compone de uno o más detalles de compra. La multiplicidad es `1` a `1..*`. Los detalles de compra dependen existencialmente de la compra que los contiene y se eliminan junto con ella.

### Relación de Herencia

El modelo incorpora una jerarquía de herencia que refleja la especialización de roles del personal de la farmacia.

**Usuario → Farmaceutico, Usuario → Administrador.** La clase *Usuario* es abstracta y define la interfaz común para todos los operadores del sistema. De ella heredan dos subclases concretas: *Farmaceutico*, que representa a los tres operadores de mostrador organizados por turnos, y *Administrador*, que representa al gerente con acceso a las funciones administrativas y financieras. Esta jerarquía implementa el requisito de "perfiles o niveles de seguridad para el acceso" identificado en la pregunta 6 del relevamiento. La herencia permite que ambas subclases compartan los atributos y métodos comunes definidos en *Usuario* —autenticación, control de permisos, datos de identificación— mientras especializan su comportamiento según el rol asignado. La clase *Usuario* nunca se instancia directamente: todo operador del sistema es o bien un farmacéutico o bien un administrador.

## Diagrama de Clases

A continuación, se presenta el diagrama de clases UML completo del sistema, implementado en notación PlantUML. El diagrama incluye las doce clases con sus respectivos atributos y métodos, las dos subclases de la jerarquía de herencia y las catorce relaciones con sus multiplicidades y etiquetas descriptivas.

```plantuml
@startuml
' ==========================================
' Diagrama de Clases — Farmacia Integración del Norte
' Santa Cruz, Bolivia
' ==========================================
skinparam classFontSize 12
skinparam classFontName Calibri
skinparam classAttributeFontSize 11
skinparam classPadding 8
skinparam packageStyle rectangle
skinparam linetype ortho
skinparam nodesep 60
skinparam ranksep 80

' --- Núcleo del Catálogo ---

class Producto {
  +idProducto: int
  +nombre: String
  +descripcion: String
  +precioVenta: Decimal
  +precioCompra: Decimal
  +stockActual: int
  +stockMinimo: int
  +fechaVencimiento: Date
  +lote: String
  +presentacion: String
  +ubicacion: String
  +esControlado: boolean
  --
  +actualizarStock(cantidad: int): void
  +verificarVencimiento(): int
  +estaBajoStockMinimo(): boolean
}

class Categoria {
  +idCategoria: int
  +nombre: String
  +descripcion: String
  --
  +listarProductos(): List<Producto>
}

' --- Ciclo Transaccional: Ventas ---

class Venta {
  +idVenta: int
  +fecha: DateTime
  +total: Decimal
  +tipoComprobante: String
  --
  +calcularTotal(): Decimal
  +generarComprobante(): String
  +registrarDetalle(detalle: DetalleVenta): void
}

class DetalleVenta {
  +idDetalleVenta: int
  +cantidad: int
  +precioUnitario: Decimal
  +subtotal: Decimal
  --
  +calcularSubtotal(): Decimal
  +validarStockSuficiente(): boolean
}

' --- Entidades Externas ---

class Cliente {
  +idCliente: int
  +nombre: String
  +documento: String
  +telefono: String
  --
  +buscarPorDocumento(doc: String): Cliente
}

class Proveedor {
  +idProveedor: int
  +nombre: String
  +contacto: String
  +telefono: String
  +direccion: String
  --
  +listarProductosSuministrados(): List<Producto>
}

' --- Jerarquía de Usuarios ---

abstract class Usuario {
  +idUsuario: int
  +nombre: String
  +rol: String
  +turno: String
  +activo: boolean
  +password: String
  --
  +autenticar(password: String): boolean
  +tienePermiso(accion: String): boolean
}

class Farmaceutico {
  +atenderVenta(): void
  +consultarMedicamento(nombre: String): Producto
}

class Administrador {
  +gestionarInventario(): void
  +generarReporteVentas(): void
  +gestionarUsuarios(): void
}

' --- Ciclo Transaccional: Compras ---

class Compra {
  +idCompra: int
  +fecha: DateTime
  +total: Decimal
  +nroFactura: String
  --
  +calcularTotal(): Decimal
  +registrarDetalle(detalle: DetalleCompra): void
}

class DetalleCompra {
  +idDetalleCompra: int
  +cantidad: int
  +precioUnitario: Decimal
  +subtotal: Decimal
  --
  +calcularSubtotal(): Decimal
}

' --- Subsistema de Control ---

class Inventario {
  +idMovimiento: int
  +tipoMovimiento: String
  +cantidad: int
  +fecha: DateTime
  +motivo: String
  --
  +registrarMovimiento(): void
  +consultarHistorial(idProducto: int): List<Inventario>
}

class AlertaVencimiento {
  +idAlerta: int
  +fechaVencimiento: Date
  +diasRestantes: int
  +estado: String
  +fechaGeneracion: DateTime
  --
  +generarAlertas(): List<AlertaVencimiento>
  +marcarAtendida(): void
}

class SustanciaControlada {
  +idRegistro: int
  +nroReceta: String
  +documentoPaciente: String
  +medicoPrescriptor: String
  +fechaDispensacion: DateTime
  --
  +validarReceta(): boolean
  +generarRegistroLegal(): String
}

' ==========================================
' Relaciones
' ==========================================

' --- Herencia ---
Usuario <|-- Farmaceutico
Usuario <|-- Administrador

' --- Asociaciones ---
Categoria "1" o-- "*" Producto : contiene
Venta "*" --> "1" Usuario : realizada por
Venta "*" --> "0..1" Cliente : registra a
DetalleVenta "*" --> "1" Producto : refiere a
Compra "*" --> "1" Proveedor : realizada a
Compra "*" --> "1" Usuario : registrada por
DetalleCompra "*" --> "1" Producto : refiere a
Inventario "*" --> "1" Producto : refiere a
Inventario "*" --> "1" Usuario : registrado por
AlertaVencimiento "*" --> "1" Producto : corresponde a
SustanciaControlada "*" --> "1" Venta : asociada a
SustanciaControlada "*" --> "1" Producto : refiere a

' --- Composiciones ---
Venta "1" *-- "1..*" DetalleVenta : se compone de
Compra "1" *-- "1..*" DetalleCompra : se compone de

@enduml
```

El diagrama expone visualmente la arquitectura en tres capas descrita anteriormente. En el centro del modelo se ubica *Producto*, que concentra el mayor número de relaciones entrantes: seis clases apuntan hacia él (*DetalleVenta*, *DetalleCompra*, *Inventario*, *AlertaVencimiento*, *SustanciaControlada* y *Categoria* en dirección inversa), confirmando su rol como entidad nuclear del sistema. Las clases transaccionales *Venta* y *Compra* actúan como agregados raíz de sus respectivas composiciones, encapsulando sus detalles y orquestando las operaciones de cálculo de totales y generación de comprobantes. La jerarquía de herencia de *Usuario* aparece en la parte superior derecha, reflejando su carácter transversal: tanto las ventas como las compras y los movimientos de inventario referencian a un usuario responsable.

Las composiciones garantizan la integridad referencial del modelo: un *DetalleVenta* jamás existirá sin su *Venta* contenedora, y análogamente para *DetalleCompra* y *Compra*. Las asociaciones con multiplicidad `*` a `1` reflejan una realidad operativa donde múltiples transacciones convergen sobre un mismo producto o un mismo usuario, mientras que la asociación opcional `0..1` entre *Venta* y *Cliente* captura fielmente la práctica de la farmacia de no registrar al comprador en la mayoría de las operaciones.

## Tabla de Responsabilidades de Clases

La Tabla 2 presenta una síntesis de responsabilidades en formato CRC (*Class-Responsibility-Collaboration*). Para cada una de las doce clases del sistema se indica su responsabilidad principal dentro del modelo, los atributos que la habilitan y los métodos que la implementan. Esta tabla complementa el diagrama UML al proporcionar una perspectiva funcional de cada clase.

**Tabla 2**

*Responsabilidades de las clases del sistema de gestión para Farmacia Integración del Norte*

| Clase | Responsabilidad | Atributos Clave | Métodos Clave |
|-------|----------------|-----------------|---------------|
| Producto | Representar cada medicamento del catálogo; controlar niveles de stock y fechas de vencimiento | idProducto, nombre, precioVenta, stockActual, fechaVencimiento | actualizarStock(cantidad), verificarVencimiento(), estaBajoStockMinimo() |
| Categoria | Clasificar productos por tipo terapéutico para organizar el catálogo | idCategoria, nombre, descripcion | listarProductos() |
| Venta | Registrar transacciones de dispensación en mostrador; calcular totales y generar comprobantes | idVenta, fecha, total, tipoComprobante | calcularTotal(), generarComprobante(), registrarDetalle(detalle) |
| DetalleVenta | Descomponer una venta en líneas por producto; validar disponibilidad de stock | idDetalleVenta, cantidad, precioUnitario, subtotal | calcularSubtotal(), validarStockSuficiente() |
| Cliente | Almacenar datos de identificación de compradores para ventas nominativas y sustancias controladas | idCliente, nombre, documento, telefono | buscarPorDocumento(doc) |
| Usuario | Definir la interfaz común de operadores del sistema; autenticar y controlar permisos de acceso | idUsuario, nombre, rol, turno, activo, password | autenticar(password), tienePermiso(accion) |
| Proveedor | Registrar empresas abastecedoras de medicamentos con datos de contacto | idProveedor, nombre, contacto, telefono, direccion | listarProductosSuministrados() |
| Compra | Documentar adquisiciones de mercancía a proveedores con trazabilidad administrativa | idCompra, fecha, total, nroFactura | calcularTotal(), registrarDetalle(detalle) |
| DetalleCompra | Descomponer una compra en líneas por producto para actualizar inventario | idDetalleCompra, cantidad, precioUnitario, subtotal | calcularSubtotal() |
| Inventario | Registrar la trazabilidad completa de movimientos de stock (entradas, salidas, ajustes) | idMovimiento, tipoMovimiento, cantidad, fecha, motivo | registrarMovimiento(), consultarHistorial(idProducto) |
| AlertaVencimiento | Automatizar la detección de productos próximos a caducar y gestionar las alertas generadas | idAlerta, fechaVencimiento, diasRestantes, estado | generarAlertas(), marcarAtendida() |
| SustanciaControlada | Registrar la dispensación de medicamentos con control legal; validar recetas y generar comprobantes normativos | idRegistro, nroReceta, documentoPaciente, medicoPrescriptor | validarReceta(), generarRegistroLegal() |

*Nota.* La clase Usuario es abstracta. Sus subclases concretas son Farmaceutico (rol = "farmaceutico") y Administrador (rol = "administrador"), las cuales heredan todos los atributos y métodos de Usuario y especializan su comportamiento según el perfil de acceso.

La tabla de responsabilidades evidencia una distribución equilibrada de funciones a lo largo del modelo. Las clases del núcleo transaccional —*Venta*, *Compra* y sus respectivos detalles— concentran las operaciones de cálculo y registro de transacciones. Las clases de control —*Inventario*, *AlertaVencimiento* y *SustanciaControlada*— implementan las funciones de auditoría, cumplimiento normativo y prevención de pérdidas que el diagnóstico identificó como críticas. Las clases de soporte —*Categoria*, *Cliente*, *Proveedor* y *Usuario*— proporcionan los datos maestros que alimentan al resto del sistema. Esta separación de responsabilidades, alineada con el principio de responsabilidad única (*Single Responsibility Principle*), garantiza que cada clase pueda evolucionar y ser mantenida de forma independiente, reduciendo el acoplamiento y facilitando la extensibilidad futura del sistema.
