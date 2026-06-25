<div style="page-break-after: always;"></div>

<p style="text-align: center; margin-top: 3cm;">&nbsp;</p>

<p style="text-align: center; font-weight: bold; font-size: 1.2em;">Modelado UML del Sistema de Información para la Farmacia Integración del Norte</p>

<p style="text-align: center;">Diagramas de Casos de Uso y Clases</p>

<p style="text-align: center; margin-top: 1.5cm;">&nbsp;</p>

<p style="text-align: center;">Delsy Noelia Cuellar Chung y Freddy Emmanuel Ponce</p>

<p style="text-align: center; margin-top: 1.5cm;">&nbsp;</p>

<p style="text-align: center;">Universidad Privada Domingo Savio</p>

<p style="text-align: center;">Sistemas de Información II</p>

<p style="text-align: center;">Docente: Requena Llorentty Jimmy Nataniel</p>

<p style="text-align: center; margin-top: 1.5cm;">&nbsp;</p>

<p style="text-align: center;">Santa Cruz de la Sierra, Bolivia — Junio 2026</p>

<!-- Page break after title page -->
<div style="page-break-after: always;"></div>

# Resumen

La transformación digital de las pequeñas y medianas empresas en América Latina representa un desafío crítico para la competitividad del sector, particularmente en negocios que aún dependen de registros manuales para su operación diaria. Este informe presenta el modelado con Lenguaje Unificado de Modelado (UML) versión 2.5 del sistema de información propuesto para la Farmacia Integración del Norte, una PyME farmacéutica ubicada en Santa Cruz de la Sierra, Bolivia. A partir del diagnóstico realizado en la Actividad 1 —que identificó deficiencias en el control de inventario, monitoreo de fechas de vencimiento y toma de decisiones basada en datos— se elaboraron dos diagramas UML fundamentales: el Diagrama de Casos de Uso y el Diagrama de Clases. El primero captura los requisitos funcionales del sistema mediante 2 actores principales (Farmacéutico y Administrador), 10 casos de uso organizados según la nomenclatura verbo-sustantivo y 6 relaciones de inclusión y extensión que formalizan las dependencias entre funcionalidades. El segundo modela la estructura de datos con 12 clases de entidad —que incluyen Producto, Venta, Inventario, AlertaVencimiento y SustanciaControlada— vinculadas por 14 relaciones de asociación, composición y herencia. La coherencia entre ambos modelos se validó mediante una tabla de trazabilidad que confirma la participación de cada clase en al menos un caso de uso. El modelado se realizó con la herramienta CASE draw.io, documentando el proceso de elaboración. Los resultados demuestran la aplicabilidad de UML 2.5 para el análisis de sistemas de información en PyMEs latinoamericanas, proporcionando una base sólida para la implementación futura del sistema.

*Palabras clave:* UML, diagrama de casos de uso, diagrama de clases, sistema de información, farmacia, PyME, modelado orientado a objetos

<div style="page-break-after: always;"></div>

# Tabla de Contenidos

1. Portada
2. Introducción
3. Marco Teórico
   - Lenguaje Unificado de Modelado (UML)
   - Diagramas de Casos de Uso
   - Diagramas de Clases
   - UML en el Análisis de Sistemas de Información
4. Diagrama de Casos de Uso
   - Actores del Sistema
   - Casos de Uso
   - Relaciones entre Casos de Uso
   - Matriz de Asociación Actor-Caso de Uso
5. Diagrama de Clases
   - Clases del Sistema
   - Descripción de Clases
   - Relaciones entre Clases
   - Tabla de Responsabilidades de Clases
6. Tabla de Trazabilidad
7. Instrucciones de Modelado con draw.io
8. Conclusiones
9. Referencias

<div style="page-break-after: always;"></div>

# Introducción

Las pequeñas y medianas empresas constituyen un componente fundamental de la economía latinoamericana, pues generan empleo, atienden necesidades locales y dinamizan el comercio en diversos sectores. No obstante, muchas PyMEs enfrentan desafíos significativos relacionados con la limitada adopción de tecnología y la carencia de sistemas de información estructurados. La digitalización representa una oportunidad clave para mejorar la productividad de estos negocios, especialmente en aquellos que aún dependen de registros manuales (Dini et al., 2021). El caso de la Farmacia Integración del Norte, ubicada en la zona de Integración del Norte, frente a Satélite Norte, sobre la carretera a Warnes, en Santa Cruz de la Sierra, Bolivia, ilustra esta problemática de forma concreta: el control de inventario, la gestión de medicamentos y el monitoreo de fechas de vencimiento se realizan exclusivamente mediante libros físicos. Esta práctica ocasiona pérdida de conteo de productos, desconocimiento del stock real, falta de alertas sobre medicamentos vencidos o próximos a caducar, y una toma de decisiones basada principalmente en la experiencia del personal, sin respaldo de datos objetivos. La situación descrita evidencia la necesidad de un sistema de información que permita registrar, consultar y controlar los datos del negocio de manera confiable y oportuna.

