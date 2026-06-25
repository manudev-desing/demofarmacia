# Diagrama de Actividad: Proceso de Compra y Recepción de Productos

El diagrama de actividad con carriles (swimlanes) modela el flujo completo del proceso de compra y recepción de productos en Farmacia Integración del Norte. Intervienen tres actores: el Administrador, el Sistema y el Proveedor externo. El proceso inicia con la detección de stock mínimo y culmina con el registro de entrada de productos o la gestión de disconformidades.

| Carril | Actor | Responsabilidad |
|--------|-------|-----------------|
| Administrador | Usuario del sistema | Identificar necesidad de compra, seleccionar proveedor, crear orden, recibir mercancía, verificar conformidad, archivar documentación |
| Sistema | Plataforma de gestión | Generar lista de productos bajo stock mínimo, registrar compra, registrar entrada de productos, actualizar inventario |
| Proveedor | Entidad externa | Recibir orden, preparar y despachar pedido, emitir factura, gestionar devoluciones |

El flujo contiene un nodo de decisión crítico: la verificación de conformidad de la mercancía recibida contra factura y orden de compra. Si la mercancía es conforme, el Sistema registra la entrada de productos (CU04) y actualiza el inventario incrementando el stock. En caso contrario, el Administrador notifica la disconformidad al proveedor, quien gestiona la devolución o reclamo, terminando el proceso sin registrar entrada.

**Trazabilidad:** Este diagrama integra los casos de uso CU04 (Registrar entrada de productos), CU07 (Generar lista de productos bajo stock mínimo) y CU08 (Realizar orden de compra). La detección de stock mínimo corresponde a CU07, la creación de la orden a CU08, y el registro de ingreso de mercancía conforme a CU04.

```plantuml
@startuml
|Administrador|
start
:Revisar reporte de\nstock mínimo;
:Identificar productos\na comprar;

|Sistema|
:Generar lista de productos\nbajo stock mínimo (CU07);
|Administrador|
:Seleccionar proveedor;
:Crear orden de compra;

|Sistema|
:Registrar compra\npreliminar;
|Proveedor|
:Recibir orden de compra;
:Preparar y\ndespachar pedido;
:Emitir factura;

|Administrador|
:Recibir mercancía;
:Verificar contra\nfactura y orden;

if (¿Mercancía conforme?) then (Sí)
    |Sistema|
    :Registrar entrada de\nproductos (CU04);
    :Actualizar inventario\n(+stock);
    |Administrador|
    :Archivar documentación;
else (No)
    |Administrador|
    :Notificar disconformidad\nal proveedor;
    |Proveedor|
    :Gestionar devolución\no reclamo;
    stop
endif

stop
@enduml
```

*Figura 7. Diagrama de actividad del proceso de compra y recepción de productos, con verificación de conformidad de la mercancía recibida.*
