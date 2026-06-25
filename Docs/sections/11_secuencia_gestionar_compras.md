# Diagrama de Secuencia: Gestionar Compras

El diagrama de secuencia de la Figura 5 modela la interacción temporal entre los objetos del sistema durante la ejecución del caso de uso Gestionar Compras (CU08). El administrador, como actor principal, inicia la sesión de compra y el sistema genera automáticamente el reporte de stock mínimo (CU07, incluido) como paso previo a la selección de productos. El flujo abarca la consulta del proveedor, la incorporación iterativa de productos al carrito de compra y la persistencia de la transacción completa en la base de datos.

## Participantes

La Tabla 5 describe los participantes del diagrama, sus roles y la estereotipia UML correspondiente.

**Tabla 5**
*Participantes del diagrama de secuencia Gestionar Compras*

| Nombre | Estereotipo | Rol |
|--------|-------------|-----|
| Administrador | `actor` | Usuario con perfil administrativo que planifica y registra compras a proveedores. |
| CompraController | `participant` | Controlador que recibe las solicitudes del administrador y orquesta las operaciones del caso de uso. |
| CompraService | `participant` | Servicio que implementa la lógica de negocio para la gestión de compras. |
| ProveedorService | `participant` | Servicio encargado de recuperar los datos del proveedor seleccionado. |
| CompraRepository | `participant` | Repositorio que abstrae el acceso a datos de compras y proveedores en la base de datos. |
| DB (PostgreSQL) | `database` | Base de datos relacional que almacena la información persistente del sistema. |

## Descripción del Flujo

El flujo del diagrama se organiza en cinco etapas secuenciales:

1. **Inicio y reporte de stock mínimo.** El administrador invoca `iniciarCompra()`. El controlador delega en `CompraService` la generación del reporte de stock mínimo (`generarReporteStockMinimo()`), que corresponde al caso de uso incluido CU07. El servicio consulta al repositorio los productos cuyo stock actual es menor o igual al mínimo configurado mediante una sentencia `SELECT` sobre la tabla `producto`. El repositorio retorna la lista de productos críticos y el controlador los presenta al administrador.

2. **Selección del proveedor.** El administrador elige un proveedor mediante `seleccionarProveedor(idProveedor)`. El controlador consulta a `ProveedorService`, que a su vez delega en `CompraRepository` la búsqueda del proveedor por identificador. La base de datos retorna los datos del proveedor y su catálogo, que son presentados al administrador para que decida qué productos comprar.

3. **Carga iterativa de productos.** El administrador agrega productos al carrito de compra mediante un bucle `loop`. Por cada producto, invoca `agregarProductoCompra(idProducto, cantidad, precioUnitario)`. El controlador solicita a `CompraService` la validación del producto; una vez confirmado, se retorna al administrador la línea de detalle agregada. Este ciclo se repite tantas veces como productos incluya la orden.

4. **Finalización y persistencia.** El administrador ejecuta `finalizarCompra()`. El controlador instruye a `CompraService` para que registre la compra (`registrarCompra(compraDTO)`). El servicio persiste primero la cabecera de la compra mediante un `INSERT` en la tabla `compra` y, por cada detalle, inserta el registro en `detalle_compra` y actualiza el stock del producto sumando la cantidad comprada (`UPDATE producto SET stock = stock + cantidad`).

5. **Confirmación.** El repositorio confirma la operación exitosa y el controlador retorna al administrador un comprobante con el identificador de la compra y el total calculado.

## Trazabilidad

Este diagrama realiza los casos de uso CU08 (Gestionar Compras) y CU07 (Generar Reporte de Stock Mínimo) mediante la relación de inclusión `<<include>>` definida en el modelo de casos de uso (R05: Gestionar Compras «include» Generar Reporte de Stock Mínimo). Las clases del modelo conceptual que participan en este flujo son: Compra, DetalleCompra, Producto, Proveedor e Inventario.

```plantuml
@startuml
skinparam sequenceMessageAlign center
skinparam responseMessageBelowArrow true

actor "Administrador" as Admin
participant "CompraController" as CC
participant "CompraService" as CS
participant "ProveedorService" as ProvS
participant "CompraRepository" as CR
database "DB\n(PostgreSQL)" as DB

Admin -> CC: iniciarCompra()
activate CC
CC -> CS: generarReporteStockMinimo()
note right: <<include>> CU07
activate CS
CS -> CR: obtenerStockBajoMinimo()
activate CR
CR -> DB: SELECT * FROM producto\nWHERE stock_actual <= stock_minimo
activate DB
DB --> CR: productosBajoMinimo
deactivate DB
CR --> CS: reporteStockMinimo
deactivate CR
CS --> CC: reporteProductos
deactivate CS
CC --> Admin: mostrarReporte(productosCriticos)
deactivate CC

Admin -> CC: seleccionarProveedor(idProveedor)
activate CC
CC -> ProvS: consultarProveedor(idProveedor)
activate ProvS
ProvS -> CR: buscarProveedor(idProveedor)
activate CR
CR -> DB: SELECT * FROM proveedor WHERE id = ?
activate DB
DB --> CR: datosProveedor
deactivate DB
CR --> ProvS: proveedor
deactivate CR
ProvS --> CC: proveedor(datos, catalogo)
deactivate ProvS
CC --> Admin: datosProveedor(catalogo)
deactivate CC

loop Por cada producto a comprar
    Admin -> CC: agregarProductoCompra(idProducto, cant, precioUnitario)
    activate CC
    CC -> CS: validarProducto(idProducto)
    activate CS
    CS --> CC: productoValidado
    deactivate CS
    CC --> Admin: itemAgregado(lineaDetalle)
    deactivate CC
end

Admin -> CC: finalizarCompra()
activate CC
CC -> CS: registrarCompra(compraDTO)
activate CS
CS -> CR: guardarCompra(compra)
activate CR
CR -> DB: INSERT INTO compra
activate DB
DB --> CR: idCompra
deactivate DB
loop Por cada detalle
    CR -> DB: INSERT INTO detalle_compra
    activate DB
    DB --> CR: idDetalle
    deactivate DB
    CR -> DB: UPDATE producto SET stock = stock + cantidad
    activate DB
    DB --> CR: ok
    deactivate DB
end
CR --> CS: compraGuardada
deactivate CR
CS --> CC: compraRegistrada
deactivate CS
CC --> Admin: comprobanteCompra(idCompra, total)
deactivate CC

@enduml
```

*Figura 5. Diagrama de secuencia del caso de uso Gestionar Compras (CU08), incluyendo la generación del reporte de stock mínimo (CU07).*
