#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Render PlantUML diagrams to PNG via plantuml.com public server.
Extracts PlantUML code blocks from the markdown section files.
"""
import zlib
import urllib.request
import urllib.error
import os
import re

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
SECTIONS_DIR = os.path.join(OUTPUT_DIR, "sections")
PLANTUML_SERVER = "https://www.plantuml.com/plantuml/png/"

B64 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"


def encode6bit(b):
    if 0 <= b < 64:
        return B64[b]
    return "?"


def encode_plantuml(text: str) -> str:
    """Encode PlantUML text for plantuml.com server URL."""
    data = text.encode("utf-8")
    obj = zlib.compressobj(level=9, wbits=-15, memLevel=9)
    compressed = obj.compress(data) + obj.flush()

    result = []
    i = 0
    n = len(compressed)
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


def extract_plantuml(md_filename: str) -> str:
    """Extract the first PlantUML code block from a markdown file."""
    filepath = os.path.join(SECTIONS_DIR, md_filename)
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Match ```plantuml ... ``` block
    m = re.search(r"```plantuml\s*\n(.*?)```", content, re.DOTALL)
    if not m:
        raise ValueError(f"No plantuml code block found in {md_filename}")
    return m.group(1).strip()


def render(plantuml_text: str, output_filename: str) -> bool:
    """Render PlantUML text to PNG via plantuml.com."""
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


def main():
    print("=" * 60)
    print("PlantUML -> PNG Renderer (plantuml.com)")
    print("=" * 60)

    diagrams = [
        ("03_casos_uso.md", "diagrama_casos_uso.png"),
        ("04_clases.md", "diagrama_clases.png"),
        ("09_secuencia_registrar_venta.md", "diagrama_secuencia_venta.png"),
        ("10_secuencia_gestionar_inventario.md", "diagrama_secuencia_inventario.png"),
        ("11_secuencia_gestionar_compras.md", "diagrama_secuencia_compras.png"),
        ("12_actividad_proceso_venta.md", "diagrama_actividad_venta.png"),
        ("13_actividad_proceso_compra.md", "diagrama_actividad_compra.png"),
        ("14_despliegue.md", "diagrama_despliegue.png"),
    ]

    ok = True
    for md_file, png_file in diagrams:
        print(f"\nExtracting from {md_file}...")
        try:
            puml = extract_plantuml(md_file)
            ok &= render(puml, png_file)
        except Exception as e:
            print(f"  ERROR extracting: {e}")
            ok = False

    if ok:
        print("\nAll diagrams rendered successfully.")
    else:
        print("\nSome diagrams failed.")


if __name__ == "__main__":
    main()
