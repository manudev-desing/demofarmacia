# Diagrama de Casos de Uso

## Actores del Sistema

El sistema contempla tres actores, organizados mediante una jerarquía de generalización. Un actor representa un rol externo que se comunica con el sistema y participa en la ejecución de uno o más casos de uso.

**Usuario (abstracto).** Actor padre que define el comportamiento común a todos los operadores del sistema. No se instancia directamente, pero establece la relación de generalización con los dos actores concretos: Farmacéutico y Administrador. Esta jerarquía refleja que ambos comparten la capacidad de autenticarse en el sistema y ejecutar operaciones según su perfil de acceso.

**Farmacéutico (hereda de Usuario).** Personal de mostrador encargado de la atención al cliente y la dispensación de medicamentos. La farmacia cuenta con tres operadores organizados en turnos rotativos. El farmacéutico registra las ventas, consulta el catálogo de medicamentos para verificar precios y existencias, y maneja el registro diferenciado de sustancias controladas. Su interacción con el sistema se limita a funciones operativas de venta y consulta.

**Administrador (hereda de Usuario).** Responsable de la gestión integral del negocio. Hereda las capacidades básicas de Usuario y agrega acceso a funciones administrativas y financieras. Administra el inventario, registra entradas de productos, planifica y registra compras a proveedores, genera reportes de ventas y de stock mínimo, y gestiona los perfiles de usuario del sistema. Su rol abarca tanto la supervisión operativa como la toma de decisiones basada en datos.

**Sistema de Facturación.** Sistema externo perteneciente a la autoridad tributaria para la emisión de facturación electrónica. En la fase inicial del proyecto, la farmacia emitirá comprobantes de Control Interno, por lo que la integración con este actor se prevé para una fase posterior. Su inclusión en el modelo permite identificar los puntos de acoplamiento futuro con el sistema tributario.

## Casos de Uso

A continuación se describen los diez casos de uso identificados para el sistema de gestión farmacéutica.

**CU01 Registrar Venta.** El farmacéutico registra la dispensación de uno o más medicamentos a un cliente. El sistema calcula el total de la venta en función de los precios unitarios y las cantidades, valida que el stock sea suficiente, descuenta los productos del inventario y genera un comprobante interno. Este caso de uso constituye la operación principal del sistema y se ejecuta varias veces por turno.

**CU02 Consultar Medicamento.** El farmacéutico busca un fármaco por su nombre comercial o genérico. El sistema despliega información detallada: precio de venta, stock disponible, fechas de vencimiento, ubicación física en el almacén y presentación. Esta consulta es necesaria antes de registrar una venta para confirmar disponibilidad y precio.

**CU03 Gestionar Inventario.** El administrador controla el stock de todos los productos de la farmacia. Puede consultar existencias, registrar ajustes por diferencias físicas, y revisar el historial de movimientos de cada producto. Este caso de uso permite mantener la conciliación entre el inventario físico y lo registrado en el sistema.

**CU04 Registrar Entrada de Productos.** El administrador ingresa al sistema la mercancía recibida tras una compra a proveedor. Se registra el lote, la fecha de vencimiento, la cantidad recibida y el proveedor asociado. Este caso de uso alimenta directamente el inventario y garantiza la trazabilidad de los productos desde su ingreso.

**CU05 Generar Alerta de Vencimiento.** El sistema evalúa automáticamente las fechas de vencimiento de todos los productos y genera alertas visuales para aquellos próximos a caducar o ya vencidos. Este caso de uso se dispara tanto durante el registro de ventas (si el producto está próximo a vencer) como durante la gestión de inventario, y ayuda a prevenir la dispensación de medicamentos vencidos.

**CU06 Generar Reporte de Ventas.** El administrador solicita reportes con información consolidada de ventas. El sistema produce listados de los productos más vendidos, ventas agrupadas por período (diario, semanal, mensual) y tendencias de demanda. Estos reportes apoyan la toma de decisiones comerciales y de reposición.

**CU07 Generar Reporte de Stock Mínimo.** El administrador genera un reporte que lista todos los productos cuyo stock actual ha caído por debajo del nivel mínimo configurado. Este reporte es la base para la planificación de compras y evita rupturas de inventario que afecten la atención al cliente.

**CU08 Gestionar Compras.** El administrador planifica y registra las compras de mercancía a proveedores. El sistema permite crear órdenes de compra basadas en los reportes de stock mínimo y en el historial de demanda. Se registra el proveedor, los productos solicitados, las cantidades y los precios acordados.

**CU09 Gestionar Usuarios.** El administrador crea y administra los perfiles de acceso al sistema. Define roles (farmacéutico o administrador), asigna credenciales y gestiona permisos. Este caso de uso garantiza la segregación de funciones entre el personal de ventas y la gerencia.

**CU10 Registrar Sustancia Controlada.** Cuando el farmacéutico registra una venta que incluye un medicamento de control especial, el sistema exige información adicional: número de receta médica, datos del paciente y datos del médico prescriptor. Se genera un registro legal diferenciado para cumplir con los requisitos regulatorios aplicables a este tipo de sustancias.

## Relaciones entre Casos de Uso

Las relaciones de inclusión y extensión modelan dependencias entre casos de uso. La relación «include» indica que un caso de uso base siempre incorpora el comportamiento del caso incluido. La relación «extend» indica que un caso de uso base puede, bajo cierta condición, ejecutar el caso extendido.

**R01: Registrar Venta «include» Consultar Medicamento.** Toda venta requiere que el farmacéutico consulte el medicamento para verificar precio y stock antes de completar la transacción. La consulta es un paso obligatorio dentro del flujo de registro de venta.

