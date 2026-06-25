#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Generate DER (Entity-Relationship Diagram) from schema.sql via PlantUML."""

import zlib
import urllib.request
import urllib.error
import os
import sys

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
PLANTUML_SERVER = "https://www.plantuml.com/plantuml/png/"
B64 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"

# ---- PlantUML encoding (reused from render_plantuml.py) ----

def encode6bit(b):
    if 0 <= b < 64:
        return B64[b]
    return "?"

def encode_plantuml(text: str) -> str:
    data = text.encode("utf-8")
    obj = zlib.compressobj(level=9, wbits=-15, memLevel=9)
    compressed = obj.compress(data) + obj.flush()
    result = []
    i, n = 0, len(compressed)
    while i < n:
        if i + 2 < n:
            b1, b2, b3 = compressed[i], compressed[i + 1], compressed[i + 2]
            result.append(encode6bit((b1 >> 2) & 0x3F))
            result.append(encode6bit(((b1 & 0x3) << 4) | ((b2 >> 4) & 0xF)))
            result.append(encode6bit(((b2 & 0xF) << 2) | ((b3 >> 6) & 0x3)))
            result.append(encode6bit(b3 & 0x3F))
            i += 3
        elif i + 1 < n:
            b1, b2 = compressed[i], compressed[i + 1]
            result.append(encode6bit((b1 >> 2) & 0x3F))
            result.append(encode6bit(((b1 & 0x3) << 4) | ((b2 >> 4) & 0xF)))
            result.append(encode6bit(((b2 & 0xF) << 2)))
            i += 2
        else:
            b1 = compressed[i]
            result.append(encode6bit((b1 >> 2) & 0x3F))
            result.append(encode6bit(((b1 & 0x3) << 4)))
            i += 1
    return "".join(result)

def render(plantuml_text: str, output_filename: str) -> bool:
    print(f"Encoding {output_filename}...")
    encoded = encode_plantuml(plantuml_text)
    url = PLANTUML_SERVER + encoded
    print(f"  URL length: {len(url)} chars")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            png_bytes = resp.read()
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            with open(output_path, "wb") as f:
                f.write(png_bytes)
            size_kb = len(png_bytes) / 1024
            print(f"  Saved: {output_path} ({size_kb:.1f} KB)")
            return True
    except urllib.error.URLError as e:
        print(f"  ERROR: {e}")
        return False

# ---- PlantUML ERD source generation ----