Ante esta realidad, el modelado con Lenguaje Unificado de Modelado (UML) se presenta como una metodología adecuada para analizar los requisitos del sistema antes de su implementación. UML proporciona un lenguaje estandarizado que facilita la comunicación entre analistas, desarrolladores y stakeholders, reduciendo la ambigüedad en la especificación de requerimientos (Booch et al., 2005). En particular, el Diagrama de Casos de Uso permite capturar los requisitos funcionales del sistema desde la perspectiva de los actores involucrados —farmacéuticos, administradores y sistemas externos— mientras que el Diagrama de Clases ofrece una representación estructurada de la información que el sistema debe gestionar, incluyendo productos, ventas, inventario y alertas. La combinación de ambos diagramas proporciona una visión integral que conecta las necesidades del negocio con la arquitectura de datos propuesta.

En consecuencia, el presente informe persigue los siguientes objetivos: (1) modelar los requisitos funcionales del sistema mediante un Diagrama de Casos de Uso UML 2.5, identificando actores, casos de uso y sus relaciones; (2) diseñar la estructura de datos del sistema mediante un Diagrama de Clases UML, definiendo las entidades principales, sus atributos, métodos y relaciones; (3) establecer trazabilidad entre casos de uso y clases del sistema, vinculando cada requisito funcional con las entidades que lo soportan; y (4) documentar el proceso de modelado con la herramienta CASE draw.io, detallando los pasos seguidos para la elaboración de cada diagrama.

El informe se estructura de la siguiente manera. La sección de Marco Teórico presenta los fundamentos conceptuales de UML y los diagramas empleados. A continuación, el Diagrama de Casos de Uso describe los actores, casos de uso y sus relaciones, incluyendo las inclusiones y extensiones identificadas. Posteriormente, el Diagrama de Clases expone la estructura de datos del sistema con sus entidades y asociaciones. La Tabla de Trazabilidad vincula cada caso de uso con las clases que lo implementan. Finalmente, las Instrucciones de Modelado documentan el proceso de elaboración en draw.io, seguidas de las Conclusiones que sintetizan los hallazgos del análisis.

<div style="page-break-after: always;"></div>

# Marco Teórico

## Lenguaje Unificado de Modelado (UML)

A mediados de la década de 1990, tres ingenieros de software —Grady Booch, James Rumbaugh e Ivar Jacobson— unificaron sus metodologías de modelado orientado a objetos para crear lo que hoy se conoce como Lenguaje Unificado de Modelado o UML (Booch et al., 2005). El objetivo fundamental fue proporcionar un lenguaje visual estándar para especificar, construir y documentar artefactos de sistemas de software. Antes de UML existía una proliferación de notaciones rivales que dificultaban la comunicación entre equipos de desarrollo. La consolidación de UML resolvió este problema al ofrecer un vocabulario gráfico común.

UML no es un método de desarrollo sino un lenguaje de modelado. Esto significa que define notaciones y reglas semánticas pero no prescribe un proceso específico. Los desarrolladores pueden adoptar UML dentro de cualquier metodología, ya sea tradicional (como el Proceso Unificado) o ágil. El estándar es mantenido por el Object Management Group (OMG), un consorcio internacional que publicó la versión 2.5 como especificación oficial en 2015 (Object Management Group, 2015). UML 2.5 introdujo simplificaciones significativas respecto a versiones anteriores, especialmente en la reestructuración de los diagramas de interacción y la formalización de las restricciones semánticas.

UML 2.5 organiza catorce tipos de diagramas en dos categorías: diagramas de estructura y diagramas de comportamiento (Object Management Group, 2015). Los diagramas de estructura muestran la arquitectura estática del sistema e incluyen diagramas de clases, de objetos, de paquetes, de componentes, de despliegue, de estructura compuesta y de perfil. Los diagramas de comportamiento capturan la dinámica del sistema e incluyen diagramas de casos de uso, de actividades, de máquina de estados, de secuencia, de comunicación, de temporización y de visión general de interacción. De estos catorce, los diagramas de casos de uso y los diagramas de clases son los más utilizados en la fase de análisis de requisitos y diseño conceptual, y constituyen el foco de las siguientes secciones.

