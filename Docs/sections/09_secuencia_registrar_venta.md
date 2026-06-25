# Diagrama de Secuencia: Registrar Venta

El diagrama de secuencia de la Figura 3 modela la interacción temporal entre los componentes del sistema durante la ejecución del caso de uso Registrar Venta (CU01). La secuencia principal sigue la comunicación entre el actor Farmacéutico y las capas del sistema —el controlador de venta, los servicios de dominio, los repositorios de persistencia y la base de datos— para agregar productos a una venta, verificar existencias, calcular el total y registrar la transacción. El diagrama incorpora, mediante fragmentos de interacción, la relación de inclusión con Consultar Medicamento (CU02) como paso obligatorio para cada producto, y las relaciones de extensión con Generar Alerta de Vencimiento (CU05) y Registrar Sustancia Controlada (CU10), que se activan condicionalmente cuando se cumplen las condiciones de vencimiento próximo o producto controlado, respectivamente.

## Participantes

La Tabla 1 describe los participantes del diagrama de secuencia, organizados por nombre, tipo y responsabilidad dentro del flujo modelado.

**Tabla 1**
*Participantes del diagrama de secuencia Registrar Venta*

| Nombre | Tipo | Descripción |
|--------|------|-------------|
| Farmacéutico | Actor | Usuario del sistema que inicia la venta, agrega productos, ingresa datos de sustancias controladas y recibe el comprobante final. |
| VentaController | Controlador | Capa de presentación que gestiona las solicitudes del farmacéutico, orquesta las validaciones, calcula el total y coordina la persistencia de la venta. |
| ProductoService | Servicio | Capa de lógica de dominio que encapsula las reglas de negocio para consultar medicamentos y verificar fechas de vencimiento. |
| InventarioRepository | Repositorio | Capa de acceso a datos que abstrae las operaciones de consulta y actualización del inventario sobre la base de datos. |
| DB (PostgreSQL) | Base de datos | Sistema gestor de base de datos relacional que almacena y recupera la información persistente del sistema. |

## Descripción del Flujo

El flujo modelado en el diagrama de secuencia comprende una secuencia principal, un fragmento alternativo para validación de stock, dos fragmentos opcionales para extensiones de caso de uso y dos fragmentos de iteración que gobiernan la repetición de ciertos pasos.

**Flujo principal.** El farmacéutico invoca al controlador para iniciar la venta, y el sistema responde con un formulario vacío listo para recibir productos. A continuación, el diagrama entra en un bucle que se repite para cada producto que el farmacéutico desea agregar a la venta. Dentro de este bucle, el farmacéutico envía al controlador el identificador del producto y la cantidad deseada. El controlador delega en ProductoService la consulta del medicamento, correspondiente a la relación «include» con CU02. El servicio, a su vez, consulta al repositorio, que ejecuta la sentencia SELECT contra la base de datos y retorna los datos del producto: precio, stock disponible y fecha de vencimiento.

**Fragmento alternativo (alt): validación de stock.** Una vez obtenidos los datos del producto, el controlador evalúa si la cantidad solicitada supera el stock disponible. Si el stock es insuficiente, el controlador retorna un mensaje de error al farmacéutico y no agrega el producto. Si el stock es suficiente, el flujo continúa con la verificación de vencimiento y la posible adición del producto a la venta.

**Fragmento opcional (opt): alerta de vencimiento.** Cuando el stock es suficiente, el controlador solicita a ProductoService la verificación de los días restantes hasta el vencimiento del producto. Si el producto tiene 30 días o menos para caducar, el controlador muestra una alerta visual al farmacéutico. Este fragmento corresponde a la relación «extend» con CU05, que se activa únicamente cuando se cumple la condición de vencimiento próximo.

**Fragmento opcional (opt): registro de sustancia controlada.** Si el producto está marcado como controlado (esControlado == true), el controlador solicita al farmacéutico los datos adicionales exigidos por la regulación: número de receta médica, datos del paciente y datos del médico prescriptor. El farmacéutico ingresa esta información, y el controlador persiste el registro en la tabla de sustancias controladas mediante una sentencia INSERT en la base de datos. Este fragmento corresponde a la relación «extend» con CU10.

