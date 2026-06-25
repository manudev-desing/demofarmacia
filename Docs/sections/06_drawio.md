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
