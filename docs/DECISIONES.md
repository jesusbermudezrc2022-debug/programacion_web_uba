# Decisiones de diseño y desarrollo

Documento de apoyo para redactar el informe. No es el informe: es el registro de
qué se decidió, por qué y con qué resultado medido.

---

## 1. Decisiones técnicas

| # | Tema | Decisión | Por qué |
|---|------|----------|---------|
| 1 | Caso de estudio | Portal de una sola página: "Introducción a la analítica de datos" con 4 módulos | Es el ejercicio pedido y encaja en una página estática sin backend |
| 2 | Stack | HTML5 + CSS3 + JS nativo; Bootstrap 5.3.9 (CSS + bundle JS) por CDN con SRI | La consigna pide Bootstrap; el CDN con SRI evita copias locales sin compilar nada |
| 3 | Build | **No hay paso de compilación**: todo se sube tal cual | Requisito; además simplifica el despliegue en Vercel |
| 4 | Git | **Sin commits**: Git no está instalado en la máquina y se decidió no instalarlo | Confirmado con la persona usuaria. Los mensajes de commit quedan escritos en `docs/PLAN.md` (sección 10) por si se versiona después |
| 5 | Tipografía | Inter (400/600/700) desde Google Fonts con `preconnect` y `display=swap` | Licencia libre (SIL OFL) y `display=swap` evita texto invisible mientras carga |
| 6 | Paleta | Azul `#1D4ED8` (primario), naranja `#EA580C` (acento, solo decoración), gris `#0F172A`/`#475569` (texto), morado `#7C3AED` (foco) | Contrastos calculados: texto 17.4:1, secundario 7.4:1, enlace sobre oscuro 11.6:1, foco 5.7:1 — todos sobre el mínimo AA (4.5:1 y 3:1) |
| 7 | Layout | CSS Grid en `body` (áreas header/nav/main/aside/footer) + Flexbox para alineación interna; rejilla de 12 columnas de Bootstrap para las tarjetas | Grid resuelve el "marco" de la página en dos líneas; Flexbox, alineaciones puntuales; la rejilla de Bootstrap, las 4 tarjetas en 3+1 (`.col-lg-4`) |
| 8 | Video | **Recurso propio**: generado con Python + Pillow y codificado con FFmpeg (guion en `scripts/generar_video.py`) | Evita problemas de licencia y permite subtítulos exactos en español |
| 9 | Formulario | Sin backend: `checkValidity()` del navegador + clases de Bootstrap; el "éxito" es una simulación con `aria-live` | No hay servidor; el objetivo del ítem es practicar validación |
| 10 | `vercel.json` | Se incluye solo con cabeceras de caché para `/assets` (ver archivo) | Único aportes real: los archivos con hash de nombre no hace falta revalidarlos. El sitio es estático y `index.html` en la raíz ya funciona sin configuración |
| 11 | Imágenes | `hero.svg` (propia), póster del video en WebP (20 KB vs 59 KB del JPEG) y `og-1200x630.png` generado con Pillow | Peso menor con misma calidad; todas propias |

## 2. Resultados de auditoría (medidos el 2026-02-25)

### Accesibilidad

| Herramienta | Resultado |
|-------------|-----------|
| **axe-core 4.10** (WCAG 2.0/2.1/2.2 A + AA) | **0 violaciones**, 32 reglas aprobadas (la cifra medida varía entre 30 y 32 según el recorrido de la página; la captura `10-auditoria-axe.png` registra 32). Dos casos "incompletos" revisados a mano: contraste del `<textarea>` = **17.85:1** (mínimo 4.5:1) y subtítulos del `<video>` = pista `es` activa con **5 cues** |
| **Lighthouse — Accesibilidad** | **100/100**, 0 fallos |
| Recorrido de teclado (Tab) | 17 elementos alcanzables en orden lógico, **todos con foco visible** (anillo morado 3 px). El skip-link es el primero y enfoca `main#contenido` |
| Objetivos táctiles (WCAG 2.5.8) | Corregido en Fase 4: los enlaces del pie medían 20 px; con `display:inline-block` + `padding:8px 0` pasan a **26 px**. Hoy: **0 elementos menores de 24×24 px** |
| Jerarquía | 1 `h1`, 6 `h2`, 6 `h3`, sin saltos de nivel |
| Estructura | Landmarks `header/nav/main/aside/footer` etiquetados; 0 `<div>` sin motivo (26 en total, todos de layout o componentes de Bootstrap) |

