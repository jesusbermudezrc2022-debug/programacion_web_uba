#!/usr/bin/env python3
"""
completar_indice.py — Genera el informe y sus números de página reales.

Hace tres pasadas:
  1. Ejecuta generar_informe.py (índice con "—" como marcador).
  2. Convierte a PDF con Microsoft Word y localiza en qué página aparece
     cada título del cuerpo; guarda el resultado en docs/informe/paginas.json.
  3. Vuelve a generar el documento —ahora con los números del índice— y
     produce el PDF final.

Salidas: docs/INFORME.docx y docs/INFORME.pdf
Uso:    python scripts/completar_indice.py
"""

import json
import os
import re
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCX = os.path.join(RAIZ, "docs", "INFORME.docx")
PDF = os.path.join(RAIZ, "docs", "INFORME.pdf")
JSON = os.path.join(RAIZ, "docs", "informe", "paginas.json")
GEN = os.path.join(RAIZ, "scripts", "generar_informe.py")

# Texto que se localiza en el cuerpo para cada entrada del índice.
# Se busca en orden: cada título se localiza a partir de la página en que
# quedó el anterior, para que palabras repetidas (por ejemplo "referencias")
# no confundan la detección.
BUSQUEDAS = [
    ("Introducción", "INTRODUCCIÓN"),
    ("Capítulo I", "CAPÍTULO I"),
    ("1.1", "1.1 Arquitectura de la solución"),
    ("1.2", "1.2 Fase 1: arquitectura"),
    ("1.3", "1.3 Fase 2: CSS3"),
    ("1.4", "1.4 Fase 3: interactividad"),
    ("1.5", "1.5 Fase 4: accesibilidad"),
    ("1.6", "1.6 Fragmentos de código"),
    ("1.7", "1.7 Repositorio de control"),
    ("Capítulo II", "CAPÍTULO II"),
    ("Referencias", "REFERENCIAS"),
    ("Declaración de originalidad", "DECLARACIÓN DE ORIGINALIDAD"),
]


def generar():
    subprocess.run([sys.executable, GEN], check=True, cwd=RAIZ)


def a_pdf():
    """Convierte el DOCX en PDF con Word (también actualiza los campos)."""
    import win32com.client as win32
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        doc = word.Documents.Open(DOCX, ReadOnly=True)
        doc.ExportAsFixedFormat(PDF, 17)   # 17 = wdExportFormatPDF
        doc.Close(False)
    finally:
        word.Quit()


def localizar_paginas():
    from pypdf import PdfReader
    lector = PdfReader(PDF)
    textos = []
    for pagina in lector.pages:
        crudo = pagina.extract_text() or ""
        textos.append(re.sub(r"\s+", " ", crudo).lower())

    # Las dos primeras páginas son portada e índice: el cuerpo empieza en la 3
    # y su numeración impresa comienza en 1.
    paginas = {}
    desde = 2                      # las dos primeras páginas son portada e índice
    for clave, busqueda in BUSQUEDAS:
        objetivo = re.sub(r"\s+", " ", busqueda).lower()
        for i in range(desde, len(textos)):
            if objetivo in textos[i]:
                paginas[clave] = i - 1   # índice 0 -> página impresa
                desde = i
                break
        else:
            paginas[clave] = "—"
    with open(JSON, "w", encoding="utf-8") as fh:
        json.dump(paginas, fh, ensure_ascii=False, indent=2)
    return paginas


def main():
    print("1/3 Generando el documento…")
    generar()
    print("2/3 Convirtiendo a PDF y localizando títulos…")
    a_pdf()
    paginas = localizar_paginas()
    print("   páginas encontradas:", paginas)
    print("3/3 Regenerando con el índice completo y el PDF final…")
    generar()
    a_pdf()
    print("Listo:", DOCX)
    print("Listo:", PDF)


if __name__ == "__main__":
    main()
