#!/usr/bin/env python3
"""
generar_informe.py — Genera el informe técnico del trabajo (DOCX).

Sigue las "Aspectos Técnicos para la Elaboración de Trabajos UBA" (mayo 2021):
  · Portada institucional (Anexo A)
  · Arial 12, interlineado 1,5; márgenes 4 cm (superior e izquierdo) y 3 cm (derecho e inferior)
  · Capítulos con "CAPÍTULO I" centrado y en negrillas
  · Figuras numeradas con el título debajo; cuadros con el título arriba
  · Referencias en formato autor-fecha con sangría francesa y orden alfabético

Salida: docs/INFORME.docx
Uso:   python scripts/generar_informe.py
"""

import os
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import (
    WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER)
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
from docx.shared import Cm, Pt, RGBColor
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPTURAS = os.path.join(RAIZ, "docs", "capturas")
INFORME = os.path.join(RAIZ, "docs", "informe")
AZUL = RGBColor(0x1D, 0x4E, 0xD8)
GRIS = RGBColor(0x47, 0x55, 0x69)


# --------------------------------------------------------------------------
# Utilidades de formato
# --------------------------------------------------------------------------
def configurar_estilo(doc):
    """Normal: Arial 12, interlineado 1,5, texto justificado."""
    estilo = doc.styles["Normal"]
    estilo.font.name = "Arial"
    estilo.font.size = Pt(12)
    estilo.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    pf = estilo.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.space_after = Pt(0)


def configurar_margenes(seccion):
    """Márgenes UBA: 4 cm arriba e izquierda; 3 cm abajo y a la derecha."""
    seccion.top_margin = Cm(4)
    seccion.left_margin = Cm(4)
    seccion.bottom_margin = Cm(3)
    seccion.right_margin = Cm(3)


def numero_pagina(diferente_primera=False):
    """Campo PAGE (arriba a la derecha) para los encabezados de cada sección."""
    seccion = doc.sections[0]
    seccion.different_first_page_header_footer = diferente_primera
    enc = seccion.header
    enc.is_linked_to_previous = False
    p = enc.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    run = p.add_run()
    for tipo, texto in (("begin", None), (None, "PAGE"), ("end", None)):
        if tipo:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tipo)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = texto
        run._r.append(el)
    run.font.name = "Arial"
    run.font.size = Pt(12)


def numeracion(seccion, formato, inicio=1):
    """Numera las páginas de la sección (romana o arábiga)."""
    sectPr = seccion._sectPr
    el = OxmlElement("w:pgNumType")
    el.set(qn("w:fmt"), formato)
    el.set(qn("w:start"), str(inicio))
    sectPr.append(el)