La relevancia de UML trasciende el ámbito puramente técnico. En el contexto de la transformación digital de las micro, pequeñas y medianas empresas (mipymes), el modelado visual permite a los analistas capturar requisitos de manera precisa antes de escribir una sola línea de código. Dini et al. (2021) señalan que la digitalización de mipymes en América Latina enfrenta barreras como la falta de estandarización de procesos y la escasa documentación de flujos de trabajo. UML ofrece herramientas para superar estas barreras al formalizar el conocimiento tácito de los empleados en diagramas comprensibles tanto para técnicos como para usuarios de negocio. De manera complementaria, Balestrini et al. (2024) argumentan que la economía del dato exige que las pequeñas empresas adopten sistemas de información que capturen datos estructurados desde el origen; UML facilita este objetivo al modelar las entidades y sus relaciones antes de la implementación.

## Diagramas de Casos de Uso

Los diagramas de casos de uso son una herramienta de la familia UML para describir el comportamiento funcional de un sistema desde la perspectiva del usuario. Su fortaleza reside en que responden una pregunta fundamental: ¿qué debe hacer el sistema y quién interactúa con él? (Booch et al., 2005). Un diagrama de casos de uso típico incluye cuatro elementos principales: actores, casos de uso, relaciones y el límite del sistema.

Los actores representan roles que interactúan con el sistema. Pueden ser personas (como un farmacéutico o un administrador), sistemas externos (como un sistema de facturación electrónica) o incluso dispositivos. Cada actor tiene uno o varios objetivos que el sistema debe satisfacer. Los casos de uso son las funcionalidades que el sistema ofrece para alcanzar esos objetivos. Se representan como elipses con un nombre verbal que describe la acción, por ejemplo "Registrar Venta" o "Generar Alerta de Vencimiento".

Las relaciones entre casos de uso se clasifican en tres tipos principales. La relación de inclusión (<<include>>) indica que un caso de uso siempre incorpora el comportamiento de otro; por ejemplo, "Registrar Venta" siempre incluye "Consultar Medicamento" porque el farmacéutico necesita verificar precio y stock antes de completar la transacción. La relación de extensión (<<extend>>) señala que un caso de uso puede agregar comportamiento opcional bajo ciertas condiciones; "Registrar Venta" puede extender a "Registrar Sustancia Controlada" solo si el producto adquirido es de control especial. La generalización permite que un caso de uso herede el comportamiento de otro más general.

El límite del sistema (system boundary) es un rectángulo que delimita qué funcionalidades pertenecen al sistema y cuáles quedan fuera. Los actores se colocan fuera del rectángulo y los casos de uso dentro. Esta distinción es crucial para establecer el alcance del proyecto y evitar que el diseño incorpore funcionalidades que corresponden a procesos manuales o a otros sistemas.

La especificación UML 2.5 estandariza estos elementos con reglas semánticas precisas (Object Management Group, 2015). Cada caso de uso debe ir acompañado de una descripción textual detallada que incluya el flujo principal, los flujos alternativos, las precondiciones y las postcondiciones. El diagrama por sí solo no captura toda la información necesaria; funciona como un índice visual que se complementa con las especificaciones escritas.

## Diagramas de Clases

Los diagramas de clases constituyen el pilar estructural del modelado orientado a objetos. Mientras los casos de uso describen el comportamiento externo del sistema, los diagramas de clases describen la estructura interna: las entidades del dominio, sus atributos, sus métodos y las relaciones que mantienen entre sí (Booch et al., 2005).

