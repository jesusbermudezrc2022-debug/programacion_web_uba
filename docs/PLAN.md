# Fase 0 — Plan de trabajo (sin código)

**Proyecto:** Portal educativo "Introducción a la analítica de datos"
**Materia:** Programación WEB, Universidad Bicentenaria de Aragua (UBA) — trabajo práctico de 100 puntos
**Fecha:** 2026-02-24

---

## 1. Justificación del caso de estudio

Un portal para principiantes con 4 módulos es un caso real de ingeniería y negocio
porque casi todas las empresas (marketing, salud, logística, finanzas) necesitan que
sus equipos no técnicos sepan **definir un dato, elegir el gráfico correcto, leer un
indicador (KPI) y comunicar resultados**: es el tipo de capacitación interna
(*upskilling*) que se construye como producto web cuando la plantilla crece. Además,
el trabajo diario de un analista es, en gran parte, elegir bien el dato y explicarlo
claramente, no escribir modelos complejos; ese es exactamente el contenido que este
sitio enseña.

---

## 2. Justificación de Bootstrap (una línea)

Se usa **Bootstrap 5.3+** (CSS + bundle JS por CDN con SRI) porque aporta la rejilla
de 12 columnas, el navbar accesible y la validación de formularios ya probados en
navegadores y lectores de pantalla, lo que reduce código propio sin introducir
frameworks JS ni pasos de compilación.

---

## 3. Tareas por fase y criterio de "terminado"

### Fase 1 — Arquitectura HTML5 semántica (25 pts)

| # | Tarea | Terminado cuando |
|---|-------|------------------|
| 1 | Esqueleto: `<!DOCTYPE html>`, `lang="es"`, charset UTF-8, viewport, `title` y `description` | Validador W3C HTML5 sin errores |
| 2 | OpenGraph: `og:title`, `og:description`, `og:type`, `og:image` (1200×630, URL absoluta) y `og:url` | Las 5 etiquetas presentes; `og:image` y `og:url` con URL absoluta; `og:url` con marcador hasta el despliegue |
| 3 | Tipografías: `preconnect` + `display=swap` | La fuente no bloquea el primer pintado |
| 4 | Landmarks: `header`, `nav`, `main`, `article`, `section`, `aside`, `footer` | Cada landmark aparece una vez; `nav` etiquetado con `aria-label` |
| 5 | Un solo `h1` y jerarquía sin saltos (h1 → h2 → h3) | Herramienta de revisión: 1 `h1`, ningún salto de nivel |
| 6 | Enlace "Saltar al contenido" | Con la tecla Tab aparece primero y lleva al `main` |
| 7 | Accesibilidad inicial: `alt` descriptivo, `aria-label` en botones con icono | Revisión con axe o lector de pantalla: 0 avisos críticos |

### Fase 2 — CSS3 y Bootstrap (25 pts)

| # | Tarea | Terminado cuando |
|---|-------|------------------|
| 1 | Tokens en `:root` (`--primary-color`, `--accent`, `--spacing-unit`, `--font-main`, superficie, texto, foco) + reasignación de `--bs-*` | Un solo lugar cambia la identidad visual |
| 2 | CSS Grid para el layout global; Flexbox para alineación interna | DevTools muestra las dos técnicas usadas donde corresponde |
| 3 | Rejilla de 12 columnas mobile-first (`.col-12`, `.col-md-6`, `.col-lg-4`) | Correcto a 360 px, 768 px y 1280 px |
| 4 | Navbar con menú hamburguesa (bundle de Bootstrap, sin jQuery) y `aria-controls`, `aria-expanded`, `aria-label` | Abre y cierra con teclado; el lector anuncia el estado |
| 5 | Tarjetas con bordes suaves, sombra y transiciones en `hover` y `focus-within`; respeto a `prefers-reduced-motion` | Con "reducir movimiento" activado no hay transiciones |
| 6 | Sin CSS sin usar | Cobertura (Coverage de DevTools) de `styles.css` ≈ 100 % |

### Fase 3 — Interactividad y multimedia (25 pts)

