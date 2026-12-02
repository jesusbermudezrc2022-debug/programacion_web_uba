#!/usr/bin/env python3
"""
generar_diagrama.py — Diagrama de arquitectura del portal (recurso propio).

Dibuja con Pillow el diagrama que acompaña el informe técnico:
a la izquierda lo que corre en el navegador, a la derecha la infraestructura
de despliegue y los servicios de terceros, y abajo el flujo de publicación.

Salida: docs/informe/diagrama-arquitectura.png
Uso:   python scripts/generar_diagrama.py
"""

import os
from PIL import Image, ImageDraw, ImageFont

# Paleta del sitio (misma que css/styles.css)
AZUL = "#1D4ED8"
AZUL_OSCURO = "#0F172A"
NARANJA = "#EA580C"
GRIS_TEXTO = "#475569"
GRIS_FONDO = "#F8FAFC"
BORDE = "#CBD5E1"
BLANCO = "#FFFFFF"

ANCHO, ALTO = 1500, 900


def fuente(tam, negrita=False):
    """Arial en el tamaño pedido (Windows trae Arial)."""
    nombre = "arialbd.ttf" if negrita else "arial.ttf"
    ruta = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", nombre)
    try:
        return ImageFont.truetype(ruta, tam)
    except OSError:                      # respaldo si no hay Arial
        return ImageFont.load_default()


def caja(d, x, y, w, h, texto, subtexto=None, relleno=BLANCO, borde=AZUL,
         color=AZUL_OSCURO, tam=26, tam_sub=20, radio=14):
    """Recuadro redondeado con texto centrado y una línea secundaria opcional."""
    d.rounded_rectangle([x, y, x + w, y + h], radius=radio, fill=relleno,
                        outline=borde, width=3)
    f1, f2 = fuente(tam, True), fuente(tam_sub)
    if subtexto:
        d.text((x + w / 2, y + h / 2 - 20), texto, font=f1, fill=color, anchor="mm")
        d.text((x + w / 2, y + h / 2 + 24), subtexto, font=f2, fill=GRIS_TEXTO,
               anchor="mm")
    else:
        d.text((x + w / 2, y + h / 2), texto, font=f1, fill=color, anchor="mm")


def flecha(d, x1, y1, x2, y2, color=AZUL):
    """Flecha con punta triangular."""
    d.line([x1, y1, x2, y2], fill=color, width=5)
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    p = 16
    a1 = (x2 - p * math.cos(ang - 0.5), y2 - p * math.sin(ang - 0.5))
    a2 = (x2 - p * math.cos(ang + 0.5), y2 - p * math.sin(ang + 0.5))
    d.polygon([ (x2, y2), a1, a2 ], fill=color)


def main():
    img = Image.new("RGB", (ANCHO, ALTO), BLANCO)
    d = ImageDraw.Draw(img)

    # ---------- Títulos de columna ----------
    d.text((60, 40), "NAVEGADOR (usuario)", font=fuente(30, True), fill=AZUL_OSCURO)
    d.text((830, 40), "INFRAESTRUCTURA Y SERVICIOS", font=fuente(30, True),
           fill=AZUL_OSCURO)

    # ---------- Columna izquierda: el sitio ----------
    d.rounded_rectangle([50, 90, 760, 700], radius=18, fill=GRIS_FONDO,
                        outline=BORDE, width=3)
    d.text((405, 125), "Sitio estático (una sola página)", font=fuente(24, True),
           fill=GRIS_TEXTO, anchor="mm")

    caja(d, 90, 160, 640, 80, "index.html",
         "HTML5 semántico · metadatos OpenGraph · 1 h1")
    caja(d, 90, 260, 640, 80, "css/styles.css",
         "tokens :root · CSS Grid (layout) · Flexbox · Bootstrap 5.3.9")
    caja(d, 90, 360, 310, 80, "js/main.js", "formulario y validación")
    caja(d, 420, 360, 310, 80, "js/grafico.js", "canvas con rAF")
    caja(d, 90, 460, 640, 80, "assets/ (recursos propios)",
         "hero.svg · intro.mp4 / intro.webm · intro.es.vtt · póster WebP")

    d.text((405, 590), "HTML + CSS + JS nativo, sin paso de compilación",
           font=fuente(22), fill=GRIS_TEXTO, anchor="mm")
    d.text((405, 630), "Bootstrap y la tipografía llegan por CDN (con SRI)",
           font=fuente(22), fill=GRIS_TEXTO, anchor="mm")

    # ---------- Columna derecha: infraestructura ----------
    d.rounded_rectangle([820, 90, 1450, 700], radius=18, fill=GRIS_FONDO,
                        outline=BORDE, width=3)

    caja(d, 860, 160, 550, 90, "Vercel (hosting estático)",
         "index.html en la raíz · HTTPS · caché con vercel.json",
         relleno=BLANCO, borde=AZUL, tam_sub=18)
    caja(d, 860, 290, 550, 90, "CDN jsDelivr",
         "bootstrap.min.css + bundle JS, con integrity (SRI)",
         relleno=BLANCO, borde=AZUL, tam_sub=18)
    caja(d, 860, 420, 550, 90, "Google Fonts",
         "Inter 400/600/700 con preconnect + display=swap",
         relleno=BLANCO, borde=AZUL, tam_sub=18)
    caja(d, 860, 550, 550, 90, "Sin backend ni base de datos",
         "el formulario solo valida en el navegador", relleno=BLANCO,
         borde=NARANJA, color=GRIS_TEXTO, tam_sub=18)

    # ---------- Flechas entre columnas ----------
    flecha(d, 765, 300, 855, 300)
    d.text((810, 265), "HTTPS", font=fuente(20, True), fill=AZUL, anchor="mm")
    flecha(d, 855, 465, 765, 465, color=GRIS_TEXTO)
    d.text((810, 430), "recursos", font=fuente(20), fill=GRIS_TEXTO, anchor="mm")

    # ---------- Franja inferior: flujo de publicación ----------
    d.rounded_rectangle([50, 740, 1450, 860], radius=18, fill=AZUL_OSCURO,
                        outline=AZUL_OSCURO, width=2)
    p1 = (250, 800)
    p2 = (750, 800)
    p3 = (1250, 800)
    for x, t1, t2 in [(p1[0], "Repositorio", "GitHub / GitLab (código fuente)"),
                      (p2[0], "Despliegue", "git push → publicación automática"),
                      (p3[0], "Demo pública", "https://TU-PROYECTO.vercel.app")]:
        d.rounded_rectangle([x - 190, 765, x + 190, 835], radius=12,
                            fill=BLANCO, outline=AZUL, width=3)
        d.text((x, 788), t1, font=fuente(24, True), fill=AZUL_OSCURO, anchor="mm")
        d.text((x, 818), t2, font=fuente(18), fill=GRIS_TEXTO, anchor="mm")
    flecha(d, p1[0] + 195, 800, p2[0] - 195, 800, color=BLANCO)
    flecha(d, p2[0] + 195, 800, p3[0] - 195, 800, color=BLANCO)

    salida = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           "docs", "informe")
    os.makedirs(salida, exist_ok=True)
    ruta = os.path.join(salida, "diagrama-arquitectura.png")
    img.save(ruta)
    print("Listo:", ruta)


if __name__ == "__main__":
    main()