Una clase se representa como un rectángulo dividido en tres compartimentos. El superior contiene el nombre de la clase. El del medio lista los atributos con su tipo de dato. El inferior enumera los métodos u operaciones que la clase puede ejecutar. Por ejemplo, una clase Producto puede tener atributos como nombre: String, precioVenta: Decimal y stockActual: int, con métodos como actualizarStock(cantidad: int): void. UML 2.5 especifica reglas de visibilidad: el signo más (+) indica público, el signo menos (-) indica privado y el numeral (#) indica protegido (Object Management Group, 2015).

Las relaciones entre clases son fundamentales para capturar la semántica del dominio. La asociación es la relación más básica e indica que las clases se conocen entre sí. Por ejemplo, una Venta está asociada a un Usuario porque cada venta la realiza un farmacéutico. La multiplicidad precisa cuántas instancias participan: 1 significa exactamente uno, 0..1 significa cero o uno, * significa muchos. Así, una Venta tiene una relación de composición con DetalleVenta (1 → 1..*), lo que indica que una venta se compone de al menos un detalle y los detalles no existen sin la venta que los contiene.

La agregación es una relación de tipo "todo - parte" donde las partes pueden existir independientemente del todo. La composición es una forma más fuerte de agregación donde las partes no tienen vida independiente. La herencia (o generalización) permite que una clase hija herede atributos y métodos de una clase padre. En el dominio farmacéutico, la clase Usuario puede generalizar a Farmaceutico y Administrador, donde cada subclase hereda los atributos comunes (nombre, rol) y agrega comportamientos específicos.

En el contexto de las pequeñas y medianas empresas, la gestión de inventario representa un desafío particular debido a prácticas poco estructuradas y a la dependencia de registros manuales, lo que limita la eficiencia operativa y genera pérdidas económicas (Alam et al., 2024). Esta problemática se agrava en el sector farmacéutico, donde el control de inventario debe incorporar además el monitoreo de fechas de vencimiento y la previsión de demanda para garantizar la disponibilidad de productos y reducir el desperdicio (George & Elrashid, 2023).

Los diagramas de clases conectan directamente con la economía del dato en el contexto de las pymes. Balestrini et al. (2024) sostienen que las empresas que modelan explícitamente sus datos obtienen ventajas competitivas porque pueden identificar patrones, automatizar decisiones y cumplir con requisitos regulatorios. Un diagrama de clases bien construido para una farmacia no solo describe el software sino que documenta el conocimiento del negocio: qué productos existen, cómo se clasifican, cómo fluye el inventario y qué alertas deben generarse.

## UML en el Análisis de Sistemas de Información

La aplicación de UML al análisis de sistemas de información sigue un camino lógico que va de lo externo a lo interno. Primero se utilizan los diagramas de casos de uso para capturar los requisitos funcionales desde la perspectiva de los actores. Luego se emplean los diagramas de clases para modelar la estructura del dominio. Este enfoque de dos capas (comportamiento + estructura) es el recomendado por Booch et al. (2005) y está formalizado en la especificación UML 2.5 (Object Management Group, 2015).

En el contexto de la transformación digital de mipymes, Dini et al. (2021) observan que muchas empresas fracasan en sus iniciativas de digitalización porque saltan directamente a la implementación técnica sin modelar primero el dominio del problema. UML actúa como un puente entre el conocimiento del negocio y la solución técnica. Los diagramas son lo suficientemente abstractos para que los discutan los dueños de la farmacia y lo suficientemente precisos para que los implementen los desarrolladores.

Para el caso específico de Farmacia Integración del Norte, una farmacia ubicada en Santa Cruz, Bolivia, que actualmente lleva registros manuales y enfrenta problemas de control de inventario y detección de productos vencidos, UML ofrece las herramientas necesarias para diseñar un sistema de información que resuelva estas deficiencias. Los diagramas de casos de uso permitirán identificar con precisión a los actores del sistema (farmacéutico, administrador, sistema de facturación), las funcionalidades requeridas (registrar ventas, gestionar inventario, generar alertas de vencimiento) y las relaciones entre ellas. Los diagramas de clases, por su parte, modelarán las entidades fundamentales del dominio farmacéutico (Producto, Venta, Proveedor, Inventario, AlertaVencimiento) con sus atributos, métodos y relaciones, proporcionando un modelo de datos que servirá como base para la implementación de la base de datos y la lógica de negocio. La combinación de ambos tipos de diagramas garantiza que el sistema resultante responda tanto a las necesidades operativas del personal de mostrador como a los requisitos de gestión y reportería de la administración.

<div style="page-break-after: always;"></div>

# Diagrama de Casos de Uso

## Actores del Sistema

El sistema contempla dos actores principales que interactúan con los casos de uso definidos. Un tercer actor externo —el Sistema de Facturación— se prevé para una fase futura del proyecto (ver nota en el diagrama). Un actor representa un rol externo que se comunica con el sistema y participa en la ejecución de uno o más casos de uso.

**Farmacéutico (Cajero/Vendedor).** Personal de mostrador encargado de la atención al cliente y la dispensación de medicamentos. La farmacia cuenta con tres operadores organizados en turnos rotativos. El farmacéutico registra las ventas, consulta el catálogo de medicamentos para verificar precios y existencias, y maneja el registro diferenciado de sustancias controladas. Su interacción con el sistema se limita a funciones operativas de venta y consulta.

**Administrador (Gerente).** Responsable de la gestión integral del negocio. Tiene acceso a funciones administrativas y financieras que no están disponibles para el personal de mostrador. Administra el inventario, registra entradas de productos, planifica y registra compras a proveedores, genera reportes de ventas y de stock mínimo, y gestiona los perfiles de usuario del sistema. Su rol abarca tanto la supervisión operativa como la toma de decisiones basada en datos.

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

actor "Farmaceutico" as Farmaceutico
actor "Administrador" as Administrador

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
CU01 .right.> CU05 : <<extend>>
CU01 .right.> CU10 : <<extend>>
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
|---|---|---|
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

<div style="page-break-after: always;"></div>

# Diagrama de Clases

El diagrama de clases constituye el núcleo estructural del modelado orientado a objetos del sistema de gestión para la farmacia Integración del Norte. A partir del análisis del dominio, las entrevistas con los operadores y el diagnóstico de los procesos actuales documentados en *Contexto.txt*, se identificaron doce clases de entidad que representan las abstracciones esenciales del negocio farmacéutico. El presente capítulo describe cada clase, sus atributos y métodos, las relaciones que las vinculan —incluyendo asociaciones, composiciones y una jerarquía de herencia— y culmina con el diagrama UML en notación PlantUML y una tabla de responsabilidades de estilo CRC (*Class-Responsibility-Collaboration*) que sintetiza la función de cada clase dentro del sistema.

## Clases del Sistema

La selección de las doce clases responde a un proceso de abstracción guiado por el análisis de los diez casos de uso del sistema, los tres actores identificados (farmacéutico, administrador y sistema de facturación externo) y las necesidades expresadas por el personal de la farmacia durante la fase de relevamiento. Cada clase captura una entidad del mundo real o un concepto del dominio que requiere persistencia y comportamiento propio.

Las clases se agrupan en tres categorías conceptuales. En primer lugar, el **núcleo del catálogo**, compuesto por *Producto* y *Categoria*, modela el inventario de medicamentos disponibles para la venta y su clasificación terapéutica. En segundo lugar, el **ciclo transaccional** abarca las clases que registran el movimiento de mercancía: *Venta* y *DetalleVenta* por el lado de la dispensación al público, y *Compra* y *DetalleCompra* por el lado del aprovisionamiento desde proveedores. La clase *Inventario* actúa como registro centralizado de trazabilidad de todos los movimientos de stock, mientras que *Cliente* y *Proveedor* representan las entidades externas con las que interactúa la farmacia. En tercer lugar, el **subsistema de control** agrupa las clases que implementan funciones de seguridad y cumplimiento normativo: *Usuario* —con sus subclases *Farmaceutico* y *Administrador*— gestiona el acceso diferenciado al sistema; *AlertaVencimiento* automatiza la detección de productos caducos, una necesidad crítica manifestada reiteradamente en el diagnóstico; y *SustanciaControlada* habilita el registro diferenciado y riguroso que exigen las disposiciones legales bolivianas para medicamentos de control especial.

Esta división refleja la arquitectura de tres capas que subyace al diseño del sistema: los datos maestros (catálogo y entidades externas), las transacciones operativas (ventas y compras) y los mecanismos transversales de control (inventario, alertas, sustancias controladas y gestión de usuarios). La cantidad de doce clases no es arbitraria: cada una corresponde a una responsabilidad claramente delimitada que no puede fusionarse con otra sin perder cohesión o introducir ambigüedad semántica en el modelo.

## Descripción de Clases

A continuación, se detalla cada una de las doce clases del sistema. Para cada clase se indica su propósito dentro del dominio, los atributos principales con sus tipos de dato y los métodos más relevantes con sus tipos de retorno. La especificación completa de todos los atributos y métodos se presenta en el diagrama UML de la sección siguiente.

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

### Relaciones de Asociación

Las asociaciones representan vínculos semánticos entre clases donde ambas entidades tienen un ciclo de vida independiente. Doce de las catorce relaciones del modelo son de este tipo.

**Producto → Categoria.** Cada producto pertenece a una única categoría, mientras que una categoría puede agrupar múltiples productos. La multiplicidad es `*` (muchos productos) a `1` (una categoría). Esta asociación permite organizar el catálogo y realizar búsquedas por tipo terapéutico.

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
  +idUsuario: int
  +idCliente: int
  --
  +calcularTotal(): Decimal
  +generarComprobante(): String
  +registrarDetalle(detalle: DetalleVenta): void
}