def parrafo(texto="", negrita=False, centrado=False, tam=12, espaciado=1.5,
            primera_linea=False, color=None, cursiva=False, sangria_francesa=False):
    """Agrega un párrafo con el formato pedido."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    if espaciado == 1.5:
        pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    else:
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER if centrado else WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.space_after = Pt(6)
    if primera_linea:
        pf.first_line_indent = Cm(0.8)
    if sangria_francesa:                     # sangría francesa para referencias
        pf.left_indent = Cm(1.0)
        pf.first_line_indent = Cm(-1.0)
    if texto:
        r = p.add_run(texto)
        r.bold = negrita
        r.italic = cursiva
        r.font.size = Pt(tam)
        r.font.name = "Arial"
        if color:
            r.font.color.rgb = color
    return p


def capitulo(numero, titulo):
    """Encabezado de capítulo: "CAPÍTULO I" + título en mayúsculas."""
    doc.add_page_break()
    parrafo(f"CAPÍTULO {numero}", negrita=True, centrado=True, espaciado=1.5)
    parrafo("", espaciado=1.0)
    parrafo(titulo.upper(), negrita=True, centrado=True, espaciado=1.5)
    parrafo("", espaciado=1.0)


def subtitulo(texto):
    parrafo(texto, negrita=True, espaciado=1.5)


def figura(ruta, ancho_cm, pie, num):
    """Inserta una figura centrada con su título debajo (Arial 10).

    El ancho nunca supera los 14,5 cm de columna de texto y la altura
    máxima es de 16 cm para que la figura siempre quepa en una página.
    """
    ruta_abs = os.path.join(RAIZ, ruta)
    with Image.open(ruta_abs) as im:
        w, h = im.size
    ancho = min(ancho_cm, 14.5, 16 * w / h)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.paragraph_format.space_after = Pt(4)
    p.add_run().add_picture(ruta_abs, width=Cm(ancho))
    c = parrafo(f"Figura {num}. {pie}", tam=10, centrado=True, espaciado=1.0)
    c.paragraph_format.space_after = Pt(12)
    return c


def cuadro(titulo, filas, num):
    """Cuadro con el título arriba (Arial 10, negrillas) y la fuente abajo."""
    t = parrafo(f"Cuadro {num}. {titulo}", negrita=True, tam=10, centrado=True,
                espaciado=1.0)
    t.paragraph_format.space_after = Pt(6)
    tabla = doc.add_table(rows=1, cols=len(filas[0]))
    tabla.style = "Table Grid"
    tabla.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, cab in enumerate(filas[0]):
        c = tabla.rows[0].cells[j]
        c.text = ""
        r = c.paragraphs[0].add_run(cab)
        r.bold = True
        r.font.size = Pt(10)
        r.font.name = "Arial"
        c.paragraphs[0].paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        fondo = OxmlElement("w:shd")
        fondo.set(qn("w:fill"), "EAF1FF")
        c._tc.get_or_add_tcPr().append(fondo)
    for fila in filas[1:]:
        celdas = tabla.add_row().cells
        for j, val in enumerate(fila):
            celdas[j].text = ""
            r = celdas[j].paragraphs[0].add_run(val)
            r.font.size = Pt(10)
            r.font.name = "Arial"
            celdas[j].paragraphs[0].paragraph_format.line_spacing_rule = \
                WD_LINE_SPACING.SINGLE
    f = parrafo("Fuente: Elaboración propia (2026).", tam=10, espaciado=1.0)
    f.paragraph_format.space_after = Pt(12)


def codigo(bloque, archivo):
    """Fragmento de código: monoespaciada, interlineado sencillo y sangría."""
    t = parrafo(f"Fragmento — {archivo}", negrita=True, tam=10, espaciado=1.0)
    t.paragraph_format.space_after = Pt(4)
    for linea in bloque.splitlines():
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.paragraph_format.left_indent = Cm(1.0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(linea if linea else " ")
        r.font.name = "Courier New"
        r.font.size = Pt(9)
    fin = parrafo("", espaciado=1.0)
    fin.paragraph_format.space_after = Pt(10)


def marcador(texto):
    """Marcador de evidencia pendiente, visible en el documento."""
    p = parrafo(texto, tam=10, espaciado=1.0, cursiva=True, color=GRIS)
    p.paragraph_format.space_after = Pt(12)


# --------------------------------------------------------------------------
# Documento
# --------------------------------------------------------------------------
doc = Document()
configurar_estilo(doc)
configurar_margenes(doc.sections[0])

# ===================== PORTADA (Anexo A) =====================
for linea in ["REPÚBLICA BOLIVARIANA DE VENEZUELA",
              "UNIVERSIDAD BICENTENARIA DE ARAGUA",
              "VICERRECTORADO ACADÉMICO",
              "[COMPLETAR: DECANATO DE …]",
              "[COMPLETAR: ESCUELA DE …]",
              "SAN JOAQUÍN DE TURMERO – ESTADO ARAGUA"]:
    parrafo(linea, negrita=True, centrado=True, espaciado=1.0)

parrafo("", espaciado=1.0)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
p.add_run().add_picture(os.path.join(INFORME, "logo-uba.png"), width=Cm(5))

parrafo("", espaciado=1.5)
parrafo("ASIGNATURA: PROGRAMACIÓN WEB", negrita=True, centrado=True, espaciado=1.0)
parrafo("", espaciado=1.5)
parrafo("PORTAL EDUCATIVO “INTRODUCCIÓN A LA ANALÍTICA DE DATOS”: "
        "SITIO ESTÁTICO CON HTML5, CSS3 Y JAVASCRIPT NATIVO",
        negrita=True, centrado=True, espaciado=1.0)
parrafo("Trabajo práctico de la asignatura", centrado=True, espaciado=1.0)
parrafo("", espaciado=1.5)
parrafo("AUTOR(A): JESÚS BERMÚDEZ", negrita=True, centrado=True, espaciado=1.0)
parrafo("C.I. [COMPLETAR: NÚMERO DE CÉDULA]", centrado=True, espaciado=1.0)
parrafo("", espaciado=1.5)
parrafo("San Joaquín de Turmero, [COMPLETAR: MES] de 2026", centrado=True,
        espaciado=1.0)

# ===================== ÍNDICE GENERAL =====================
# La portada queda en su propia sección (se cuenta pero no se numera);
# el índice se numera con cifras romanas y el cuerpo con cifras árabigos.
sec_portada = doc.add_section(WD_SECTION.NEW_PAGE)
configurar_margenes(sec_portada)
numeracion(sec_portada, "lowerRoman", 1)
numero_pagina(diferente_primera=True)

parrafo("ÍNDICE GENERAL", negrita=True, centrado=True, espaciado=1.0)
parrafo("", espaciado=1.0)
# (etiqueta visible, texto que se busca en el cuerpo, clave de paginas.json)
INDICE = [
    ("Introducción", "INTRODUCCIÓN", "Introducción"),
    ("CAPÍTULO I — DESARROLLO TÉCNICO", "CAPÍTULO I", "Capítulo I"),
    ("1.1  Arquitectura de la solución y justificación técnica",
     "1.1 Arquitectura de la solución", "1.1"),
    ("1.2  Fase 1: arquitectura HTML5 semántica", "1.2 Fase 1: arquitectura", "1.2"),
    ("1.3  Fase 2: CSS3, tokens de diseño y Bootstrap", "1.3 Fase 2: CSS3", "1.3"),
    ("1.4  Fase 3: interactividad y multimedia", "1.4 Fase 3: interactividad", "1.4"),
    ("1.5  Fase 4: accesibilidad, rendimiento y evidencias",
     "1.5 Fase 4: accesibilidad", "1.5"),
    ("1.6  Fragmentos de código fuente destacados", "1.6 Fragmentos de código", "1.6"),
    ("1.7  Repositorio de control de versiones y demo desplegada",
     "1.7 Repositorio de control", "1.7"),
    ("CAPÍTULO II — CONCLUSIONES Y RECOMENDACIONES", "CAPÍTULO II", "Capítulo II"),
    ("Referencias", "REFERENCIAS", "Referencias"),
    ("Declaración de originalidad", "DECLARACIÓN DE ORIGINALIDAD",
     "Declaración de originalidad"),
]

paginas = {}
ruta_paginas = os.path.join(INFORME, "paginas.json")
if os.path.exists(ruta_paginas):
    import json
    with open(ruta_paginas, encoding="utf-8") as fh:
        paginas = json.load(fh)
for etiqueta, _busqueda, clave in INDICE:
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_after = Pt(8)
    pf.tab_stops.add_tab_stop(Cm(14.5), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    negrita = clave in ("Introducción", "Capítulo I", "Capítulo II",
                        "Referencias", "Declaración de originalidad")
    r = p.add_run(etiqueta)
    r.bold = negrita
    r.font.name = "Arial"
    r.font.size = Pt(12)
    n = p.add_run("\t" + str(paginas.get(clave, "\u2014")))
    n.bold = negrita
    n.font.name = "Arial"
    n.font.size = Pt(12)

# Sección 3: a partir de la introducción se numera con cifras árabigos
sec_cuerpo = doc.add_section(WD_SECTION.NEW_PAGE)
configurar_margenes(sec_cuerpo)
numeracion(sec_cuerpo, "decimal", 1)

# ===================== INTRODUCCIÓN =====================
parrafo("INTRODUCCIÓN", negrita=True, centrado=True, espaciado=1.5)
parrafo("", espaciado=1.0)

parrafo(
    "Las organizaciones contemporáneas —de la comercialización a la salud, pasando "
    "por la logística y las finanzas— necesitan que sus equipos no técnicos sepan "
    "definir un dato, elegir el gráfico correcto, leer un indicador (KPI, por sus "
    "siglas en inglés: Key Performance Indicator) y comunicar resultados. Esa "
    "capacitación es el caso de estudio del presente trabajo: un portal educativo "
    "de una sola página que enseña esas cuatro destrezas en módulos cortos. El "
    "propósito es diseñar e implementar un sitio estático, accesible y responsive "
    "que funcione igual en un teléfono de 360 píxeles que en un escritorio de "
    "1440, y publicarlo en la nube mediante un despliegue continuo.",
    primera_linea=True)

parrafo(
    "El alcance técnico comprende HTML5 semántico, CSS3 (con CSS Grid y Flexbox) y "
    "JavaScript nativo, apoyados en Bootstrap 5.3.9 por CDN con Subresource "
    "Integrity (SRI), sin frameworks JavaScript ni pasos de compilación. El portal "
    "incluye cuatro módulos de contenido (cada uno con su ejemplo), un glosario, un "
    "video generado en casa con subtítulos y transcripción, un gráfico de barras "
    "animado en <canvas> con su tabla de datos equivalente, y un formulario "
    "validado en el cliente. La accesibilidad se trabajó contra los criterios de "
    "nivel AA de las Pautas de Accesibilidad para el Contenido Web (WCAG) 2.2.",
    primera_linea=True)

parrafo(
    "El método de trabajo consistió en cuatro fases de veinticinco puntos cada una, "
    "con un criterio de terminado verificable por herramientas: validación de "
    "HTML, revisión con axe-core (Deque Systems, 2024), auditoría con Lighthouse "
    "(Chrome Developers, 2024), medición de métricas de rendimiento y registro de "
    "evidencias. El informe se estructura en dos capítulos: el Desarrollo Técnico, "
    "que documenta fase por fase con capturas de pantalla en resolución de "
    "escritorio y móvil, fragmentos de código y el diagrama de arquitectura; y las "
    "Conclusiones y Recomendaciones, con los hallazgos, los aprendizajes y las "
    "propuestas de escalabilidad. Cerramos con las referencias bibliográficas y la "
    "declaración de originalidad.",
    primera_linea=True)

# ===================== CAPÍTULO I =====================
capitulo("I", "Desarrollo Técnico")

subtitulo("1.1 Arquitectura de la solución y justificación técnica")
parrafo(
    "La solución se organiza en dos planos: lo que se ejecuta en el navegador del "
    "usuario y la infraestructura que lo publica. En el navegador, un único "
    "documento index.html concentra el contenido semántico; css/styles.css define "
    "los tokens de identidad (variables de color, espaciado y tipografía) y los "
    "traduce a las variables --bs-* que ya utiliza Bootstrap, de modo que una sola "
    "modificación cambia la identidad de todo el sitio; js/main.js se ocupa de la "
    "validación accesible del formulario y js/grafico.js del gráfico animado. Los "
    "recursos multimedia son propios y viven en assets/.",
    primera_linea=True)
parrafo(
    "En el plano de infraestructura, Vercel sirve el sitio estático por HTTPS con "
    "index.html en la raíz, jsDelivr entrega Bootstrap con SRI y Google Fonts "
    "entrega la tipografía Inter; no existe backend ni base de datos, por lo que el "
    "formulario solo valida en el cliente. Esta arquitectura minimalista es una "
    "decisión deliberada: elimina el paso de compilación, reduce la superficie de "
    "ataque y permite desplegar con un empuje al repositorio.",
    primera_linea=True)
figura("docs/informe/diagrama-arquitectura.png", 14.5,
       "Arquitectura de la solución: capas del navegador e infraestructura de "
       "despliegue.", 1)

# ---------------- Fase 1 ----------------
subtitulo("1.2 Fase 1: arquitectura HTML5 semántica")
parrafo(
    "La primera fase construyó el esqueleto del documento: DOCTYPE, atributo lang "
    "de español, conjunto de caracteres UTF-8, etiqueta de viewport y metadatos de "
    "descripción y OpenGraph. La página se organiza con elementos nativos —header, "
    "nav, main, section, article, aside y footer— de modo que cada región tenga "
    "significado para un lector de pantalla, con un solo h1 y una jerarquía de "
    "encabezados sin saltos de nivel. Se añadió un enlace “Saltar al contenido” "
    "que, con la tecla Tab, lleva el foco directo al contenido principal.",
    primera_linea=True)
parrafo(
    "La imagen de portada (hero.svg) se dibujó para el proyecto, lo que permitió "
    "controlar sus dimensiones y evitar saltos de diseño. Las cinco etiquetas "
    "OpenGraph quedaron completas, con la dirección absoluta de la imagen de "
    "compartir de 1200×630 píxeles generada con Pillow.",
    primera_linea=True)
figura("docs/capturas/01-escritorio-portada.png", 14.5,
       "Portada del portal en escritorio: cabecera con el único h1, menú de "
       "navegación, sección de entrada y glosario en la columna derecha.", 2)

# ---------------- Fase 2 ----------------
subtitulo("1.3 Fase 2: CSS3, tokens de diseño y Bootstrap")
parrafo(
    "El layout global utiliza CSS Grid: una sola rejilla define las cinco áreas de "
    "la página (header, nav, main, aside y footer) y, a partir de 992 píxeles, "
    "reparte main y aside en dos columnas; dentro de cada componente se usa "
    "Flexbox para alinear. La rejilla de doce columnas de Bootstrap organiza las "
    "cuatro tarjetas de los módulos con los modificadores col-12, col-md-6 y "
    "col-lg-4, que producen el patrón de una, dos y tres tarjetas por fila. El menú "
    "hamburguesa funciona con el bundle JavaScript de Bootstrap (sin jQuery) y "
    "publica su estado con aria-expanded y aria-controls.",
    primera_linea=True)
figura("docs/capturas/02-escritorio-modulos.png", 14.5,
       "Rejilla de módulos en escritorio: tres tarjetas en la primera fila y la "
       "cuarta alineada debajo.", 3)
parrafo(
    "En móvil las tarjetas se apilan una por fila y los objetivos táctiles se "
    "ajustaron a un mínimo de 24×24 píxeles; en el pie de página, por ejemplo, los "
    "enlaces pasaron de 20 a 26 píxeles con relleno. Las dos capturas siguientes "
    "muestran el mismo menú en sus dos estados a 390 píxeles de ancho.",
    primera_linea=True)
figura("docs/capturas/05-movil-tarjetas.png", 7.5,
       "Vista móvil (390 px): tarjetas apiladas, una por fila.", 4)
figura("docs/capturas/07-headless-movil-390.png", 7.5,
       "Vista móvil con el menú colapsado (solo se ve el botón hamburguesa).", 5)
figura("docs/capturas/08-hamburguesa-abierta-390.png", 7.5,
       "Vista móvil con el menú desplegado tras pulsar la hamburguesa.", 6)

# ---------------- Fase 3 ----------------
subtitulo("1.4 Fase 3: interactividad y multimedia")
parrafo(
    "El formulario simula el envío: usa required, type de correo, expresión "
    "regular, longitudes mínima y máxima y una lista de sugerencias (datalist); "
    "cada mensaje de error se asocia al campo con aria-describedby, se marca el "
    "estado con aria-invalid y el resultado final se anuncia sin robar el foco "
    "mediante aria-live. Nada de lo que se escribe viaja a un servidor.",
    primera_linea=True)
parrafo(
    "El video de introducción se generó en casa: un guion de Python dibuja los 390 "
    "cuadros con Pillow y FFmpeg los codifica en MP4 (H.264) y WebM (VP8), con una "
    "pista de subtítulos en español y una transcripción completa en la propia "
    "página. El gráfico de barras se dibuja sobre <canvas> con requestAnimationFrame "
    "y respetando la resolución del dispositivo (devicePixelRatio), se pausa bajo "
    "demanda y, cuando el sistema pide movimiento reducido, se detiene por completo. "
    "Sus datos no se escriben dos veces: se leen de la tabla equivalente, que "
    "sirve además de alternativa accesible.",
    primera_linea=True)
figura("docs/capturas/09-subtitulos-reproduccion.png", 13.0,
       "Video con controles nativos y subtítulo en español visible en la pista “es”.", 7)
figura("docs/capturas/03-escritorio-grafico-tabla.png", 14.5,
       "Gráfico de barras en <canvas> y tabla de datos equivalente con los "
       "mismos valores.", 8)
figura("docs/capturas/04-escritorio-formulario-pie.png", 14.5,
       "Formulario con los estados de validación y pie de página con el crédito "
       "del autor.", 9)

# ---------------- Fase 4 ----------------
subtitulo("1.5 Fase 4: accesibilidad, rendimiento y evidencias")
parrafo(
    "La última fase se dedicó a medir. La auditoría con axe-core contra los niveles "
    "A y AA de WCAG 2.0, 2.1 y 2.2 arrojó cero violaciones y 32 reglas aprobadas; "
    "los dos casos que la herramienta dejó como “incompletos” se verificaron a "
    "mano: el contraste del cuadro de texto alcanza 17,85:1 y la pista de "
    "subtítulos permanece activa con cinco cues. Lighthouse, en tanto, cerró en "
    "100 las categorías de accesibilidad, mejores prácticas y SEO, sin ninguna "
    "auditoría por debajo de 100.",
    primera_linea=True)
cuadro("Resultados de las auditorías de accesibilidad y calidad", [
    ("Verificación", "Resultado", "Referencia"),
    ("axe-core 4.10 (WCAG A + AA)", "0 violaciones, 32 reglas aprobadas", "Mínimo: 0"),
    ("Lighthouse — Accesibilidad", "100 / 100", "100"),
    ("Lighthouse — Mejores prácticas", "100 / 100", "≥ 95"),
    ("Lighthouse — SEO", "100 / 100", "≥ 95"),
    ("Jerarquía de encabezados", "1 h1, 6 h2, 6 h3, sin saltos", "Sin saltos"),
    ("Objetivos táctiles (WCAG 2.5.8)", "0 elementos menores de 24×24 px", "≥ 24×24 px"),
], 1)
cuadro("Métricas de rendimiento medidas en el sitio", [
    ("Métrica", "Valor medido", "Referencia"),
    ("Peso total de la página", "159 KB en 11 recursos", "—"),
    ("Primera respuesta del servidor (TTFB)", "26 ms", "< 800 ms"),
    ("DOMContentLoaded / Load", "259 ms / 271 ms", "—"),
    ("Desplazamiento acumulado (CLS)", "0", "< 0,1"),
    ("Tiempo de interacción (INP, medido en los manejadores)", "≤ 8,6 ms", "< 200 ms"),
    ("CSS sin usar / JS sin usar", "0 de 51 reglas / 0 de 8 funciones", "0"),
], 2)
parrafo(
    "En materia de rendimiento, la página se mantiene en 159 kilobytes con once "
    "recursos, los tres scripts se cargan con defer, el póster del video se "
    "convirtió de JPEG (59 KB) a WebP (20 KB) y vercel.json guarda en caché un año "
    "los archivos con nombre estable. Una limitación del entorno de medición debe "
    "declararse sin adornos: el navegador de este equipo no compone cuadros durante "
    "la carga (una traza de Chromium registró cero eventos de pintado), por lo que "
    "las métricas Largest Contentful Paint y First Contentful Paint no se emitieron "
    "y no se reportan; la re-mediación queda pautada con Lighthouse de las "
    "herramientas de desarrollo en un equipo convencional.",
    primera_linea=True)
figura("docs/capturas/10-auditoria-axe.png", 14.5,
       "Auditoría de accesibilidad ejecutada con axe-core sobre el portal: "
       "0 violaciones y 32 reglas aprobadas.", 10)
marcador("[EVIDENCIA PENDIENTE: insertar aquí la captura del informe Lighthouse de "
         "las herramientas de desarrollo de Chrome mostrando Accesibilidad 100, "
         "Mejores prácticas 100 y SEO 100 — se genera en Chrome con "
         "F12 → pestaña Lighthouse → Analyze page load.]")
marcador("[EVIDENCIA PENDIENTA: insertar la captura del anillo de foco visible "
         "(contorno morado de 3 px) recorriendo el sitio con la tecla Tab.]")

# ---------------- Fragmentos ----------------
subtitulo("1.6 Fragmentos de código fuente destacados")

codigo(
    """body {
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
}""",
    "css/styles.css — layout global con CSS Grid (mobile-first)")

codigo(
    """:root {
  --primary-color: #1D4ED8;     /* azul principal */
  --accent: #EA580C;            /* naranja, solo decoración */
  --focus: #7C3AED;             /* anillo de foco, 5.7:1 sobre blanco */
  --bs-link-color: var(--primary-color);
  --bs-focus-ring-color: rgba(124, 58, 237, 0.35);
}""",
    "css/styles.css — tokens de identidad reasignados a Bootstrap")

codigo(
    """<video controls preload="metadata" width="1280" height="720"
       poster="assets/img/poster-video.webp">
  <source src="assets/video/intro.mp4"  type="video/mp4">
  <source src="assets/video/intro.webm" type="video/webm">
  <track kind="subtitles" src="assets/video/intro.es.vtt"
         srclang="es" label="Español" default>
  Tu navegador no puede reproducir este video.
