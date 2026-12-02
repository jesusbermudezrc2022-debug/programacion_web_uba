"""Genera el video de presentación del portal.

El video es un recurso propio (lo dibujamos cuadro por cuadro con PIL), así que
no hay problemas de licencia. De aquí salen tres archivos:

  assets/video/intro.mp4    (H.264, el que usan casi todos los navegadores)
  assets/video/intro.webm   (VP8, alternativa para <source>)
  assets/img/poster-video.webp (imagen de portada del <video>, un cuadro del video)

Uso:  python scripts/generar_video.py
Requiere: pillow, numpy y imageio-ffmpeg (que trae un ffmpeg completo).
"""

import os
import shutil
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

import imageio_ffmpeg

# ---------------------------------------------------------------------------
# Datos del video
# ---------------------------------------------------------------------------
ANCHO, ALTO = 1280, 720          # tamaño del cuadro (HD)
FPS = 30                         # cuadros por segundo
DURACION = 13.0                  # segundos

# Colores de la identidad del sitio (los mismos que usa css/styles.css)
AZUL = "#1D4ED8"
NARANJA = "#EA580C"
TEXTO = "#0F172A"
GRIS = "#475569"
GRIS_CLARO = "#E2E8F0"
BLANCO = "#FFFFFF"

# Escenas: (inicio, fin, título, bajada)
ESCENAS = [
    (0.0, 3.0, "Introducción a la analítica de datos", "4 módulos cortos para empezar"),
    (3.0, 5.5, "1 · Qué es un dato", "Un dato es un hecho que se puede medir o registrar."),
    (5.5, 8.0, "2 · Tipos de gráficos", "Barras para comparar, líneas para ver cambios en el tiempo."),
    (8.0, 10.5, "3 · Cómo leer un indicador (KPI)", "Un indicador solo dice algo si lo comparas con una meta."),
    (10.5, 13.0, "4 · Buenas prácticas al presentar", "Título como conclusión y fuente siempre al pie."),
]

# Barras decorativas: crecen durante los primeros segundos
BARRAS = [80, 130, 190, 250]


def cargar_fuente(tamano, negrita=False):
    """Busca una fuente del sistema; si no está, usa la por defecto de PIL."""
    nombres = ["segoeuib.ttf", "arialbd.ttf"] if negrita else ["segoeui.ttf", "arial.ttf"]
    for nombre in nombres:
        ruta = os.path.join("C:", os.sep, "Windows", "Fonts", nombre)
        if os.path.exists(ruta):
            return ImageFont.truetype(ruta, tamano)
    return ImageFont.load_default()


FUENTE_TITULO = cargar_fuente(52, negrita=True)
FUENTE_BAJADA = cargar_fuente(30)
FUENTE_BANDA = cargar_fuente(30, negrita=True)
FUENTE_CHICA = cargar_fuente(20)


def centrar_texto(draw, texto, fuente, y, color, ancho_max=1120):
    """Dibuja el texto centrado. Si no entra en una línea, lo parte en dos."""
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

    y_actual = y
    for linea in lineas:
        x = (ANCHO - draw.textlength(linea, font=fuente)) / 2
        draw.text((x, y_actual), linea, font=fuente, fill=color)
        y_actual += int(fuente.size * 1.25)
    return y_actual