**R02: Registrar Venta «extend» Generar Alerta de Vencimiento.** Durante el registro de una venta, si el producto seleccionado está próximo a su fecha de vencimiento, el sistema muestra una alerta visual al farmacéutico. Esta extensión solo se activa cuando se cumple la condición de vencimiento próximo.

**R03: Registrar Venta «extend» Registrar Sustancia Controlada.** Si el producto que se está vendiendo está clasificado como sustancia de control especial, el sistema extiende el flujo de venta para solicitar los datos adicionales requeridos por la regulación (receta, paciente, médico).

**R04: Gestionar Inventario «include» Generar Alerta de Vencimiento.** Cada vez que el administrador gestiona el inventario, el sistema verifica automáticamente las fechas de vencimiento de los productos y muestra las alertas correspondientes. La verificación de vencimientos es parte integral del control de inventario.

**R05: Gestionar Compras «include» Generar Reporte de Stock Mínimo.** La planificación de compras se basa en el reporte de productos con stock bajo. El caso de uso de gestión de compras incorpora la generación de este reporte como paso previo a la definición de la orden de compra.

**R06: Registrar Entrada de Productos «include» Gestionar Inventario.** Toda entrada de nuevos productos actualiza automáticamente los registros de inventario. El caso de uso de registro de entrada no puede completarse sin reflejar los cambios en el inventario del sistema.

## Diagrama de Casos de Uso

La Figura 1 presenta el diagrama de casos de uso del sistema. Se incluyen los dos actores principales identificados y los diez casos de uso, organizados dentro del límite del sistema. El Sistema de Facturación, previsto para una fase futura, se documenta mediante una nota en el diagrama.

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor "Usuario (abstracto)" as Usuario
actor "Farmaceutico" as Farmaceutico
actor "Administrador" as Administrador

Usuario <|-- Farmaceutico
Usuario <|-- Administrador

rectangle "Sistema de Gestion Farmaceutica" as SGF {
  usecase "Registrar Venta" as CU01
  usecase "Consultar Medicamento" as CU02
  usecase "Gestionar Inventario" as CU03
  usecase "Registrar Entrada de Productos" as CU04
  usecase "Generar Alerta de Vencimiento" as CU05
  usecase "Generar Reporte de Ventas" as CU06
  usecase "Generar Reporte de Stock Mínimo" as CU07
  usecase "Gestionar Compras" as CU08
  usecase "Gestionar Usuarios" as CU09
  usecase "Registrar Sustancia Controlada" as CU10
}

Farmaceutico --> CU01
Farmaceutico --> CU02
Farmaceutico --> CU10
Administrador --> CU03
Administrador --> CU04
Administrador --> CU06
Administrador --> CU07
Administrador --> CU08
Administrador --> CU09

CU01 .left.> CU02 : <<include>>
CU05 .up.> CU01 : <<extend>>
CU10 .up.> CU01 : <<extend>>
CU03 .down.> CU05 : <<include>>
CU08 .down.> CU07 : <<include>>
CU04 .down.> CU03 : <<include>>

note right of SGF
  Sistema de Facturacion
  (actor externo - fase futura)
  no interactua en fase inicial
end note

@enduml
```

*Figura 1. Diagrama de casos de uso del Sistema de Gestión Farmacéutica.*

## Matriz de Asociación Actor-Caso de Uso

La Tabla 1 presenta la matriz de asociación que relaciona cada caso de uso con los actores que participan en su ejecución. Las celdas marcadas con una X indican que el actor correspondiente interviene directamente en el caso de uso.

**Tabla 1**
*Matriz de asociación actor-caso de uso*

| Caso de Uso | Farmacéutico | Administrador |
|---|---|---|---|
| CU01 Registrar Venta | X | |
| CU02 Consultar Medicamento | X | |
| CU03 Gestionar Inventario | | X |
| CU04 Registrar Entrada de Productos | | X |
| CU05 Generar Alerta de Vencimiento | | |
| CU06 Generar Reporte de Ventas | | X |
| CU07 Generar Reporte de Stock Mínimo | | X |
| CU08 Gestionar Compras | | X |
| CU09 Gestionar Usuarios | | X |
| CU10 Registrar Sustancia Controlada | X | |

La tabla muestra una clara separación de responsabilidades: el farmacéutico participa en tres casos de uso orientados a la venta y consulta, mientras que el administrador participa en seis casos de uso de gestión y control. El caso CU05 (Generar Alerta de Vencimiento) no tiene un actor primario humano, ya que su ejecución es automática y se dispara desde otros casos de uso mediante relaciones de inclusión y extensión. El Sistema de Facturación no participa directamente en ningún caso de uso de la fase inicial y, en cumplimiento de la norma UML 2.x que establece que todo actor debe estar vinculado a al menos un caso de uso, se ha excluido del diagrama principal. Su integración futura con la facturación electrónica se documenta mediante una nota en el diagrama y en la descripción de actores.

Se han identificado diez casos de uso que cubren los procesos esenciales de la farmacia: venta, consulta de medicamentos, control de inventario, alertas de vencimiento, reportes de gestión, compras, administración de usuarios y registro de sustancias controladas. Seis relaciones entre casos de uso formalizan las dependencias identificadas en el análisis del dominio, asegurando que el modelo capture tanto los flujos obligatorios (include) como las condiciones opcionales (extend). El diagrama de casos de uso y la matriz de asociación proporcionan una visión integral de los límites del sistema y la interacción de cada actor con la funcionalidad ofrecida.