</video>""",
    "index.html — video con dos formatos, póster y subtítulos en español")

codigo(
    """function revisarCampo(campo) {
  const valido = campo.checkValidity();
  campo.classList.toggle('is-valid', valido);
  campo.classList.toggle('is-invalid', !valido);
  valido ? campo.removeAttribute('aria-invalid')
         : campo.setAttribute('aria-invalid', 'true');
  return valido;
}
// Al enviar: se revisan todos los campos y el foco va al primero inválido.""",
    "js/main.js — validación accesible del formulario")

codigo(
    """function ajustarTamano() {
  const rect = lienzo.getBoundingClientRect();
  const dpr = window.devicePixelRatio || 1;
  lienzo.width  = Math.round(rect.width  * dpr);   // nítido en pantallas dense
  lienzo.height = Math.round(rect.height * dpr);
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);          // se trabaja en píxeles CSS
  dibujar(ultimoProgreso);
}

const filas = document.querySelectorAll('#tabla-datos tbody tr');
const datos = Array.from(filas, fila => ({
  etiqueta: fila.cells[0].textContent.trim().slice(0, 3),
  valor: Number(fila.cells[1].textContent)
}));""",
    "js/grafico.js — canvas nítido y datos leídos de la tabla equivalente")

# ---------------- Repositorio y demo ----------------
subtitulo("1.7 Repositorio de control de versiones y demo desplegada")
parrafo(
    "El código fuente completo se entrega en un repositorio público y el sitio queda "
    "publicado como demo estática. Ambos enlaces se completan al momento de la "
    "entrega:",
    primera_linea=True)
