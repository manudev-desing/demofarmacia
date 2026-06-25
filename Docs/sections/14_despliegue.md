# Diagrama de Despliegue: Infraestructura Tecnológica Propuesta

El diagrama de despliegue presenta la arquitectura física propuesta para el sistema de gestión farmacéutica de Farmacia Integración del Norte. La infraestructura sigue un modelo de tres capas (3-tier) que separa la presentación, la lógica de negocio y el almacenamiento de datos. En la capa de presentación, un navegador web ejecuta la interfaz HTML5, CSS3 y JavaScript. La capa de aplicación reside en un servidor Apache Tomcat 10 que aloja los controladores REST y servicios de negocio desarrollados con Spring Boot 3, junto con un motor de alertas para vencimientos programado como tarea diaria. La capa de datos utiliza PostgreSQL 15 como motor de base de datos relacional. Se incluye además una impresora térmica para la generación de recibos en punto de venta. La comunicación entre el navegador y el servidor de aplicaciones emplea HTTPS con TLS 1.3; la conexión con la base de datos utiliza JDBC sobre TCP/IP en el puerto 5432; y la impresora recibe datos mediante protocolo TCP/IP RAW en el puerto 9100.

| Nombre del Nodo | Tipo | Descripción | Especificaciones |
|----------------|------|-------------|-----------------|
| Navegador Web (Cliente) | Estación de trabajo | Interfaz de usuario del sistema, ejecutada en el navegador del empleado | Computadora con navegador moderno (Chrome/Firefox/Edge), SO Windows 10+ |
| Servidor de Aplicaciones | Servidor dedicado | Host de la lógica de negocio, controladores REST y motor de alertas | Apache Tomcat 10 + Spring Boot 3, JVM 17, 4 GB RAM, 2 vCPUs, SO Linux (Ubuntu 22.04) |
| Servidor de Base de Datos | Servidor dedicado | Almacenamiento persistente de todas las entidades del sistema | PostgreSQL 15, 8 GB RAM, 4 vCPUs, SSD 100 GB, SO Linux (Ubuntu 22.04) |
| Impresora de Recibos | Periférico | Impresión de comprobantes de venta y reportes | Impresora térmica 80 mm, conexión Ethernet, protocolo TCP/IP RAW puerto 9100 |

La comunicación entre capas utiliza tres protocolos principales. HTTPS sobre TLS 1.3 protege la transmisión entre el navegador y el servidor de aplicaciones, garantizando confidencialidad e integridad de los datos sensibles. JDBC (Java Database Connectivity) sobre TCP/IP en el puerto 5432 gestiona la conexión entre Spring Boot y PostgreSQL, con autenticación por contraseña y cifrado opcional de capa de transporte. La impresora térmica recibe datos a través de TCP/IP RAW en el puerto 9100, protocolo estándar para impresión en red que envía el flujo de caracteres directamente al periférico.

La decisión de adoptar una arquitectura de tres capas responde a los principios de separación de responsabilidades y escalabilidad. Separar el cliente web del servidor de aplicaciones permite actualizar la interfaz sin afectar la lógica de negocio, y viceversa. Dedicar un servidor independiente a la base de datos facilita las tareas de respaldo, recuperación y ajuste de rendimiento sin interferir con la operación del servidor de aplicaciones. Se eligió PostgreSQL 15 por su madurez, soporte de transacciones ACID y buen rendimiento en cargas de trabajo transaccionales. Apache Tomcat 10 con Spring Boot 3 proporciona un entorno ligero y estandarizado para aplicaciones Java empresariales. La impresora térmica se conecta directamente al servidor de aplicaciones mediante TCP/IP RAW para evitar la dependencia de un cliente intermedio y garantizar la impresión confiable de recibos.

```plantuml
@startuml
skinparam node {
    BackgroundColor #E8F1F5
    BorderColor #1B3A5C
    FontSize 13
}
skinparam component {
    BackgroundColor #FFFFFF
    BorderColor #2C7DA0
}
skinparam database {
    BackgroundColor #D4E6F1
    BorderColor #1B3A5C
}

node "Navegador Web\n(Cliente)" as Browser {
    component "Interfaz Web\nHTML5 + CSS3 + JS" as UI
}

node "Servidor de Aplicaciones\nApache Tomcat 10 + Spring Boot 3" as AppServer {
    component "Controladores REST\n(VentaController,\nInventarioController,\nCompraController)" as Controllers
    component "Servicios de Negocio\n(ProductoService,\nCompraService,\nAlertaService)" as Services
    component "Motor de Alertas\n(Scheduler diario)" as AlertEngine
}

node "Servidor de Base de Datos\nPostgreSQL 15" as DBServer {
    database "farmacia_db\n(Tablas: producto, venta,\ncompra, inventario,\nalerta_vencimiento,\nsustancia_controlada,\nusuario, proveedor,\ncliente, categoria)" as DB
}

node "Impresora de Recibos\n(Térmica 80mm)" as Printer {
    component "Driver de Impresión\nTCP/IP RAW" as PrintDriver
}

cloud "Internet" as Net {
}

Browser -down-> Net : HTTPS\n(TLS 1.3)
Net -down-> AppServer : HTTPS\n(TLS 1.3)
AppServer -down-> DBServer : JDBC\n(TCP/IP, puerto 5432)
AppServer -right-> Printer : TCP/IP RAW\n(puerto 9100)

note top of AppServer
  Sistema de Gestión Farmacéutica
  Farmacia Integración del Norte
  Santa Cruz, Bolivia
end note

note right of DB
  Respaldo diario programado
  (pg_dump + almacenamiento externo)
end note

@enduml
```

*Figura 8. Diagrama de despliegue de la infraestructura tecnológica propuesta para el sistema de gestión farmacéutica.*