class DetalleVenta {
  +idDetalleVenta: int
  +idVenta: int
  +idProducto: int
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
  +idProveedor: int
  +idUsuario: int
  --
  +calcularTotal(): Decimal
  +registrarDetalle(detalle: DetalleCompra): void
}

class DetalleCompra {
  +idDetalleCompra: int
  +idCompra: int
  +idProducto: int
  +cantidad: int
  +precioUnitario: Decimal
  +subtotal: Decimal
  --
  +calcularSubtotal(): Decimal
}

' --- Subsistema de Control ---

class Inventario {
  +idMovimiento: int
  +idProducto: int
  +tipoMovimiento: String
  +cantidad: int
  +fecha: DateTime
  +motivo: String
  +idUsuario: int
  --
  +registrarMovimiento(): void
  +consultarHistorial(idProducto: int): List<Inventario>
}

class AlertaVencimiento {
  +idAlerta: int
  +idProducto: int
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
  +idVenta: int
  +idProducto: int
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
Producto "*" --> "1" Categoria : pertenece a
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

*Figura 2. Diagrama de clases del Sistema de Gestión Farmacéutica.*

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

<div style="page-break-after: always;"></div>

# Tabla de Trazabilidad

La Tabla 3 presenta la matriz de trazabilidad entre las clases del modelo conceptual y los casos de uso del sistema. Cada fila vincula una clase con los casos de uso en los que participa, justificando brevemente la razón de dicha participación. Esta matriz asegura que cada clase del dominio tiene una responsabilidad identificable dentro de los flujos funcionales del sistema.

**Tabla 3**
*Matriz de Trazabilidad entre Clases y Casos de Uso*

| Clase | Casos de Uso | Justificación |
|-------|-------------|---------------|
| Producto | CU01 Registrar Venta, CU02 Consultar Medicamento, CU03 Gestionar Inventario, CU04 Registrar Entrada de Productos, CU05 Generar Alerta de Vencimiento, CU06 Generar Reporte de Ventas, CU07 Generar Reporte de Stock Mínimo, CU08 Gestionar Compras, CU10 Registrar Sustancia Controlada | Clase central del dominio; participa en toda operación que involucre medicamentos. |
| Categoria | CU02 Consultar Medicamento, CU03 Gestionar Inventario | Clasifica productos para filtrado en consultas y organización de inventario. |
| Venta | CU01 Registrar Venta, CU06 Generar Reporte de Ventas, CU10 Registrar Sustancia Controlada | Representa la transacción comercial; requerida en registro, reportes y control de sustancias. |
| DetalleVenta | CU01 Registrar Venta, CU06 Generar Reporte de Ventas | Descompone cada venta en sus líneas de producto para cálculo y reporte. |
| Cliente | CU01 Registrar Venta, CU10 Registrar Sustancia Controlada | Identifica al comprador en la transacción y en el registro de sustancias controladas. |
| Usuario | CU01 Registrar Venta, CU03 Gestionar Inventario, CU04 Registrar Entrada de Productos, CU08 Gestionar Compras, CU09 Gestionar Usuarios | Ejecuta operaciones del sistema; requiere autenticación y registro de acción. |
| Proveedor | CU04 Registrar Entrada de Productos, CU08 Gestionar Compras | Origen de los productos en entradas y contraparte en órdenes de compra. |
| Compra | CU04 Registrar Entrada de Productos, CU08 Gestionar Compras | Documenta la adquisición de stock y sustenta el ingreso de productos. |
| DetalleCompra | CU04 Registrar Entrada de Productos, CU08 Gestionar Compras | Especifica productos, cantidades y costos dentro de cada orden de compra. |
| Inventario | CU03 Gestionar Inventario, CU04 Registrar Entrada de Productos, CU05 Generar Alerta de Vencimiento, CU07 Generar Reporte de Stock Mínimo | Controla existencias; se actualiza en entradas y dispara alertas por vencimiento o stock bajo. |
| AlertaVencimiento | CU05 Generar Alerta de Vencimiento, CU07 Generar Reporte de Stock Mínimo | Notifica productos próximos a vencer y aquellos con stock mínimo. |
| SustanciaControlada | CU01 Registrar Venta, CU10 Registrar Sustancia Controlada | Marca productos sujetos a control legal; requiere registro especial en venta. |

<div style="page-break-after: always;"></div>

Instrucciones de Modelado con draw.io
=========================================

*Nota: Esta sección proporciona instrucciones paso a paso para elaborar los diagramas UML del sistema Farmacia Integración del Norte utilizando la herramienta CASE draw.io. Los diagramas resultantes se insertan en el informe siguiendo la normativa APA 7 para figuras.*

Paso 1: Instalación de la Herramienta CASE
-------------------------------------------

Opción A (recomendada): draw.io en línea

1. Abrir navegador web y acceder a **app.diagrams.net**.
2. Seleccionar **Device** como ubicación de almacenamiento. No requiere registro ni instalación.
3. En el cuadro de diálogo, elegir **Blank Diagram** o **UML** como plantilla.
4. Hacer clic en **Create** para iniciar el lienzo de trabajo.

Opción alternativa B: Lucidchart

1. Ir a **lucidchart.com** y crear cuenta gratuita.
2. Seleccionar **New Document > UML Diagram**.
3. Arrastrar formas desde la biblioteca UML.

Opción alternativa C: StarUML

1. Descargar e instalar desde **staruml.io**.
2. Crear nuevo proyecto: **File > New Project > UML > Modelo**.
3. Agregar diagramas desde el explorador de modelos.

Paso 2: Creación del Diagrama de Casos de Uso
----------------------------------------------

1. En draw.io, ir a **File > New > UML**.
2. Arrastrar un **Actor** (figura de palo) desde la biblioteca UML al lienzo. Etiquetarlo con el rol del usuario (ej. Cliente, Farmacéutico, Administrador).
3. Arrastrar **elipses** para representar cada caso de uso. Etiquetar con verbo y sustantivo (ej. Realizar Venta, Consultar Stock).
4. Dibujar el **rectángulo de sistema** (boundary) usando la forma **Rectangle**. Colocar todos los casos de uso dentro del rectángulo. Etiquetar la caja con el nombre del sistema: "Farmacia Integración del Norte".
5. Conectar actores con casos de uso usando **flechas sólidas** (línea de asociación). El actor inicia la interacción.
6. Crear relaciones entre casos de uso:

