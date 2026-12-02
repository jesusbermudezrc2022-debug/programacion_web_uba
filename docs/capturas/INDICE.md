# Capturas (evidencias)

Nueve capturas del sitio para el informe, con qué muestran y cómo repetirlas.
Todas se tomaron **después** de los ajustes finales (institución, español
neutro y crédito de Jesús Bermúdez en el pie).

| # | Archivo | Qué muestra | Figura en el informe |
|---|---------|-------------|----------------------|
| 1 | `01-escritorio-portada.png` | Escritorio 1440×900: cabecera, menú, sección de entrada y glosario a la derecha | Figura 2 |
| 2 | `02-escritorio-modulos.png` | Rejilla de los 4 módulos: 3 tarjetas + 1 (`.col-lg-4`) | Figura 3 |
| 3 | `03-escritorio-grafico-tabla.png` | Gráfico en `<canvas>` y tabla de datos equivalente | Figura 8 |
| 4 | `04-escritorio-formulario-pie.png` | Formulario con estados de validación y pie con el crédito del autor | Figura 9 |
| 5 | `05-movil-tarjetas.png` | Móvil 390 px: tarjetas apiladas, una por fila | Figura 4 |
| 6 | `07-headless-movil-390.png` | Móvil 390 px con el menú **colapsado** (hamburguesa) | Figura 5 |
| 7 | `08-hamburguesa-abierta-390.png` | Móvil 390 px con el menú **desplegado** | Figura 6 |
| 8 | `09-subtitulos-reproduccion.png` | `<video>` con controles nativos y subtítulo en español visible | Figura 7 |
| 9 | `10-auditoria-axe.png` | Resultado de axe-core sobre el portal: 0 violaciones, 32 reglas | Figura 10 |

## Cómo repetir las capturas

Todas usan Edge en modo headless (no dependen de la ventana) y una página
auxiliar de `herramientas/` que abre el portal en un iframe y lo posiciona.
Hay que tener el servidor local corriendo (`python -m http.server 8000`).

```powershell
$edge = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
$b = "http://127.0.0.1:8000/docs/capturas/herramientas"
$c = "docs\capturas"

# 1 a 5) secciones concretas (parámetro ancla + tamaño del iframe)
& $edge --headless=new --disable-gpu --hide-scrollbars --window-size=1440,900 `
  --virtual-time-budget=5000 --screenshot="$c\01-escritorio-portada.png" `
  "$b/03-seccion.html?ancla=arriba&ancho=1440&alto=900"
& $edge --headless=new --disable-gpu --hide-scrollbars --window-size=1440,900 `
  --virtual-time-budget=5000 --screenshot="$c\02-escritorio-modulos.png" `
  "$b/03-seccion.html?ancla=modulos-t&ancho=1440&alto=900"
& $edge --headless=new --disable-gpu --hide-scrollbars --window-size=1440,900 `
  --virtual-time-budget=5000 --screenshot="$c\03-escritorio-grafico-tabla.png" `
  "$b/03-seccion.html?ancla=practica-t&ancho=1440&alto=900"
& $edge --headless=new --disable-gpu --hide-scrollbars --window-size=1440,900 `
  --virtual-time-budget=5000 --screenshot="$c\04-escritorio-formulario-pie.png" `
  "$b/03-seccion.html?final=1&ancho=1440&alto=900"
& $edge --headless=new --disable-gpu --hide-scrollbars --window-size=390,844 `
  --virtual-time-budget=5000 --screenshot="$c\05-movil-tarjetas.png" `
  "$b/03-seccion.html?ancla=modulos-t&ancho=390&alto=844"

# 6) móvil con el menú colapsado (sin auxiliar)
& $edge --headless=new --disable-gpu --hide-scrollbars --window-size=390,760 `
  --virtual-time-budget=4000 --screenshot="$c\07-headless-movil-390.png" `
  "http://127.0.0.1:8000/index.html"

# 7) menú hamburguesa abierto
& $edge --headless=new --disable-gpu --hide-scrollbars --window-size=400,780 `
  --virtual-time-budget=6000 --screenshot="$c\08-hamburguesa-abierta-390.png" `
  "$b/01-hamburguesa.html"

# 8) subtítulo visible sobre el video
& $edge --headless=new --disable-gpu --hide-scrollbars --window-size=980,740 `
  --virtual-time-budget=9000 --screenshot="$c\09-subtitulos-reproduccion.png" `
  "$b/02-subtitulos.html"

# 9) auditoría con axe-core
& $edge --headless=new --disable-gpu --hide-scrollbars --window-size=1140,840 `
  --virtual-time-budget=20000 --screenshot="$c\10-auditoria-axe.png" `
  "$b/04-auditoria.html"
```

## Evidencias todavía pendientes (marcadas en el informe)

- [ ] **Informe Lighthouse de Chrome DevTools** (Accesibilidad 100, Mejores
      prácticas 100, SEO 100): F12 → pestaña Lighthouse → Analyze page load,
      y capturar. El entorno solo puede correr 3 de las 4 categorías (ver
      `docs/DECISIONES.md`).
- [ ] **Anillo de foco visible** (contorno morado de 3 px) recorriendo el
      sitio con la tecla Tab.
- [ ] **LCP/FCP**: re-medir en un equipo convencional (limitación del entorno
      descrita en `docs/DECISIONES.md`).

> Las dos primeras requieren controlar la ventana; quedan marcadas con
> `[EVIDENCIA PENDIENTE]` en `docs/INFORME.docx`.
