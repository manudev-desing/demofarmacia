# Diagrama de Actividad: Proceso de Venta con Verificación de Vencimiento

El diagrama de actividad de la Figura 6 modela el flujo completo del proceso de venta en la Farmacia Integración del Norte, incorporando las verificaciones de stock, fecha de vencimiento y sustancias controladas mediante el uso de carriles (swimlanes) que asignan cada acción al responsable correspondiente. El modelo sigue la notación UML 2.5 para diagramas de actividad (Object Management Group, 2015), organizando la secuencia en tres particiones paralelas: Farmacéutico, Sistema y Base de Datos. El flujo inicia cuando el farmacéutico atiende al cliente y recorre nodos de decisión que evalúan la disponibilidad del producto, la proximidad a la fecha de caducidad y la clasificación del medicamento como sustancia controlada. El diagrama refleja la naturaleza iterativa del proceso, permitiendo que el farmacéutico agregue múltiples productos antes de finalizar la transacción, y concluye con el registro contable de la venta, la actualización del inventario y la entrega del comprobante al cliente.

## Carriles del Diagrama

La Tabla 2 describe los tres carriles (swimlanes) que organizan las responsabilidades dentro del proceso modelado.

**Tabla 2**
*Carriles del diagrama de actividad del proceso de venta*

| Carril | Responsabilidad |
|--------|-----------------|
| Farmacéutico | Inicia la venta, solicita el medicamento al cliente, ingresa los datos de sustancias controladas si corresponde, confirma la selección de productos, finaliza la venta y entrega el comprobante y el medicamento al cliente. |
| Sistema | Busca el producto por nombre, muestra la información del producto (precio, stock, fecha de vencimiento), evalúa el stock disponible, emite alertas de vencimiento, solicita datos adicionales para sustancias controladas, calcula el total y actualiza el stock en el inventario. |
| Base de Datos | Consulta los datos del producto, registra la venta y las líneas de detalle en las tablas correspondientes del sistema gestor de base de datos. |

## Nodos de Decisión y Flujo

El proceso incorpora tres nodos de decisión que determinan bifurcaciones en el flujo:

**Decisión 1: verificación de stock.** Una vez que el sistema muestra la información del producto, evalúa si la cantidad solicitada está disponible en el inventario. Si el stock es suficiente, el flujo continúa hacia la verificación de vencimiento. Si el stock es insuficiente, el sistema notifica al farmacéutico y el proceso termina sin registrar la venta.

**Decisión 2: verificación de vencimiento.** Si el stock es suficiente, el sistema evalúa si el producto vence en un plazo de 30 días o menos. Si la condición se cumple, el sistema muestra una alerta de vencimiento al farmacéutico. En caso contrario, el flujo avanza directamente a la verificación de sustancias controladas. Esta alerta corresponde a la relación de extensión modelada en el diagrama de casos de uso (R02: Registrar Venta «extend» Generar Alerta de Vencimiento).

**Decisión 3: verificación de sustancia controlada.** El sistema determina si el producto está clasificado como sustancia de control especial. Si es así, el sistema solicita los datos adicionales requeridos (número de receta, datos del paciente y datos del médico prescriptor) y el farmacéutico los ingresa. Esta bifurcación corresponde a la relación de extensión R03 (Registrar Venta «extend» Registrar Sustancia Controlada). Si el producto no es controlado, el flujo continúa directamente a la confirmación.

**Bucle de agregación de productos.** Tras la confirmación del producto y la cantidad, el sistema pregunta si se desea agregar más productos. Si la respuesta es afirmativa, el flujo retorna al paso de solicitar medicamento, permitiendo la acumulación de múltiples ítems en una misma venta. Cuando no se requieren más productos, el flujo avanza a la finalización de la venta, el cálculo del total, la actualización del stock en la base de datos y el registro persistente de la transacción.

## Trazabilidad

El diagrama de actividad representado en la Figura 6 implementa el flujo del caso de uso CU01 (Registrar Venta) y verifica las relaciones de extensión con CU02 (Consultar Medicamento), CU05 (Generar Alerta de Vencimiento) y CU10 (Registrar Sustancia Controlada). La correspondencia es la siguiente: la búsqueda del producto por nombre y la consulta en base de datos corresponden a la relación «include» con CU02; la alerta de vencimiento en el nodo de decisión de 30 días o menos corresponde a la relación «extend» con CU05; y la solicitud e ingreso de datos de sustancia controlada corresponde a la relación «extend» con CU10. Estas relaciones fueron formalizadas originalmente en las relaciones R01, R02 y R03 del diagrama de casos de uso (Sección 3), y su ejecución condicional se representa en el presente diagrama de actividad mediante los nodos de decisión y las bifurcaciones del flujo.

```plantuml
@startuml
|Farmacéutico|
start
:Iniciar venta;
:Solicitar medicamento al cliente;

|Sistema|
:Buscar producto por nombre;
|Base de Datos|
:Consultar producto;
|Sistema|
:Mostrar producto\n(precio, stock, vencimiento);

if (¿Stock suficiente?) then (Sí)
else (No)
    |Sistema|
    :Notificar "Stock insuficiente";
    |Farmacéutico|
    stop
endif

if (¿Vence en ≤ 30 días?) then (Sí)
    |Sistema|
    :Mostrar alerta de\nvencimiento (CU05);
else (No)
endif

if (¿Es sustancia controlada?) then (Sí)
    |Sistema|
    :Solicitar datos:\nreceta, paciente, médico;
    |Farmacéutico|
    :Ingresar datos de\nsustancia controlada (CU10);
else (No)
endif

|Farmacéutico|
:Confirmar producto y cantidad;

if (¿Agregar más productos?) then (Sí)
    -> Solicitar medicamento al cliente;
else (No)
endif

:Finalizar venta;

|Sistema|
:Calcular total;
:Actualizar stock\n(descontar del inventario);

|Base de Datos|
:Registrar venta y\ndetalle_venta;

|Farmacéutico|
:Entregar comprobante\ny medicamento;
stop
@enduml
```

*Figura 6. Diagrama de actividad del proceso de venta, incluyendo verificaciones de stock, fecha de vencimiento y sustancias controladas.*
