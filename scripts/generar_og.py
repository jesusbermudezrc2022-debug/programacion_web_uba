"""Genera la imagen de Open Graph (og-1200x630.png).

Es un recurso propio: se dibuja con Pillow, no hay material de terceros.
Se usa para que el enlace del sitio se vea bien cuando alguien lo comparte
en WhatsApp, Twitter o Facebook.

Uso:  python scripts/generar_og.py
Requiere: pillow
"""

import os

from PIL import Image, ImageDraw, ImageFont

ANCHO, ALTO = 1280, 720          # lienzo de dibujo (sobre el que se recorta a 1200x630)

AZUL = "#1D4ED8"
AZUL_OSCURO = "#1A44BE"
NARANJA = "#EA580C"
BLANCO = "#FFFFFF"
TEXTO = "#0F172A"
GRIS = "#475569"


def cargar_fuente(tamano, negrita=False):
    """Busca una fuente del sistema; si no está, usa la por defecto de PIL."""
    nombres = ["segoeuib.ttf", "arialbd.ttf"] if negrita else ["segoeui.ttf", "arial.ttf"]
    for nombre in nombres:
        ruta = os.path.join("C:", os.sep, "Windows", "Fonts", nombre)
        if os.path.exists(ruta):
            return ImageFont.truetype(ruta, tamano)
    return ImageFont.load_default()


def texto_envuelto(draw, texto, fuente, ancho_max):
    """Parte el texto en varias líneas para que no se salga del ancho máximo."""
    palabras = texto.split()
    lineas, actual = [], ""
    for palabra in palabras:
        prueba = (actual + " " + palabra).strip()
        if draw.textlength(prueba, font=fuente) > ancho_max and actual:
            lineas.append(actual)
            actual = palabra
        else:
            actual = prueba
    if actual:
        lineas.append(actual)
    return lineas


def main():
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    salida = os.path.join(raiz, "assets", "img", "og-1200x630.png")

    img = Image.new("RGB", (ANCHO, ALTO), BLANCO)
    draw = ImageDraw.Draw(img)

    # Banda superior azul con el nombre del sitio
    draw.rectangle([0, 0, ANCHO, 150], fill=AZUL)
    draw.text((70, 42), "Introducción a la analítica de datos",
              font=cargar_fuente(48, negrita=True), fill=BLANCO)
    draw.rectangle([ANCHO - 96, 56, ANCHO - 64, 88], fill=NARANJA)

    # Título grande (en dos líneas si hace falta)
    titulo = "Aprende a leer datos en 4 módulos cortos"
    lineas = texto_envuelto(draw, titulo, cargar_fuente(56, negrita=True), 1100)
    y = 230
    for linea in lineas:
        x = (ANCHO - draw.textlength(linea, font=cargar_fuente(56, negrita=True))) / 2
        draw.text((x, y), linea, font=cargar_fuente(56, negrita=True), fill=TEXTO)
        y += 74

    # Bajada
    bajada = "Qué es un dato · Tipos de gráficos · Cómo leer un KPI · Buenas prácticas"
    draw.text(((ANCHO - draw.textlength(bajada, font=cargar_fuente(32))) / 2, y + 16),
              bajada, font=cargar_fuente(32), fill=GRIS)

    # Cuatro barras decorativas (el gráfico del sitio)
    # Chicas y abajo: no deben cruzarse con la bajada (que termina ~y=365).
    base = 605
    for i, altura in enumerate((50, 80, 110, 140)):
        x = ANCHO / 2 - 190 + i * 100
        color = NARANJA if i == 3 else AZUL
        draw.rectangle([x, base - altura, x + 70, base], fill=color)

    # Recorta a 1200x630 (medida que pide Open Graph) desde el centro
    izq = (ANCHO - 1200) // 2
    img = img.crop((izq, 0, izq + 1200, 630))
    img.save(salida)
    print(f"Listo: {salida} ({os.path.getsize(salida) // 1024} KB)")


if __name__ == "__main__":
    main()
