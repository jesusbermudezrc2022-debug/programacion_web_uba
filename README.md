# Introducción a la analítica de datos

Sitio estático de una sola página para la materia **Programación WEB** de la
**Universidad Bicentenaria de Aragua (UBA)**.
Cuatro módulos cortos, un video con subtítulos, un gráfico animado en `<canvas>`
y un formulario con validación accesible.

No hay frameworks JavaScript ni pasos de compilación: se sube el código tal cual.

---

## Estructura

```
.
├── index.html              # única página del sitio
├── vercel.json             # cabeceras de caché para Vercel
├── README.md               # este archivo
├── CREDITOS.md             # autor, licencia y enlace de cada recurso
├── css/
│   └── styles.css          # tokens, layout con Grid y componentes propios
├── js/
│   ├── main.js             # formulario y validación
│   └── grafico.js          # canvas: barras animadas con requestAnimationFrame
├── assets/
│   ├── img/                # hero.svg, poster-video.webp, og-1200x630.png
│   └── video/              # intro.mp4, intro.webm, intro.es.vtt
├── scripts/                # generadores de recursos propios (Python)
│   ├── generar_video.py
│   ├── generar_og.py
│   └── leer_trace.py
└── docs/
    ├── PLAN.md             # plan de trabajo (Fase 0) y estado final
    ├── INFORME.docx/.pdf   # informe técnico (normas UBA), se regenera con
    │                       #   python scripts/completar_indice.py
    ├── DECISIONES.md       # qué se decidió, por qué y resultados medidos
    ├── FRAGMENTOS.md       # fragmentos de código destacados
    └── capturas/           # 9 evidencias (índice en INDICE.md)
```

---

## Cómo ejecutarlo en local

No hace falta instalar nada: solo un servidor de archivos estáticos.

```powershell
# Opción 1: Python (incluido en muchas máquinas)
python -m http.server 8000

# Opción 2: si usas VS Code, extensión "Live Server" → Open with Live Server
```

Después abrí <http://127.0.0.1:8000/index.html> en el navegador.

> Importante: abrí el sitio **por el servidor** (`http://...`) y no con
> `file:///...`, porque los subtítulos del video (`<track>`) y el formato CORS de
> las fuentes no funcionan con archivos abiertos directamente.

---

## Cómo desplegar en Vercel

1. **Subir el código a un repositorio público de GitHub**
   ```powershell
   git init
   git add .
   git commit -m "feat: portal educativo de analítica de datos"
   git remote add origin https://github.com/USUARIO/REPO.git
   git push -u origin main
   ```
   *(En esta máquina no está Git instalado, por eso el proyecto se trabajó sin
   commits; este paso es solo para quien vaya a publicarlo.)*

2. En <https://vercel.com>: **Add New → Project → Import** del repositorio.

3. Configuración:
   - **Framework Preset:** Other
   - **Build Command:** *(vacío)*
   - **Output Directory:** *(vacío, por defecto es la raíz)*
   - **Node Version:** no aplica (no hay `package.json`)

4. **Deploy.** Al terminar, Vercel muestra la URL tipo
   `https://tu-proyecto.vercel.app`.

5. **Completar la URL real en `index.html`** (único ajuste post-despliegue):
   ```html
   <!-- reemplazar TU-PROYECTO por el nombre real -->
   <meta property="og:image" content="https://TU-PROYECTO.vercel.app/assets/img/og-1200x630.png">
   <meta property="og:url"   content="https://TU-PROYECTO.vercel.app/">
   ```
   Las dos etiquetas están marcadas con `<!-- TODO Fase 4 ... -->` en el `<head>`.

6. *(Opcional)* Dar de alta un dominio propio en **Settings → Domains**.

### Notas sobre `vercel.json`

Solo agrega cabeceras de caché: los archivos de `assets/` (que no cambian seguido)
se guardan en caché un año, y `index.html` se revalida siempre para que los
cambios se vean de inmediato. El sitio funciona igual sin él.

---

## Auditorías rápidas

| Qué | Cómo |
|-----|------|
| HTML válido | <https://validator.w3.org/> pegando la URL o subiendo `index.html` |
| Accesibilidad | axe DevTools (extensión) o Lighthouse → Accesibilidad |
| Rendimiento | Lighthouse → Rendimiento (ver `docs/DECISIONES.md` sobre la medición de LCP) |
| Recursos y licencias | `CREDITOS.md` |

---

## Accesibilidad implementada

- Enlace "Saltar al contenido" como primer elemento enfocable.
- Un solo `h1` y jerarquía de encabezados sin saltos.
- Foco visible (anillo morado de 3 px con 2 px de separación).
- Objetivos táctiles ≥ 24×24 px.
- Vídeo con subtítulos en español **y** transcripción en texto.
- Gráfico con `aria-label`, descripción ligada a una **tabla equivalente**
  con los mismos datos.
- Formulario con mensajes asociados (`aria-describedby`), estado `aria-invalid`,
  foco al primer campo inválido y resultado anunciado con `aria-live`.
- Respeta `prefers-reduced-motion`: sin animaciones ni transiciones.
- Contraste mínimo AA en todos los textos (ver tabla en `docs/DECISIONES.md`).

---

## Licencia del contenido

El código y los recursos propios (ilustración, video, subtítulos, imagen de
compartir) son de este trabajo. Las librerías de terceros conservan sus licencias
originales, registradas en `CREDITOS.md`.
