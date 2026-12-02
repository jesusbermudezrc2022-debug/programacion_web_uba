"""Lee un trace de Chromium y muestra los tiempos de la navegación.

Uso:  python scripts/leer_trace.py <ruta-al-trace.json[.gz]>
"""
import gzip
import json
import sys


def cargar(ruta):
    with gzip.open(ruta, "rb") as f:
        datos = json.loads(f.read().decode("utf-8"))
    return datos["traceEvents"] if isinstance(datos, dict) else datos


def main():
    ruta = sys.argv[1]
    eventos = cargar(ruta)

    marcadores = [
        "navigationStart", "fetchStart", "responseEnd", "domLoading",
        "domInteractive", "domContentLoadedEventStart", "domContentLoadedEventEnd",
        "domComplete",
    ]
    sel = sorted((e for e in eventos if e["name"] in marcadores), key=lambda e: e["ts"])
    if not sel:
        print("No hay marcadores de navegación en el trace.")
        return

    # Dos navigationStart seguidos = about:blank seguido de la página real.
    # Arrancamos desde el último navigationStart (la página que nos importa).
    arranques = [e["ts"] for e in sel if e["name"] == "navigationStart"]
    base = arranques[-1]
    print("Marcadores respecto del último navigationStart:")
    for e in sel:
        dt = (e["ts"] - base) / 1000
        if dt < -1:
            continue
        print(f"  {e['name']:32s} +{dt:8.1f} ms")

    # Peso de la red visto por el trace
    peticiones = [e for e in eventos if e["name"] == "ResourceFinish"]
    print(f"\nPeticiones de red registradas: {len(peticiones)}")

    # ¿Se pintó algo? (si no hay eventos de pintado, el navegador no compuso frames)
    pintados = [e["name"] for e in eventos if "Paint" in e["name"] or e["name"] in ("DrawFrames", "CompositeLayers")]
    print(f"Eventos de pintado: {len(pintados)}")


if __name__ == "__main__":
    main()