**Finalización de la venta.** Una vez agregados todos los productos, el farmacéutico invoca la finalización de la venta. El controlador calcula el total, luego actualiza el stock en el repositorio mediante un bucle que ejecuta una sentencia UPDATE por cada producto descontando la cantidad vendida. Finalmente, el controlador persiste la venta y su detalle en las tablas correspondientes mediante una sentencia INSERT, obtiene el identificador de la venta generado y retorna al farmacéutico el comprobante con el detalle de productos y el monto total.

## Trazabilidad

El diagrama de secuencia representado en la Figura 3 implementa el flujo completo del caso de uso CU01 (Registrar Venta) e incorpora las relaciones modeladas en el diagrama de casos de uso: la relación «include» con CU02 (Consultar Medicamento), ejecutada obligatoriamente para cada producto dentro del bucle principal; la relación «extend» con CU05 (Generar Alerta de Vencimiento), activada bajo la condición de que el producto tenga 30 días o menos para caducar; y la relación «extend» con CU10 (Registrar Sustancia Controlada), activada cuando el producto vendido está clasificado como sustancia de control especial. Estas relaciones fueron formalizadas originalmente en las relaciones R01, R02 y R03 del diagrama de casos de uso (Sección 3), y su implementación temporal se verifica en el presente diagrama de secuencia.

```plantuml
@startuml
skinparam sequenceMessageAlign center
skinparam responseMessageBelowArrow true
skinparam maxMessageSize 180

actor "Farmacéutico" as Farm
participant "VentaController" as VC
participant "ProductoService" as PS
participant "InventarioRepository" as IR
database "DB\n(PostgreSQL)" as DB

Farm -> VC: iniciarVenta()
activate VC
VC --> Farm: formularioVenta()
deactivate VC

loop Para cada producto
    Farm -> VC: agregarProducto(idProducto, cantidad)
    activate VC
    
    VC -> PS: consultarMedicamento(idProducto)
    note right: <<include>> CU02
    activate PS
    PS -> IR: buscarProducto(idProducto)
    activate IR
    IR -> DB: SELECT producto
    activate DB
    DB --> IR: datosProducto
    deactivate DB
    IR --> PS: producto
    deactivate IR
    PS --> VC: producto(precio, stock, fechaVenc)
    deactivate PS
    
    alt stock < cantidad
        VC --> Farm: error "Stock insuficiente"
    else stock suficiente
        VC -> PS: verificarVencimiento(idProducto)
        activate PS
        PS --> VC: diasRestantes
        deactivate PS
        
        opt diasRestantes <= 30
            VC --> Farm: alerta "Producto próximo a vencer"
            note right: <<extend>> CU05
        end
        
        opt producto.esControlado == true
            VC --> Farm: solicitarDatosControlados()
            note right: <<extend>> CU10
            Farm --> VC: registrarSustancia(receta, paciente, medico)
            activate VC
            VC -> DB: INSERT INTO sustancia_controlada
            activate DB
            DB --> VC: idRegistro
            deactivate DB
            deactivate VC
        end
        
        VC --> Farm: productoAgregado(lineaDetalle)
    end
    deactivate VC
end

Farm -> VC: finalizarVenta()
activate VC
VC -> VC: calcularTotal()
VC -> IR: actualizarStock(productos, -cantidades)
activate IR
loop Por cada producto
    IR -> DB: UPDATE producto SET stock = stock - cantidad
    activate DB
    DB --> IR: ok
    deactivate DB
end
IR --> VC: stockActualizado
deactivate IR

VC -> DB: INSERT INTO venta, detalle_venta
activate DB
DB --> VC: idVenta
deactivate DB

VC --> Farm: comprobanteVenta(detalle, total)
deactivate VC

@enduml
```

*Figura 3. Diagrama de secuencia del caso de uso Registrar Venta (CU01), incluyendo las extensiones para alerta de vencimiento (CU05) y sustancia controlada (CU10).*
