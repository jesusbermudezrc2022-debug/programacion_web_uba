# Créditos

Registro de todo lo que no es código propio: librerías, fuentes, imágenes y
multimedia. Si un recurso no tiene licencia clara, no se usa.

## Librerías

| Recurso | Autor | Licencia | Enlace | Uso |
|---------|-------|----------|--------|-----|
| Bootstrap 5.3.9 (CSS y bundle JS) | Bootstrap Team | MIT | https://getbootstrap.com/docs/5.3/getting-started/download/ | Rejilla, navbar, tarjetas y validación de formularios; cargado por CDN con **SRI** (huella verificada) |

## Tipografías

| Recurso | Autor | Licencia | Enlace | Uso |
|---------|-------|----------|--------|-----|
| Inter (400, 600, 700) | Rasmus Andersson | SIL Open Font License 1.1 | https://fonts.google.com/specimen/Inter | Tipografía principal del sitio, cargada desde Google Fonts con `display=swap` |

## Imágenes

| Recurso | Autor | Licencia | Enlace | Uso |
|---------|-------|----------|--------|-----|
| `assets/img/hero.svg` | Propia | — | — | Ilustración de portada, creada para este trabajo |
| `assets/img/poster-video.webp` | Propia | — | — | Portada (poster) del video, extraída del propio video (WebP, 20 KB) |
| `assets/img/og-1200x630.png` | Propia | — | — | Imagen para compartir en redes (Open Graph), generada por `scripts/generar_og.py` |

## Material institucional (solo en el informe, no en el sitio)

| Recurso | Autor | Licencia | Enlace | Uso |
|---------|-------|----------|--------|-----|
| `docs/informe/logo-uba.png` (476×159, fondo transparente) | Universidad Bicentenaria de Aragua | Uso institucional (marca de la universidad) | https://uba.edu.ve/ | Logo oficial en la portada de `docs/INFORME.docx` |
| `docs/informe/diagrama-arquitectura.png` | Propia | — | — | Diagrama de arquitectura del informe, generado por `scripts/generar_diagrama.py` |

## Multimedia (audio, video, subtítulos)

| Recurso | Autor | Licencia | Enlace | Uso |
|---------|-------|----------|--------|-----|
| `assets/video/intro.mp4` (H.264, 1280×720, 13 s) | Propia | CC0 / contenido propio del trabajo | — | Video de presentación de los 4 módulos |
| `assets/video/intro.webm` (VP8, 1280×720, 13 s) | Propia | CC0 / contenido propio del trabajo | — | Segunda `<source>`, para navegadores sin H.264 |
| `assets/video/intro.es.vtt` | Propia | — | — | Subtítulos en español del video |

**Cómo se hizo el video:** no se usó material de terceros. Se dibujó cuadro por
cuadro con Python y Pillow y se codificó con FFmpeg; el generador queda en
`scripts/generar_video.py` para que se pueda repetir.

## Herramientas de generación (no se cargan en el sitio)

| Herramienta | Licencia | Uso |
|-------------|----------|-----|
| Python 3.12 + Pillow | MIT-CMU | dibujar los cuadros del video y la imagen Open Graph |
| imageio-ffmpeg (incluye FFmpeg) | LGPL-2.1 / GPL-2.0 | codificar mp4 (libx264) y webm (libvpx) |

## Pendiente

*Ninguno.* Todos los recursos del sitio están registrados arriba con autor y
licencia. Tras el despliegue en Vercel queda un único ajuste declarado en
`docs/DECISIONES.md`: completar la URL absoluta de `og:url`/`og:image` con el
dominio real.