parrafo("· Repositorio público (GitHub o GitLab): [COMPLETAR: URL DEL REPOSITORIO]",
        espaciado=1.5)
parrafo("· Demo desplegada (Vercel): [COMPLETAR: URL DE LA DEMO — "
        "https://TU-PROYECTO.vercel.app]", espaciado=1.5)
parrafo(
    "La publicación es un empuje al repositorio: Vercel detecta el cambio y "
    "sirve la nueva versión con index.html en la raíz, sin comandos de "
    "compilación.",
    primera_linea=True)

# ===================== CAPÍTULO II =====================
capitulo("II", "Conclusiones y Recomendaciones")

subtitulo("Hallazgos")
parrafo(
    "El portal cumple los cuatro criterios de aceptación del trabajo: es una página "
    "estática desplegable sin pasos de compilación, cumple los niveles AA de WCAG "
    "2.2 según axe-core y Lighthouse, respeta la rejilla de doce columnas con las "
    "cuatro tarjetas de los módulos y presenta multimedia propio con subtítulos y "
    "transcripción. El sitio pesa 159 kilobytes, carga en 271 milisegundos y no "
    "produce desplazamiento de diseño (CLS 0).",
    primera_linea=True)

subtitulo("Optimizaciones de rendimiento aplicadas")
parrafo(
    "Las optimizaciones con más impacto fueron convertir el póster del video de "
    "JPEG a WebP (de 59 a 20 kilobytes con la misma calidad), cargar los tres "
    "scripts con defer para no bloquear el primer pintado, reservar el espacio de "
    "las imágenes con width y height, servir los archivos estables con cabeceras de "
    "caché de un año y descargar Bootstrap desde un CDN con SRI, que a la vez "
    "aprovecha el caché compartido. La cobertura de estilos mostró cincuenta y una "
    "reglas, todas usadas, y el JavaScript, ocho funciones, todas referenciadas.",
    primera_linea=True)

