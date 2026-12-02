/* =========================================================================
   main.js — Formulario de contacto

   IMPORTANTE: no hay servidor. Este archivo solo simula el envío para poder
   practicar la validación. Nada de lo que se escribe aquí se guarda ni viaja
   a ningún lado.

   Se apoya en las reglas que ya están en el HTML (required, type="email",
   pattern, minlength y maxlength) y las consulta con checkValidity(), que es
   el mismo método del navegador.
   ========================================================================= */

const formulario = document.getElementById('form-contacto');

if (formulario) {
  const aviso = document.getElementById('aviso-exito');
  const campos = Array.from(formulario.querySelectorAll('input, textarea'));

  /* Marca un campo como válido o inválido con las clases de Bootstrap.
     Además pone o quita aria-invalid para que el lector de pantalla también
     se entere, más allá del color. */
  function revisarCampo(campo) {
    const valido = campo.checkValidity();
    campo.classList.toggle('is-valid', valido);
    campo.classList.toggle('is-invalid', !valido);

    if (valido) {
      campo.removeAttribute('aria-invalid');
    } else {
      campo.setAttribute('aria-invalid', 'true');
    }
    return valido;
  }

  formulario.addEventListener('submit', (evento) => {
    // Cortamos el envío real: esto es una simulación.
    evento.preventDefault();

    // was-validated es la clase que hace visible los mensajes de Bootstrap.
    formulario.classList.add('was-validated');

    // Revisamos todos los campos (no cortamos en el primero, así se ve el
    // estado completo del formulario).
    const estados = campos.map(revisarCampo);
    const posicionInvalida = estados.indexOf(false);

    if (posicionInvalida !== -1) {
      // Hay errores: no se envía nada y el foco va al primer campo mal.
      aviso.hidden = true;
      campos[posicionInvalida].focus();
      return;
    }

    // Todo bien: se "envía" (sin enviar) y se limpia el formulario.
    const nombre = document.getElementById('nombre').value.trim();
    aviso.textContent =
      `Gracias, ${nombre}. Este es un mensaje de prueba: no se guardó ni se envió ningún dato.`;
    aviso.hidden = false;

    formulario.reset();
    formulario.classList.remove('was-validated');
    campos.forEach((campo) => {
      campo.classList.remove('is-valid', 'is-invalid');
      campo.removeAttribute('aria-invalid');
    });
  });

  /* Si la persona corrige un campo después del primer intento, el estado se
     actualiza al escribir (solo de los campos que ya fueron revisados). */
  campos.forEach((campo) => {
    campo.addEventListener('input', () => {
      if (campo.classList.contains('is-valid') || campo.classList.contains('is-invalid')) {
        revisarCampo(campo);
      }
    });
  });
}