| # | Tarea | Terminado cuando |
|---|-------|------------------|
| 1 | Formulario: `required`, `type="email"`, `pattern`, `minlength`/`maxlength`, `.was-validated`, `.is-valid`/`.is-invalid`, `<datalist>`, errores con `aria-describedby`, éxito con `aria-live` | Los errores se anuncian; el éxito se anuncia; no se envía ni guarda nada real |
| 2 | Audio/video: controles nativos, 2 `<source>` (mp4/webm), `<track>` .vtt en español, `poster`, `preload="metadata"` y transcripción en texto | Los subtítulos en español se ven; la transcripción es legible sin reproducir |
| 3 | Recursos multimedia libres registrados en `CREDITOS.md` | Cada archivo tiene autor, licencia y enlace (o marcador claro si falta) |
| 4 | `<canvas>`: gráfico de barras animado con `requestAnimationFrame`, 60 FPS, `devicePixelRatio`, redimensionado, botón de pausa y `prefers-reduced-motion` | ~60 FPS medidos, se pausa, respeta la preferencia de movimiento |
| 5 | Alternativa accesible del canvas: `aria-label` + tabla de datos equivalente | La tabla contiene exactamente los mismos datos que el gráfico |

### Fase 4 — Accesibilidad, rendimiento y evidencias (25 pts)

| # | Tarea | Terminado cuando |
|---|-------|------------------|
| 1 | WCAG 2.2 AA: contraste (4.5:1 texto, 3:1 componentes), teclado completo, foco visible y no tapado, objetivos táctiles ≥ 24×24 px, etiquetas asociadas | axe sin errores; Lighthouse Accesibilidad = 100 |
| 2 | Rendimiento: imágenes AVIF/WebP con `width`/`height`, `loading="lazy"` fuera de pantalla, scripts con `defer`, sin CSS/JS sin usar | Lighthouse Rendimiento ≥ 90 |
| 3 | Core Web Vitals: LCP, CLS e INP | LCP < 2.5 s, CLS < 0.1, INP < 200 ms (valores del informe) |
| 4 | Auditoría Lighthouse móvil y escritorio | Accesibilidad 100; Mejores prácticas y SEO ≥ 95; Rendimiento ≥ 90 |
| 5 | Evidencias en `/docs`: `DECISIONES.md`, lista de capturas pendientes, fragmentos de código destacados | Archivos listos para redactar el informe (sin redactarlo) |

---

## 4. Estructura de carpetas

```
.
├── index.html              # única página del sitio
├── vercel.json             # solo si aporta: cabeceras de caché para /assets
├── README.md               # cómo ejecutar y cómo desplegar en Vercel
├── CREDITOS.md             # autor, licencia y enlace de cada recurso
├── css/
│   └── styles.css          # tokens, layout Grid, componentes propios
├── js/
│   ├── main.js             # navbar, formulario y validación
│   └── grafico.js          # canvas: barras animadas con rAF
├── assets/
│   ├── img/                # hero, poster y og-1200x630
│   ├── video/              # intro.mp4, intro.webm, intro.es.vtt
│   └── fonts/              # solo si elegimos autoalojar la tipografía
└── docs/
    ├── PLAN.md             # este archivo (Fase 0)
    ├── DECISIONES.md       # qué se decidió y por qué (Fase 4)
    └── capturas/           # capturas móvil y escritorio (Fase 4)
```

---

## 5. Paleta y tipografías

### Paleta (todas las variables se declaran en `:root`)

| Token | Valor | Uso y contraste |
|-------|-------|-----------------|
| `--primary-color` | `#1D4ED8` (azul) | botones, enlaces, títulos de tarjeta; texto blanco encima ≈ **6.7:1** ✓ |
| `--accent` | `#EA580C` (naranja) | solo componentes/decoración (bordes, barras del gráfico): **3.56:1** ✓ (no usar como texto) |
| `--primary-dark` | `#1A44BE` | hover y estado activo de los enlaces y botones |
| `--link-on-dark` | `#BFDBFE` | enlaces sobre el pie de página oscuro (el azul principal no se ve ahí) |
| `--surface` | `#FFFFFF` | fondo principal |
| `--surface-alt` | `#F8FAFC` | bandas alternas (módulos, formulario) |
| `--text-main` | `#0F172A` | texto de cuerpo: **≈17:1** ✓ |
| `--text-muted` | `#475569` | texto secundario: **≈7.4:1** ✓ |
| `--focus` | `#7C3AED` | anillo de foco de 3 px con 2 px de separación: **5.7:1** ✓ |
| `--spacing-unit` | `0.5rem` (8 px) | base de la escala de espaciado: 8 / 16 / 24 / 32 / 48 |