### Rendimiento

| Métrica | Valor | Referencia |
|---------|-------|------------|
| Peso de la página | **159 KB** en total, 11 recursos | — |
| TTFB (Time to First Byte) | **26 ms** | < 800 ms |
| DOMContentLoaded | **259 ms** | — |
| Load | **271 ms** | — |
| CLS (Cumulative Layout Shift) | **0** | < 0.1 ✓ |
| INP (tiempo de interacción, medido con cronómetro en los 3 handlers) | clic botón ≤ **0 ms**, envío de formulario ≤ **8.6 ms**, menú ≤ **5.3 ms** | < 200 ms ✓ |
| CSS sin usar | **0 reglas** (51/51 usadas) | — |
| JS sin usar | **0 funciones** (8/8 referenciadas) | — |
| Scripts | Los 3 con `defer` | — |
| Imágenes | `width`/`height` en todas (sin CLS); póster en **WebP** | — |

> **LCP / FCP — limitación del entorno de medición:** en este navegador el ciclo de
> carga **no compone frames** (una traza de Chromium registró **0 eventos de
> pintado**, `FCP`/`LCP` sin registrar), por lo que las etiquetas `paint` y
> `largest-contentful-paint` no se emiten. Se intentó: API de Rendimiento con
> `PerformanceObserver` (buffered), `performance.getEntriesByType('paint')` y una
> traza de Chromium — las tres devuelven vacío. Se documenta en lugar de inventar
> un número. El criterio "LCP < 2.5 s" debe re-verificarse con **Lighthouse de
> Chrome DevTools** en una máquina normal antes de entregar (pasos en el informe).

### Lighthouse (desktop, ejecutado desde la herramienta del entorno)

| Categoría | Score | Auditorías con score < 100 |
|-----------|-------|----------------------------|
| Accesibilidad | **100** | 0 |
| Mejores prácticas | **100** | 0 |
| SEO | **100** | 0 |
| *Rendimiento* | *no disponible* | La versión de Lighthouse del entorno solo corre `accessibility`, `best-practices` y `seo` (configuración `onlyCategories`). No hay Node/Chrome CLI en la máquina para correrla por fuera (ver limitación de LCP arriba) |

### Multimedia

| Comprobación | Resultado |
|--------------|-----------|
| `<video>` | 2 `<source>` (mp4 H.264 + webm VP8), `poster` WebP, `preload="metadata"`, controles nativos |
| Reproducción | Reproduce de 0 a 13 s (duración real 13 s) |
| Subtítulos | `<track>` `.vtt` en español, 5 cues, `mode="showing"` |
| Transcripción | 5 líneas con marca de tiempo, legible sin reproducir |
| Canvas | 60 FPS medidos; dibujo distinto entre muestras (4 de 7); pausa congela el dibujo; redibujo con `ResizeObserver` (699 → 330 → 699 px); con movimiento reducido: quieto y botón deshabilitado |
| Formulario | Vacío → 4 campos inválidos + foco al primero; correo inválido → su mensaje; "A" → corrige a válido en vivo; envío válido → aviso `aria-live` y reset |

---

## 3. Pendientes declarados

1. **`og:url` y `og:image`**: la imagen ya existe (`assets/img/og-1200x630.png`),
   pero las dos etiquetas llevan `https://TU-PROYECTO.vercel.app/...`. Se completan
   con la URL real **después** del despliegue (están marcadas con `TODO Fase 4` en
   `index.html`).
2. **LCP/FCP**: re-medicar con Lighthouse de Chrome DevTools en una máquina normal
   (limitación del entorno descrita arriba).
3. **Sin Git**: no hay commits; los mensajes propuestos están en `docs/PLAN.md`.

---

## 4. Fragmentos de código destacados

Ver `docs/FRAGMENTOS.md` (selección comentada de los puntos más relevantes del
trabajo: rejilla con Grid, tokens de color, validación accesible del canvas y del
formulario).