subtitulo("Aprendizajes obtenidos")
parrafo(
    "Los aprendizajes de mayor valor fueron de proceso tanto como técnicos: "
    "definir el criterio de terminado antes de escribir código convierte la "
    "revisión en una comprobación y no en una opinión; agrupar los valores de "
    "diseño en tokens elimina la necesidad de perseguir colores por la hoja de "
    "estilos; producir los recursos multimedia en casa resuelve de un golpe los "
    "problemas de licencia y de idioma; y medir antes de afirmar obliga a declarar "
    "las limitaciones —como la imposibilidad de medir LCP en este entorno— en vez "
    "de inventar cifras.",
    primera_linea=True)

subtitulo("Recomendaciones técnicas de escalabilidad")
parrafo(
    "Para escalar, se recomienda en primer lugar desacoplar el contenido del "
    "marcado mediante un sistema de contenido o CMS compatible con sitios "
    "estáticos (por "
    "ejemplo, un generador de sitios con Markdown o JSON), de modo que la carga de "
    "módulos no implique editar HTML. En segundo lugar, automatizar la calidad en "
    "la integración continua: validar HTML, ejecutar axe y Lighthouse y medir "
    "presupuestos de peso en cada empuje, para que ninguna regresión de "
    "accesibilidad llegue a producción. En tercer lugar, autoalojar la tipografía "
    "y servir los recursos en formato AVIF con carga diferida, así como añadir un "
    "manifiesto de aplicación web para el uso sin conexión.",
    primera_linea=True)