Los valores se reasignan en `--bs-primary`, `--bs-body-color`, `--bs-body-bg`,
`--bs-border-radius`, etc., para que Bootstrap use esta misma identidad.

### Tipografías

- **Fuente principal:** Inter (licencia SIL OFL, de Google Fonts), pesos **400, 600, 700**.
- Carga con `<link rel="preconnect">` + `&display=swap` (no bloquea el primer pintado).
  *Alternativa:* autoalojar el `.woff2` (subconjunto latino) en `/assets/fonts` para no
  depender de un tercero.
- **Escala tipográfica:** base 16 px, razón 1.25 → 16 / 20 / 25 / 31 / 39 px
  (body / h4 / h3 / h2 / h1).
- **Interlineado:** 1.6 en párrafos; títulos 1.2.

---

## 6. Mapa semántico de la página

### Jerarquía de encabezados (sin saltos)

```
h1  Introducción a la analítica de datos          ← en el <header>, único h1
├── h2  ¿Por qué aprender a leer datos?            ← sección de inicio
├── h2  Módulos de aprendizaje                     ← sección de módulos
│   ├── h3  Módulo 1: Qué es un dato               ← article (tarjeta)
│   ├── h3  Módulo 2: Tipos de gráficos
│   ├── h3  Módulo 3: Cómo leer un indicador (KPI)
│   └── h3  Módulo 4: Buenas prácticas al presentar datos
├── h2  Mira y escucha                            ← sección multimedia
│   └── h3  Transcripción
├── h2  Practica con un gráfico de barras          ← sección del canvas
│   └── h3  Datos del gráfico (tabla equivalente)
├── h2  Escríbenos                                 ← sección del formulario
└── h2  Glosario y recursos                        ← el <aside>, fuera de main
```

### Landmarks

```
body
├── a.skip-link            "Saltar al contenido" → #contenido (aparece con Tab)
├── <header>  [banner]
│   ├── h1 + bajada (≤120 palabras)
├── <nav aria-label="Navegación principal">      (colapsable en móvil)
│   └── ul → Inicio · Módulos · Multimedia · Práctica · Contacto
├── <main id="contenido" tabindex="-1">
│   ├── <section aria-labelledby="inicio-t">     h2 + párrafo de entrada
│   ├── <section aria-labelledby="modulos-t">    h2 + 4 × <article> (tarjetas)
│   ├── <section aria-labelledby="media-t">      h2 + <video> + transcripción
│   ├── <section aria-labelledby="practica-t">   h2 + <canvas> + botón + <table>
│   └── <section aria-labelledby="contacto-t">   h2 + <form>
├── <aside>  [complementary]                    glosario (columna derecha en desktop)
└── <footer> [contentinfo]                      créditos y enlaces
```

**Diseño de rejilla (CSS Grid en `body`):**

```
Móvil (<992 px):              Escritorio (≥992 px):
┌──────────────┐              ┌──────────┬─────────┐
│ header       │              │ header   │         │
├──────────────┤              ├──────────┤         │
│ nav          │              │ nav      │         │
├──────────────┤              ├──────────┼─────────┤
│ main         │              │ main     │ aside   │
├──────────────┤              ├──────────┴─────────┤
│ aside        │              │ footer             │
├──────────────┤              └────────────────────┘
│ footer       │
└──────────────┘
```

Cada `<div>` debe tener un motivo claro: **solo contenedor de layout** (por ejemplo,
`<div class="layout">` para las áreas de la rejilla o `<div class="card-body">` de
Bootstrap). Nada de `<div>` semánticos.

---

## 7. Despliegue en Vercel (resumen; el detalle queda en README.md)

1. Crear un repositorio **público** en GitHub y subir el código
   (`git init` → `git add .` → `git commit` → `git push`).
2. En vercel.com: **Add New → Project → Import** del repositorio.
3. Framework Preset: **Other**; Build Command y Output Directory: vacíos (es estático).
4. **Deploy** → copiar la URL (`*.vercel.app`).
5. Completar `og:url` en `index.html` con esa URL absoluta.
6. `vercel.json` solo si aporta algo: propongo cabeceras de caché
   (`Cache-Control: public, max-age=31536000, immutable`) para `/assets`.