PLANTUML = r"""@startuml
' DER - Diagrama Entidad-Relacion - Sistema Farmacia
' Basado en schema.sql (12 tablas, SQLite)

skinparam backgroundColor #FFFFFF
skinparam defaultFontSize 12
skinparam packageBorderColor #2C3E50
skinparam packageFontColor #2C3E50
skinparam packageFontSize 14
skinparam packageFontStyle bold
skinparam entity {
    BorderColor #2C3E50
    BackgroundColor #ECF0F1
    FontColor #2C3E50
}
skinparam arrowColor #7F8C8D
skinparam arrowThickness 1.5

left to right direction

package "Catálogo" as cat {
    entity "categoria" as categoria {
        * id_categoria : INTEGER <<PK>>
        --
        nombre : TEXT <<NOT NULL>>
        descripcion : TEXT
    }

    entity "producto" as producto {
        * id_producto : INTEGER <<PK>>
        --
        nombre : TEXT <<NOT NULL>>
        descripcion : TEXT
        precio_venta : REAL <<NOT NULL>>
        precio_compra : REAL
        stock_actual : INTEGER (DEFAULT 0)
        stock_minimo : INTEGER (DEFAULT 5)
        fecha_vencimiento : DATE
        lote : TEXT
        presentacion : TEXT
        ubicacion : TEXT
        es_controlado : INTEGER (DEFAULT 0)
        ** id_categoria : INTEGER <<FK>>
    }
}

package "Actores" as act {
    entity "usuario" as usuario {
        * id_usuario : INTEGER <<PK>>
        --
        nombre : TEXT <<NOT NULL>>
        rol : TEXT <<CHECK ('farmaceutico','administrador')>>
        turno : TEXT
        activo : INTEGER (DEFAULT 1)
        password_hash : TEXT <<NOT NULL>>
    }

    entity "cliente" as cliente {
        * id_cliente : INTEGER <<PK>>
        --
        nombre : TEXT
        documento : TEXT <<UNIQUE>>
        telefono : TEXT
    }

    entity "proveedor" as proveedor {
        * id_proveedor : INTEGER <<PK>>
        --
        nombre : TEXT <<NOT NULL>>
        contacto : TEXT
        telefono : TEXT
        direccion : TEXT
    }
}

package "Ventas" as ventas {
    entity "venta" as venta {
        * id_venta : INTEGER <<PK>>
        --
        fecha : DATETIME (DEFAULT CURRENT_TIMESTAMP)
        total : REAL
        tipo_comprobante : TEXT (DEFAULT 'CI')
        ** id_usuario : INTEGER <<FK>> <<NOT NULL>>
        ** id_cliente : INTEGER <<FK>>
    }

    entity "detalle_venta" as detalle_venta {
        * id_detalle_venta : INTEGER <<PK>>
        --
        cantidad : INTEGER <<CHECK (>0)>> <<NOT NULL>>
        precio_unitario : REAL <<NOT NULL>>
        subtotal : REAL
        ** id_venta : INTEGER <<FK>> <<NOT NULL>>
        ** id_producto : INTEGER <<FK>> <<NOT NULL>>
    }

    entity "sustancia_controlada" as sustancia_controlada {
        * id_registro : INTEGER <<PK>>
        --
        nro_receta : TEXT <<NOT NULL>>
        documento_paciente : TEXT <<NOT NULL>>
        medico_prescriptor : TEXT <<NOT NULL>>
        fecha_dispensacion : DATETIME (DEFAULT CURRENT_TIMESTAMP)
        ** id_venta : INTEGER <<FK>> <<NOT NULL>>
        ** id_producto : INTEGER <<FK>> <<NOT NULL>>
    }
}

package "Compras" as compras {
    entity "compra" as compra {
        * id_compra : INTEGER <<PK>>
        --
        fecha : DATETIME (DEFAULT CURRENT_TIMESTAMP)
        total : REAL
        nro_factura : TEXT
        ** id_proveedor : INTEGER <<FK>> <<NOT NULL>>
        ** id_usuario : INTEGER <<FK>> <<NOT NULL>>
    }

    entity "detalle_compra" as detalle_compra {
        * id_detalle_compra : INTEGER <<PK>>
        --
        cantidad : INTEGER <<CHECK (>0)>> <<NOT NULL>>
        precio_unitario : REAL <<NOT NULL>>
        subtotal : REAL
        ** id_compra : INTEGER <<FK>> <<NOT NULL>>
        ** id_producto : INTEGER <<FK>> <<NOT NULL>>
    }
}

package "Inventario y Alertas" as invalert {
    entity "inventario" as inventario {
        * id_movimiento : INTEGER <<PK>>
        --
        tipo_movimiento : TEXT <<CHECK ('entrada','salida','ajuste','baja')>> <<NOT NULL>>
        cantidad : INTEGER <<NOT NULL>>
        fecha : DATETIME (DEFAULT CURRENT_TIMESTAMP)
        motivo : TEXT
        ** id_producto : INTEGER <<FK>> <<NOT NULL>>
        ** id_usuario : INTEGER <<FK>> <<NOT NULL>>
    }

    entity "alerta_vencimiento" as alerta_vencimiento {
        * id_alerta : INTEGER <<PK>>
        --
        fecha_vencimiento : DATE <<NOT NULL>>
        dias_restantes : INTEGER
        estado : TEXT <<CHECK ('pendiente','atendida')>> (DEFAULT 'pendiente')
        fecha_generacion : DATETIME (DEFAULT CURRENT_TIMESTAMP)
        ** id_producto : INTEGER <<FK>> <<NOT NULL>>
    }
}

' ---- Relaciones ----

' Catalogo
producto }o--|| categoria : "N:1\npertenece a"

' Ventas
venta }o--|| usuario : "N:1\natendida por"
venta }o--o| cliente : "N:0..1\npertenece a"
detalle_venta }o--|| venta : "N:1\ncompuesta por"
detalle_venta }o--|| producto : "N:1\ncontiene"
sustancia_controlada }o--|| venta : "N:1\nregistrada en"
sustancia_controlada }o--|| producto : "N:1\ncontrola"

' Compras
compra }o--|| proveedor : "N:1\nsuministrada por"
compra }o--|| usuario : "N:1\nregistrada por"
detalle_compra }o--|| compra : "N:1\ncompuesta por"
detalle_compra }o--|| producto : "N:1\ncontiene"

' Inventario y Alertas
inventario }o--|| producto : "N:1\nafecta a"
inventario }o--|| usuario : "N:1\nregistrado por"
alerta_vencimiento }o--|| producto : "N:1\nalerta sobre"

' Leyenda
legend right
  |= Simbologia |
  | <size:11>* PK : Clave primaria (INTEGER) |
  | <size:11>** FK : Clave foranea |
  | <size:11>|| : Uno |
  | <size:11>o{ : Cero o mas |
  | <size:11>}o : Cero o uno |
  | <size:11>}o-- : Relacion con cardinalidad |
  | <size:11>UNIQUE : Restriccion de unicidad |
  | <size:11>CHECK : Restriccion de verificacion |
endlegend

center footer "Sistema de Gestion de Farmacia - DER v1.0 | Generado: 2026-06-25"
@enduml
"""

# ---- Main ----

def main():
    puml_path = os.path.join(OUTPUT_DIR, "DER.puml")
    with open(puml_path, "w", encoding="utf-8") as f:
        f.write(PLANTUML)
    print(f"PlantUML source saved: {puml_path}")

    ok = render(PLANTUML, "DER.png")
    if ok:
        png_path = os.path.join(OUTPUT_DIR, "DER.png")
        size_kb = os.path.getsize(png_path) / 1024
        print(f"\nDER.png generado exitosamente ({size_kb:.1f} KB)")
        print(f"Ubicacion: {png_path}")
    else:
        print("\nERROR: No se pudo renderizar DER.png", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