def dibujar_cuadro(t):
    """Devuelve un cuadro PIL (1280x720) para el instante t (en segundos)."""
    img = Image.new("RGB", (ANCHO, ALTO), BLANCO)
    draw = ImageDraw.Draw(img)

    # --- Banda superior con el nombre del sitio ---
    draw.rectangle([0, 0, ANCHO, 96], fill=AZUL)
    draw.text((60, 32), "Introducción a la analítica de datos", font=FUENTE_BANDA, fill=BLANCO)
    draw.rectangle([ANCHO - 84, 36, ANCHO - 60, 60], fill=NARANJA)

    # --- Escena actual (con fundido de entrada y salida) ---
    for inicio, fin, titulo, bajada in ESCENAS:
        if inicio <= t < fin:
            entrada = min(1.0, (t - inicio) / 0.35)         # aparece en 0.35 s
            salida = min(1.0, (fin - t) / 0.25)             # desaparece en 0.25 s
            alpha = int(255 * min(entrada, salida))
            capa = Image.new("RGBA", (ANCHO, ALTO), (0, 0, 0, 0))
            texto = ImageDraw.Draw(capa)
            centrar_texto(texto, titulo, FUENTE_TITULO, 230, (15, 23, 42, alpha))
            centrar_texto(texto, bajada, FUENTE_BAJADA, 320, (71, 85, 105, alpha))
            img = Image.alpha_composite(img.convert("RGBA"), capa).convert("RGB")
            draw = ImageDraw.Draw(img)
            break

    # --- Barras decorativas que crecen (como el gráfico de la página) ---
    crecimiento = min(1.0, t / 4.0)
    base_y = 650
    for i, altura in enumerate(BARRAS):
        h = int(altura * crecimiento)
        x = 90 + i * 90
        color = NARANJA if i == len(BARRAS) - 1 else AZUL
        draw.rectangle([x, base_y - h, x + 60, base_y], fill=color)

    # --- Barra de progreso en el pie del cuadro ---
    draw.rectangle([0, 700, ANCHO, 712], fill=GRIS_CLARO)
    draw.rectangle([0, 700, int(ANCHO * t / DURACION), 712], fill=NARANJA)
    draw.text((60, 660), "módulo 1  ·  módulo 2  ·  módulo 3  ·  módulo 4",
              font=FUENTE_CHICA, fill=GRIS)

    return img


def generar_frames(carpeta):
    """Dibuja todos los cuadros y los guarda como PNG numerados."""
    total = int(DURACION * FPS)
    for n in range(total):
        t = n / FPS
        dibujar_cuadro(t).save(os.path.join(carpeta, f"cuadro_{n:04d}.png"))
        if n % 60 == 0:
            print(f"  cuadro {n}/{total}")
    return total


def codificar(ffmpeg, carpeta, salida, codec):
    """Une los PNG en un video con los argumentos pedidos por cada códec."""
    cmd = [
        ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
        "-framerate", str(FPS), "-i", os.path.join(carpeta, "cuadro_%04d.png"),
    ]
    if codec == "mp4":        # H.264: compatible con todos los navegadores
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "23",
                "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an"]
    else:                      # VP8: alternativa para el segundo <source>
        cmd += ["-c:v", "libvpx", "-b:v", "1200k", "-crf", "32",
                "-deadline", "good", "-cpu-used", "2", "-pix_fmt", "yuv420p", "-an"]
    cmd.append(salida)
    subprocess.run(cmd, check=True)
    return os.path.getsize(salida)


def main():
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    video_dir = os.path.join(raiz, "assets", "video")
    img_dir = os.path.join(raiz, "assets", "img")
    os.makedirs(video_dir, exist_ok=True)
    os.makedirs(img_dir, exist_ok=True)

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    carpeta = tempfile.mkdtemp(prefix="frames_video_")
    try:
        print("Dibujando cuadros...")
        generar_frames(carpeta)

        # Portada: el cuadro del segundo 2 (el título ya está visible).
        # Se guarda en WebP: pesa ~20 KB frente a los ~60 KB del JPEG.
        dibujar_cuadro(2.0).save(os.path.join(img_dir, "poster-video.webp"), quality=85, method=6)

        print("Codificando mp4 (H.264)...")
        b1 = codificar(ffmpeg, carpeta, os.path.join(video_dir, "intro.mp4"), "mp4")
        print("Codificando webm (VP8)...")
        b2 = codificar(ffmpeg, carpeta, os.path.join(video_dir, "intro.webm"), "webm")

        print(f"Listo: intro.mp4 = {b1 // 1024} KB, intro.webm = {b2 // 1024} KB")
    finally:
        shutil.rmtree(carpeta, ignore_errors=True)


if __name__ == "__main__":
    main()