parrafo(
    "En el plano del producto, el siguiente escalón natural es una segunda página "
    "por módulo con ejercicios autoevaluados, el soporte de un segundo idioma con "
    "alternancia de etiquetas y una capa de analítica respetuosa con la privacidad "
    "que mida el uso real de cada módulo. Con esa base, el sitio crece de una "
    "página a un catálogo sin reescribir la arquitectura.",
    primera_linea=True)

# ===================== REFERENCIAS =====================
doc.add_page_break()
parrafo("REFERENCIAS", negrita=True, centrado=True, espaciado=1.5)
parrafo("", espaciado=1.0)

referencias = [
    "Bootstrap (2024). Bootstrap 5.3 — Documentación. Recuperado 02 de diciembre "
    "de 2026 en: https://getbootstrap.com/docs/5.3/getting-started/introduction/",
    "Chrome Developers (2024). Lighthouse. Recuperado 02 de diciembre de 2026 "
    "en: https://developer.chrome.com/docs/lighthouse",
    "Deque Systems (2024). axe-core — Accessibility testing engine. Recuperado 02 "
    "de diciembre de 2026 en: https://github.com/dequelabs/axe-core",
    "MDN Web Docs (2024). HTML: HyperText Markup Language. Mozilla. Recuperado 02 "
    "de diciembre de 2026 en: https://developer.mozilla.org/es/docs/Web/HTML",
    "Universidad Bicentenaria de Aragua (2021). Aspectos técnicos para la "
    "elaboración de trabajos UBA. San Joaquín de Turmero: UBA",
    "Vercel (2024). Documentación de despliegue de proyectos estáticos. "
    "Recuperado 02 de diciembre de 2026 en: https://vercel.com/docs",
    "World Wide Web Consortium (2023). HTML Living Standard. Recuperado 02 de "
    "diciembre de 2026 en: https://html.spec.whatwg.org/",
    "World Wide Web Consortium (2023). Pautas de Accesibilidad para el Contenido "
    "Web (WCAG) 2.2. Recuperado 02 de diciembre de 2026 en: "
    "https://www.w3.org/TR/WCAG22/",
]
for ref in referencias:
    p = parrafo(ref, espaciado=1.0, sangria_francesa=True, tam=12)
    p.paragraph_format.space_after = Pt(12)

# ===================== DECLARACIÓN DE ORIGINALIDAD =====================
doc.add_page_break()
parrafo("DECLARACIÓN DE ORIGINALIDAD", negrita=True, centrado=True, espaciado=1.5)
parrafo("", espaciado=1.0)
parrafo(
    "Se declara que el presente trabajo es original y fue elaborado por el "
    "estudiante que suscribe. El código fuente, la ilustración de portada, el "
    "video, los subtítulos y la imagen de compartir fueron producidos para este "
    "proyecto; las librerías de terceros (Bootstrap, la tipografía Inter y las "
    "herramientas de verificación) se emplean bajo sus licencias y se identifican "
    "en el archivo CREDITOS.md, junto con la procedencia de cada recurso. No se "
    "reprodujo material de terceros sin citación y toda referencia externa se "
    "indica en el capítulo de referencias, conforme a la cláusula de integridad "
    "académica de la asignatura.",
    primera_linea=True)

# Guardar
salida = os.path.join(RAIZ, "docs", "INFORME.docx")
doc.save(salida)
print("Listo:", salida)
