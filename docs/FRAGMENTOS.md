# Fragmentos de código destacados

Selección de los puntos del trabajo que suelen pedirse en el informe. Todo el
código es original; cada fragmento indica el archivo de origen.

---

## 1. Tokens de identidad y traducción a Bootstrap
`css/styles.css` (sección 1)

```css
:root {
  --primary-color: #1D4ED8;     /* azul principal */
  --accent: #EA580C;            /* naranja de acento (no texto) */
  --text-main: #0F172A;         /* texto de cuerpo (contraste ≈17:1) */
  --focus: #7C3AED;             /* anillo de foco (5.7:1 sobre blanco) */
  --spacing-unit: 0.5rem;       /* 8 px: base de la escala de espaciado */

  /* Traducción a las variables que ya usa Bootstrap */
  --bs-body-bg: var(--surface);
  --bs-body-color: var(--text-main);
  --bs-link-color: var(--primary-color);
  --bs-focus-ring-color: rgba(124, 58, 237, 0.35);  /* foco morado */
}
```

**Por qué importa:** un solo lugar cambia la identidad visual; los componentes de
Bootstrap (botones, tarjetas, formularios) heredan la paleta sin sobreescribirlos
uno por uno.

---

## 2. Layout global con CSS Grid (mobile-first)
`css/styles.css` (sección 4)

```css
body {
  display: grid;
  grid-template-areas:
    "header"
    "nav"
    "main"
    "aside"
    "footer";
  min-height: 100vh;
}

@media (min-width: 992px) {
  body {
    grid-template-columns: minmax(0, 3fr) minmax(0, 1fr);
    grid-template-areas:
      "header header"
      "nav    nav"
      "main   aside"
      "footer footer";
  }
}
```

**Por qué importa:** en móvil las cinco zonas se apilan; desde 992 px el glosario
(`<aside>`) pasa a columna derecha. El cambio es solo de dos plantillas, sin
mover el HTML.

---

## 3. Rejilla de 12 columnas para las 4 tarjetas (3+1)
`index.html` (sección de módulos)

```html
<div class="row g-4">
  <div class="col-12 col-md-6 col-lg-4">
    <article class="card h-100"> … </article>
  </div>
  <!-- … 4 tarjetas … -->
</div>
```

**Por qué importa:** móvil = 1 tarjeta por fila, tablet = 2, escritorio = 3
(`.col-lg-4`), la cuarta queda abajo — el patrón pedido en el enunciado.

---

## 4. Enlace "Saltar al contenido" accesible
`index.html` + `css/styles.css` (sección 3)

```html
<a class="skip-link" href="#contenido">Saltar al contenido</a>
…
<main id="contenido" tabindex="-1">
```

```css
.skip-link {
  position: fixed;
  top: 0;
  transform: translateY(-250%);   /* fuera de pantalla… */
}
.skip-link:focus {
  transform: none;                /* …hasta que recibe el foco */
}
```

**Por qué importa:** con la tecla Tab es el primer elemento enfocable y lleva
directo al contenido, sin recorrer el menú. Verificado: aparece en `top: 0`.

---

## 5. Foco visible (anillo morado)
`css/styles.css` (sección 2)

```css
:focus-visible {
  outline: 3px solid var(--focus);
  outline-offset: 2px;
}
```

**Por qué importa:** WCAG 2.4.7 (foco visible) + 2.4.11 (foco no tapado, se suma
`outline-offset`). El morado da 5.7:1 de contraste contra el fondo claro y se
diferencia del azul de los enlaces.

---

## 6. Canvas: resolución de dispositivo + animación con rAF
`js/grafico.js`

```js
function ajustarTamano() {
  const rect = lienzo.getBoundingClientRect();
  const dpr = window.devicePixelRatio || 1;
  // En un celular con densidad 3, el canvas tendrá 3 veces más píxeles
  lienzo.width  = Math.round(rect.width  * dpr);
  lienzo.height = Math.round(rect.height * dpr);
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);  // luego trabajamos en píxeles CSS
  dibujar(ultimoProgreso);
}

function bucle(t) {
  if (pausado || !visible) { corriendo = false; return; }
  const transcurrido = (t - inicio) % CICLO;
  dibujar(Math.min(1, transcurrido / DURACION));
  rafId = requestAnimationFrame(bucle);
}
```

