/* =========================================================================
   grafico.js — Gráfico de barras animado con <canvas>

   Lo que hace:
   1. Lee los datos de la tabla (#tabla-datos): así el gráfico y la tabla
      nunca muestran números distintos.
   2. Se dibuja a la resolución del dispositivo (devicePixelRatio) para que
      se vea nítido en celulares.
   3. Se vuelve a dibujar si cambia el tamaño del elemento o de la ventana.
   4. Anima las barras con requestAnimationFrame (una llamada por cuadro, lo
      que da unos 60 FPS en una pantalla normal).
   5. Tiene botón de pausa y respeta prefers-reduced-motion: si la persona
      pidió reducir el movimiento, dibuja el gráfico quieto y desactiva el
      botón.
   ========================================================================= */

const lienzo = document.getElementById('grafico-barras');

if (lienzo && lienzo.getContext) {
  const ctx = lienzo.getContext('2d');

  /* Los datos salen de la tabla equivalente: si mañana cambia un número en
     el HTML, el gráfico cambia solo. */
  const filas = document.querySelectorAll('#tabla-datos tbody tr');
  const datos = Array.from(filas, (fila) => ({
    etiqueta: fila.cells[0].textContent.trim().slice(0, 3), // "Enero" -> "Ene"
    valor: Number(fila.cells[1].textContent)
  }));

  if (datos.length > 0) {
    const botonPausa = document.getElementById('btn-pausa');
    const mqMovimiento = matchMedia('(prefers-reduced-motion: reduce)');
    const valorMaximo = Math.max(...datos.map((d) => d.valor));

    const DURACION = 1200; // ms que tardan en crecer las barras
    const PAUSA = 3200;    // ms que se queda el gráfico completo
    const CICLO = DURACION + PAUSA;

    let rafId = null;            // id del cuadro que está pendiente
    let corriendo = false;       // ¿hay un bucle de animación activo?
    let pausado = false;         // ¿la persona apretó el botón de pausa?
    let visible = false;         // ¿el gráfico está en pantalla?
    let inicio = performance.now();
    let pausadoEn = 0;
    let ultimoProgreso = mqMovimiento.matches ? 1 : 0;

    /* ---------- 1. Tamaño del canvas ----------
       Se dibuja en píxeles CSS y se multiplica por devicePixelRatio: en un
       celular con densidad 3, el canvas tendrá 3 veces más píxeles y el
       dibujo se verá nítido en vez de borroso. */
    function ajustarTamano() {
      const rect = lienzo.getBoundingClientRect();
      const dpr = window.devicePixelRatio || 1;
      lienzo.width = Math.round(rect.width * dpr);
      lienzo.height = Math.round(rect.height * dpr);
      // A partir de aquí, ctx trabaja en píxeles CSS (sin tener que multiplicar).
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      dibujar(ultimoProgreso);
    }

    /* Ease out cúbico: arranca rápido y frena al final, como las barras. */
    function suavizar(p) {
      return 1 - Math.pow(1 - p, 3);
    }

    /* ---------- 2. Dibujo ---------- */
    function dibujar(progreso) {
      ultimoProgreso = progreso;

      const rect = lienzo.getBoundingClientRect();
      const ancho = rect.width;
      const alto = rect.height;
      if (ancho === 0 || alto === 0) return; // todavía no tiene tamaño

      ctx.clearRect(0, 0, ancho, alto);

      const margenIzq = 44;
      const margenDer = 12;
      const margenArriba = 26;
      const margenAbajo = 34;
      const anchoUtil = ancho - margenIzq - margenDer;
      const altoUtil = alto - margenArriba - margenAbajo;
      const base = margenArriba + altoUtil; // línea de tierra

      // Línea de tierra del gráfico
      ctx.strokeStyle = '#475569';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(margenIzq, base);
      ctx.lineTo(ancho - margenDer, base);
      ctx.stroke();

      const espacio = anchoUtil / datos.length;
      const anchoBarra = Math.min(56, espacio * 0.6);
      const avance = suavizar(progreso);

      datos.forEach((dato, i) => {
        // Efecto escalera: cada barra arranca un poco después que la anterior.
        const p = Math.min(1, Math.max(0, avance * 1.25 - i * 0.08));
        const altoBarra = (dato.valor / valorMaximo) * altoUtil * p;
        const x = margenIzq + espacio * i + (espacio - anchoBarra) / 2;
        const y = base - altoBarra;

        // El valor más alto se pinta de naranja (el color de acento).
        ctx.fillStyle = dato.valor === valorMaximo ? '#EA580C' : '#1D4ED8';
        ctx.beginPath();
        if (typeof ctx.roundRect === 'function') {
          ctx.roundRect(x, y, anchoBarra, altoBarra, 6);
        } else {
          ctx.rect(x, y, anchoBarra, altoBarra);
        }
        ctx.fill();

        // Etiqueta del mes debajo de la línea de tierra
        ctx.fillStyle = '#475569';
        ctx.font = '600 13px Inter, system-ui, sans-serif';
        ctx.textAlign = 'center';
        ctx.fillText(dato.etiqueta, x + anchoBarra / 2, base + 20);

        // Número sobre la barra (aparece cuando ya tiene algo de altura)
        if (p > 0.05) {
          ctx.fillStyle = '#0F172A';
          ctx.font = '600 14px Inter, system-ui, sans-serif';
          ctx.fillText(String(dato.valor), x + anchoBarra / 2, y - 8);
        }
      });
    }

    /* ---------- 3. Animación con requestAnimationFrame ---------- */
    function bucle(t) {
      if (pausado || !visible) {
        corriendo = false;
        return;
      }
      const transcurrido = (t - inicio) % CICLO;
      const progreso = Math.min(1, transcurrido / DURACION);
      dibujar(progreso);
      rafId = requestAnimationFrame(bucle);
    }

    function arrancar() {
      if (corriendo || pausado || !visible || mqMovimiento.matches) return;
      corriendo = true;
      rafId = requestAnimationFrame(bucle);
    }

    function detener() {
      if (rafId !== null) cancelAnimationFrame(rafId);
      rafId = null;
      corriendo = false;
    }

    /* ---------- 4. Botón de pausa ---------- */
    botonPausa.addEventListener('click', () => {
      pausado = !pausado;
      botonPausa.textContent = pausado ? 'Reanudar animación' : 'Pausar animación';

      if (pausado) {
        pausadoEn = performance.now();
        detener();
      } else {
        // Corremos el inicio para continuar donde quedó, no desde cero.
        inicio += performance.now() - pausadoEn;
        arrancar();
      }
    });

    /* ---------- 5. Movimiento reducido ---------- */
    function aplicarMovimiento() {
      if (mqMovimiento.matches) {
        detener();
        botonPausa.disabled = true;
        botonPausa.textContent = 'Animación desactivada (movimiento reducido)';
        dibujar(1); // estado final, quieto
      } else {
        botonPausa.disabled = false;
        botonPausa.textContent = pausado ? 'Reanudar animación' : 'Pausar animación';
        arrancar();
      }
    }
    mqMovimiento.addEventListener('change', aplicarMovimiento);

    /* ---------- 6. Redimensionado y visibilidad ----------
       ResizeObserver avisa cuando cambia el tamaño del elemento (por ejemplo,
       al pasar de una columna a dos). El IntersectionObserver avisa si el
       gráfico está en pantalla: si no lo está, no gastamos cuadros. */
    if ('ResizeObserver' in window) {
      new ResizeObserver(() => ajustarTamano()).observe(lienzo);
    } else {
      window.addEventListener('resize', ajustarTamano);
    }

    const observador = new IntersectionObserver(
      (entradas) => {
        visible = entradas[0].isIntersecting;
        if (visible) {
          arrancar();
        } else {
          detener();
        }
      },
      { threshold: 0.25 }
    );
    observador.observe(lienzo);

    // Primer dibujo y estado inicial del botón.
    ajustarTamano();
    aplicarMovimiento();
  }
}
