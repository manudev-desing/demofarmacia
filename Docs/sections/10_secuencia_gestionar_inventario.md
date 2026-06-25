# Diagrama de Secuencia: Gestionar Inventario con Alerta de Vencimiento

El diagrama de secuencia de la Figura 4 modela la interacción temporal entre los objetos del sistema durante la ejecución del caso de uso Gestionar Inventario (CU03), que incorpora obligatoriamente la verificación de vencimientos mediante la relación «include» con Generar Alerta de Vencimiento (CU05). El flujo inicia cuando el administrador solicita la consulta general del inventario. El controlador delega la obtención de productos al servicio correspondiente, el cual recupera el listado completo desde la base de datos. Acto seguido, el servicio de productos invoca al servicio de alertas para que evalúe, sobre ese mismo listado, qué productos están próximos a vencer (dentro de los próximos 30 días) o ya se encuentran vencidos. El servicio de alertas consulta los registros, genera los inserts de alerta en la base de datos y retorna las alertas producidas. El administrador recibe entonces el inventario completo acompañado de las alertas de vencimiento. Adicionalmente, el diagrama contempla el flujo opcional de ajuste de inventario, en el cual el administrador registra una corrección de stock motivada por diferencias físicas detectadas durante el recuento.

## Participantes

La Tabla 4 describe cada una de las líneas de vida que intervienen en el diagrama de secuencia.

**Tabla 4**
*Participantes del diagrama de secuencia Gestionar Inventario con Alerta de Vencimiento*

| Participante | Tipo | Descripción |
|-------------|------|-------------|
| Administrador | Actor | Usuario con perfil de administrador que ejecuta la gestión de inventario. |
| InventarioController | Controlador | Interfaz del sistema que recibe y responde las solicitudes del administrador. |
| ProductoService | Servicio | Capa de negocio encargada de la lógica de productos y delegación de alertas. |
| AlertaService | Servicio | Capa de negocio que implementa la verificación de vencimientos (CU05). |
| InventarioRepository | Repositorio | Capa de acceso a datos para operaciones de inventario y productos. |
| DB (PostgreSQL) | Base de datos | Sistema gestor de base de datos relacional que persiste la información. |

## Descripción del Flujo

El flujo principal comprende los siguientes pasos:

1. El administrador envía el mensaje `consultarInventario()` al controlador para solicitar la vista general del inventario.
2. El controlador delega en `ProductoService` mediante `listarProductos()`, que a su vez consulta al repositorio con `obtenerTodos()`.
3. El repositorio ejecuta la consulta `SELECT * FROM producto` sobre la base de datos y retorna el listado completo de productos.
4. `ProductoService` invoca a `AlertaService.verificarVencimientos(listaProductos)` para cumplir con la relación de inclusión «include» con el caso de uso CU05.
5. `AlertaService` consulta al repositorio los productos cuya fecha de vencimiento está dentro de los próximos 30 días mediante `obtenerVencimientosProximos(30)`.
6. El repositorio ejecuta la consulta parametrizada contra la base de datos y retorna los productos próximos a vencer.
7. `AlertaService` genera internamente las alertas con `generarAlertas(productosVencen)` y persiste cada una mediante `INSERT INTO alerta_vencimiento`.
8. Las alertas generadas ascienden a través de `ProductoService` hasta `InventarioController`, que presenta al administrador el inventario completo con las alertas de vencimiento incorporadas.

El flujo opcional de ajuste de inventario se ejecuta dentro de un bloque `opt`:

9. El administrador envía `registrarAjuste(idProducto, cantidad, motivo)` al controlador.
10. El controlador verifica la existencia del producto a través de `ProductoService`.
11. Se registra el movimiento de inventario mediante `INSERT INTO inventario` y se actualiza el stock del producto con `UPDATE producto SET stock = stock + cantidad`.
12. El controlador retorna una confirmación al administrador.

## Trazabilidad

El presente diagrama realiza una trazabilidad directa con los casos de uso CU03 (Gestionar Inventario) y CU05 (Generar Alerta de Vencimiento), vinculados mediante la relación «include» especificada en la sección de casos de uso (R04). Las clases participantes —ProductoService, AlertaService, InventarioRepository y la entidad AlertaVencimiento— se corresponden con las definiciones presentadas en el diagrama de clases (sección 4) y en la tabla de trazabilidad (sección 5).

```plantuml
@startuml
skinparam sequenceMessageAlign center
skinparam responseMessageBelowArrow true

actor "Administrador" as Admin
participant "InventarioController" as IC
participant "ProductoService" as PS
participant "AlertaService" as AS
participant "InventarioRepository" as IR
database "DB\n(PostgreSQL)" as DB

Admin -> IC: consultarInventario()
activate IC
IC -> PS: listarProductos()
activate PS
PS -> IR: obtenerTodos()
activate IR
IR -> DB: SELECT * FROM producto
activate DB
DB --> IR: listaProductos
deactivate DB
IR --> PS: listaProductos
deactivate IR
PS -> AS: verificarVencimientos(listaProductos)
note right: <<include>> CU05
activate AS
AS -> IR: obtenerVencimientosProximos(30)
activate IR
IR -> DB: SELECT * FROM producto\nWHERE fecha_venc <= CURRENT_DATE + 30
activate DB
DB --> IR: productosProximosAVencer
deactivate DB
IR --> AS: productosVencen
deactivate IR
AS -> AS: generarAlertas(productosVencen)
AS -> DB: INSERT INTO alerta_vencimiento
activate DB
DB --> AS: alertasGeneradas
deactivate DB
AS --> PS: alertasGeneradas
deactivate AS
PS --> IC: inventarioConAlertas(listaProductos, alertas)
deactivate PS
IC --> Admin: mostrarInventario(productos, alertas)
deactivate IC

opt Ajuste de inventario
    Admin -> IC: registrarAjuste(idProducto, cantidad, motivo)
    activate IC
    IC -> PS: verificarProducto(idProducto)
    activate PS
    PS --> IC: productoExiste
    deactivate PS
    IC -> IR: registrarMovimiento(movimiento)
    activate IR
    IR -> DB: INSERT INTO inventario
    activate DB
    DB --> IR: idMovimiento
    deactivate DB
    IR -> DB: UPDATE producto SET stock = stock + cantidad
    activate DB
    DB --> IR: ok
    deactivate DB
    IR --> IC: movimientoRegistrado
    deactivate IR
    IC --> Admin: ajusteRegistrado(confirmacion)
    deactivate IC
end

@enduml
```

*Figura 4. Diagrama de secuencia del caso de uso Gestionar Inventario (CU03), con la inclusión obligatoria de Generar Alerta de Vencimiento (CU05).*