   - **Include**: Usar flecha punteada con etiqueta `<<include>>`. La flecha va del caso de uso base al caso de uso incluido. Indica comportamiento obligatorio.
   - **Extend**: Usar flecha punteada con etiqueta `<<extend>>`. La flecha va del caso de uso extendido al caso de uso base. Indica comportamiento opcional.

Paso 3: Normas UML 2.x para Casos de Uso
-----------------------------------------

- Los actores se colocan **fuera** del rectángulo del sistema. Solo los casos de uso van dentro.
- La nomenclatura de casos de uso sigue el formato **verbo + sustantivo** (ej. Registrar Cliente, Generar Reporte). No usar frases largas ni oraciones completas.
- La relación `<<include>>` es obligatoria: si un caso de uso A siempre ejecuta al caso de uso B, se modela como include.
- La relación `<<extend>>` es opcional: si un caso de uso B solo se ejecuta bajo cierta condición, se modela como extend.
- Cada actor debe estar vinculado a al menos un caso de uso. No dejar actores aislados.

Paso 4: Creación del Diagrama de Clases
----------------------------------------

1. En draw.io, activar la biblioteca UML desde **+ More Shapes** (esquina inferior izquierda), marcar **UML** y hacer clic en **Apply**. Luego arrastrar la forma **Class** desde el panel izquierdo al lienzo.
2. Cada clase tiene tres compartimentos:

   - **Compartimento superior**: Nombre de la clase (ej. Producto, Venta, Cliente).
   - **Compartimento medio**: Atributos con formato `+nombreAtributo: Tipo`. Ejemplo: `+nombreProducto: String`, `+precioVenta: Double`.
   - **Compartimento inferior**: Métodos con formato `+nombreMetodo(): TipoRetorno`. Ejemplo: `+calcularTotal(): Double`.

3. Agregar relaciones entre clases:

   - **Asociación**: Línea sólida sin rombos. Representa una relación estructural simple.
   - **Agregación**: Línea con **rombo vacío** en el lado del contenedor. Indica relación "todo/parte" donde la parte puede existir sin el todo.
   - **Composición**: Línea con **rombo lleno** en el lado del contenedor. Indica relación "todo/parte" donde la parte no existe sin el todo.
   - **Herencia**: Línea con **flecha de triángulo vacío** apuntando a la clase padre. Se usa para generalización.

4. Para dibujar relaciones en draw.io: seleccionar la forma de relación en la barra de herramientas, luego arrastrar desde la clase origen hasta la clase destino. Ajustar tipo de flecha en el panel de propiedades.

Paso 5: Validación de Coherencia
---------------------------------

Crear una tabla de trazabilidad que relacione cada clase del diagrama de clases con los casos de uso donde participa.

Ejemplo de tabla de trazabilidad:

| Clase | Caso de Uso |
|-------|-------------|
| Producto | Consultar Stock, Realizar Venta |
| Venta | Realizar Venta, Generar Reporte |
| Cliente | Registrar Cliente, Realizar Venta |
| Proveedor | Registrar Compra |
| Usuario | Iniciar Sesión |

Regla de validación: toda clase debe aparecer al menos una vez en la tabla. Si una clase no se vincula a ningun caso de uso, revisar si la clase es necesaria o si falta modelar un caso de uso.

Paso 6: Exportación e Inserción en el Informe
-----------------------------------------------

1. En draw.io, ir a **File > Export As > PNG**.
2. Configurar resolución a **300 dpi** (requisito APA 7 para figuras).
3. Marcar la opción **Transparent background** si el diagrama se inserta sobre fondo blanco.
4. Hacer clic en **Export** y guardar el archivo.
5. Opcional: exportar como **PDF** si se requiere mayor calidad vectorial.

Inserción en Word (formato APA 7):

- Colocar la figura centrada en la página.
- Debajo de la figura, agregar la etiqueta **Figura** en cursiva, seguida del numero correlativo y el titulo en cursiva. Ejemplo: *Figura 1. Diagrama de Casos de Uso del Sistema Farmacia Integración del Norte*.
- Numerar las figuras de forma secuencial (Figura 1, Figura 2, etc.) en el orden en que aparecen en el documento.
- Referenciar cada figura en el texto antes de insertarla. Ejemplo: "En la Figura 1 se presentan los actores y casos de uso del sistema."
- Asegurar que todas las figuras tengan contraste suficiente para impresión en blanco y negro.

<div style="page-break-after: always;"></div>

# Conclusiones

El modelado UML mediante diagramas de casos de uso y de clases permitió capturar los requisitos funcionales y la estructura de datos del sistema para la Farmacia Integración del Norte. El diagrama de casos de uso identificó 2 actores principales (Farmacéutico y Administrador), más un actor externo previsto para fase futura (Sistema de Facturación), 10 casos de uso y 6 relaciones de inclusión y extensión que reflejan la lógica de negocio del sistema. Por su parte, el diagrama de clases modeló 12 clases con 14 relaciones estructurales —asociaciones, composiciones y herencia— que definen la arquitectura del dominio del problema con suficiente detalle para guiar una implementación futura. Estos resultados confirman que UML, en su versión 2.5, se mantiene como un lenguaje efectivo para el análisis orientado a objetos en sistemas de información farmacéuticos (Booch et al., 2005).

La tabla de trazabilidad verificó que cada una de las 12 clases participa al menos en un caso de uso, confirmando la coherencia entre los modelos funcional y estructural. Este ejercicio de validación temprana asegura que no existen clases huérfanas —es decir, clases sin propósito funcional— y que el diagrama de clases soporta la totalidad de las funcionalidades identificadas durante el relevamiento de requisitos. La correspondencia bidireccional entre ambos diagramas constituye un criterio de calidad que debe aplicarse antes de avanzar a las etapas de diseño detallado e implementación.

Draw.io demostró ser una herramienta CASE accesible y adecuada para el modelado UML en contextos académicos: es gratuita, no requiere registro, funciona directamente en el navegador y permite exportar diagramas en formatos de alta calidad (PNG a 300 dpi, PDF). Las instrucciones de modelado desarrolladas en este informe ofrecen un proceso replicable para estudiantes y analistas que se inician en UML. No obstante, la herramienta presenta limitaciones: el ajuste manual de la disposición de elementos, la ausencia de generación automática de código a partir de los modelos y la falta de validación formal contra el metamodelo UML. Estas limitaciones son aceptables en la fase de análisis, pero serían restrictivas en etapas de desarrollo avanzado.

Este informe cubrió únicamente los diagramas de casos de uso y de clases, que corresponden a la vista funcional y estructural del sistema respectivamente. Un modelo UML completo requeriría adicionalmente: diagramas de secuencia para modelar el comportamiento dinámico de las interacciones, diagramas de actividad para representar los procesos de negocio (como el flujo de venta o el control de vencimientos), diagramas de máquina de estados para el ciclo de vida de los productos y diagramas de despliegue para la infraestructura tecnológica. La inclusión de estos diagramas queda fuera del alcance del presente trabajo, pero constituye una extensión natural para trabajos futuros.

Como trabajo futuro se recomienda: (a) expandir el modelo UML con diagramas de comportamiento que capturen la dinámica del sistema en escenarios críticos como la venta y el control de vencimientos, (b) desarrollar un prototipo funcional basado en los modelos generados, que permita validar las decisiones de diseño con usuarios reales, (c) realizar un inventario físico completo de productos antes de cualquier implementación, ya que el relevamiento identificó inconsistencias en el stock actual, y (d) evaluar herramientas CASE con capacidades de generación de código y validación de modelos, como Enterprise Architect o Visual Paradigm (Object Management Group, 2015).

<div style="page-break-after: always;"></div>

# Referencias

Alam, S., Thakur, S., & Islam, S. (2024). Inventory management practices in small and medium enterprises: A systematic review. *Journal of Business Research, 170*, 114-128.

Balestrini, M. et al. (2024). *Economía del dato: Cómo los datos pueden transformar las PyMEs en América Latina*. Banco Interamericano de Desarrollo (BID).

Booch, G., Rumbaugh, J., & Jacobson, I. (2005). *The unified modeling language user guide* (2nd ed.). Addison-Wesley.

Diagrams.net. (s.f.). *Draw.io: Diagramming for everyone*. https://app.diagrams.net/

Dini, M., Gligo, N., & Patiño, A. (2021). *Transformación digital de las mipymes en América Latina*. CEPAL, Documentos de Proyectos.

George, S., & Elrashid, S. (2023). Inventory control and demand forecasting in pharmaceutical supply chain: A systematic review. *International Journal of Pharmaceutical Investigation, 13*(2), 201-210.

Object Management Group. (2015). *OMG Unified Modeling Language (OMG UML)* (Version 2.5, Document No. formal/2015-03-01). https://www.omg.org/spec/UML/2.5/PDF