---

## 8. Supuestos

1. El sitio es **una sola página** (`index.html`) con anclas internas; no hay backend.
2. El formulario **simula** el envío: no se envía ni guarda ningún dato real.
3. Bootstrap se usa por **CDN (jsDelivr) con SRI** (decidido en la sección 9); si
   prefieres copia local, solo cambia la etiqueta `<link>`/`<script>`.
4. Contenido en español neutro, frases cortas, cada término técnico definido la
   primera vez que aparece; explicación de cada módulo ≤ 120 palabras + un ejemplo.
5. Los recursos multimedia serán propios o de licencia libre (CC0/CC-BY); si no
   puedo generar o verificar alguno, dejo un **marcador claro** en el código y en
   `CREDITOS.md` y te digo qué recurso conseguir.

---

## 9. Decisiones tomadas (Fase 0)

| # | Pregunta | Decisión |
|---|----------|----------|
| 1 | Git | **No se instala** en esta máquina: se trabaja sin commits. Los mensajes de commit de la sección 10 quedan documentados por si se versiona después. |
| 2 | Caso de estudio | **Confirmado:** portal "Introducción a la analítica de datos" con los 4 módulos del enunciado. |
| 3 | Tipografía | **Google Fonts con `preconnect` + `display=swap`** (Inter 400/600/700). |
| 4 | Bootstrap | **CDN (jsDelivr) con SRI** + `crossorigin`. |
| 5 | Rejilla de tarjetas | **`.col-lg-4`** como pide el enunciado (4 tarjetas → 3+1 en desktop). |
| 6 | Paleta | Azul `#1D4ED8` + naranja `#EA580C` (ver sección 5); se puede cambiar antes de la Fase 2. |

## 10. Registro de trabajo (un mensaje de commit por fase)

| Fase | Commit (mensaje propuesto) |
|------|----------------------------|
| 0 | `docs: plan de trabajo de la Fase 0 (estructura, paleta y mapa semántico)` |
| 1 | `feat: arquitectura HTML5 semántica con metadatos y accesibilidad inicial` |
| 2 | `feat: layout CSS Grid con tokens, Bootstrap y navbar accesible` |
| 3 | `feat: formulario validado, multimedia con subtítulos y gráfico en canvas` |
| 4 | `docs: evidencias, decisiones y ajustes finales de accesibilidad y rendimiento` |

---

## 11. Estado final (2026-12-02)

| Fase | Estado | Resultado |
|------|--------|-----------|
| 0 — Plan | ✅ completada | `docs/PLAN.md` con criterios por fase |
| 1 — HTML5 semántico | ✅ completada | 1 `h1`, landmarks, 11 anclas sin roturas, OpenGraph completo |
| 2 — CSS3 + Bootstrap | ✅ completada | tokens + Grid + Flexbox, rejilla 3+1, navbar accesible |
| 3 — Interactividad/multimedia | ✅ completada | formulario validado, video propio con subtítulos, canvas a 60 FPS |
| 4 — Accesibilidad/rendimiento/evidencias | ✅ completada | axe 0 violaciones, Lighthouse 100/100/100, 9 capturas, informe |

**Entregables del informe (baremo):** `docs/INFORME.docx` + `docs/INFORME.pdf`
(22 páginas, portada institucional UBA, introducción, desarrollo por fases con
figuras y cuadros, conclusiones, referencias en normas UBA y declaración de
originalidad). Se regenera con `python scripts/completar_indice.py`.

**Ajustes posteriores pedidos por la persona usuaria:** institución cambiada a
la Universidad Bicentenaria de Aragua, español neutro (sin voseo) y crédito
“Jesús Bermúdez” en el pie del sitio.

**Pendientes declarados:**

1. Completar `og:url`/`og:image` con la URL real tras desplegar en Vercel.
2. Completar en el informe: cédula, decanato/escuela, fecha de entrega y enlace
   del repositorio o demo (marcadores `[COMPLETAR]`).
3. Insertar dos evidencias marcadas en el informe: captura del informe
   Lighthouse (Chrome DevTools) y captura del anillo de foco visible.
4. Re-medir LCP/FCP en un equipo convencional (limitación del entorno
   descrita en `docs/DECISIONES.md`).