Y el gráfico **lee sus datos de la tabla equivalente**, así nunca divergen:

```js
const filas = document.querySelectorAll('#tabla-datos tbody tr');
const datos = Array.from(filas, fila => ({
  etiqueta: fila.cells[0].textContent.trim().slice(0, 3),
  valor: Number(fila.cells[1].textContent)
}));
```

**Por qué importa:** 60 FPS medidos, nítido en pantallas de alta densidad, y la
misma fuente de verdad para el gráfico y para la tabla accesible.

---

## 7. Respeto de `prefers-reduced-motion`
`js/grafico.js` + `css/styles.css`

```js
const mqMovimiento = matchMedia('(prefers-reduced-motion: reduce)');
function aplicarMovimiento() {
  if (mqMovimiento.matches) {
    detener();
    botonPausa.disabled = true;
    botonPausa.textContent = 'Animación desactivada (movimiento reducido)';
    dibujar(1);                       // estado final, quieto
  } else {
    botonPausa.disabled = false;
    arrancar();
  }
}
mqMovimiento.addEventListener('change', aplicarMovimiento);
```

**Por qué importa:** quien pidió menos movimiento no ve animación alguna, pero
sí el gráfico completo. Verificado en un entorno con la preferencia activada.

---

## 8. Video accesible: dos fuentes, subtítulos y transcripción
`index.html` (sección multimedia)

```html
<video controls preload="metadata"
       width="1280" height="720"
       poster="assets/img/poster-video.webp"
       aria-label="Video: los cuatro módulos del portal en 13 segundos">
  <source src="assets/video/intro.mp4"  type="video/mp4">
  <source src="assets/video/intro.webm" type="video/webm">
  <track kind="subtitles" src="assets/video/intro.es.vtt"
         srclang="es" label="Español" default>
  Tu navegador no puede reproducir este video.
</video>
```

**Por qué importa:** `preload="metadata"` no descarga el video entero;
`width`/`height` evitan saltos de diseño; el `<track>` va antes del texto de
reserva; la transcripción completa queda en la página para quien prefiera leer.

---

## 9. Formulario: validación accesible
`index.html` + `js/main.js`

```html
<input type="email" class="form-control" id="email" required
       pattern="^[^\s@]+@[^\s@]+\.[a-zA-Z]{2,}$"
       aria-describedby="error-email">
<div class="invalid-feedback" id="error-email">
  Escribe un correo válido, por ejemplo ana@ejemplo.com.
</div>
```

```js
function revisarCampo(campo) {
  const valido = campo.checkValidity();
  campo.classList.toggle('is-valid', valido);
  campo.classList.toggle('is-invalid', !valido);
  valido ? campo.removeAttribute('aria-invalid')
         : campo.setAttribute('aria-invalid', 'true');
  return valido;
}
// Al enviar: se revisan todos los campos y el foco va al primero inválido.
```

**Por qué importa:** el error no se comunica solo con color (también `aria-invalid`
y un mensaje asociado con `aria-describedby`), y el resultado final se anuncia con
`role="status"`/`aria-live="polite"` sin robarle el foco.

---

## 10. CDN con SRI (Subresource Integrity)
`index.html` (head)

```html
<link rel="stylesheet"
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css"
      integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX"
      crossorigin="anonymous">
```

**Por qué importa:** el navegador calcula la huella del archivo descargado y, si
no coincide con `integrity`, no lo aplica: nadie puede cambiar el CSS por camino
(tampoco un tercero en el CDN). `crossorigin` es obligatorio para las peticiones
con SRI.

---

## 11. Recursos propios: el video y la imagen de compartir
- `scripts/generar_video.py` — dibuja los 390 cuadros con Pillow y los codifica
  con FFmpeg (mp4 H.264 + webm VP8). Salida: 13 s, 1280×720, 189 KB.
- `scripts/generar_og.py` — genera `assets/img/og-1200x630.png` con la paleta del
  sitio (29 KB).

**Por qué importa:** todos los recursos multimedia son propios; no hay dudas de
licencia y `CREDITOS.md` lo registra.
