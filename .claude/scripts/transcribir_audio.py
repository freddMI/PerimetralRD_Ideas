#!/usr/bin/env python3
"""Transcribe uno o más audios con la API de Gemini y los imprime en texto.

Uso: python3 transcribir_audio.py AUDIO1 [AUDIO2 ...] [--modelo MODELO]
La clave se lee de GEMINI_API_KEY en el .env de la raíz del proyecto (nunca por argumento).
Salida: por cada audio, una línea "## nombre-del-archivo" y debajo la transcripción literal.
"""
import argparse
import os
import shutil
import sys
import tempfile
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

MODELO_POR_DEFECTO = "gemini-3.8-flash"
RESPALDO = ["gemini-flash-latest", "gemini-3.1-flash-lite"]  # si el principal falla por demanda o timeout

PROMPT = """Transcribe este audio en español, de forma literal.
Reglas: escribe solo lo que se dice, sin corregir, resumir ni agregar palabras. Mantén las tildes y la ñ.
Si una parte no se entiende, escribe [inaudible]. Si no hay voz, escribe "Sin voz".
Devuelve únicamente la transcripción, sin comentarios ni títulos."""


def leer_env(inicio: Path):
    """Busca .env subiendo desde el script hasta la raíz del proyecto."""
    for carpeta in [inicio, *inicio.parents]:
        archivo = carpeta / ".env"
        if archivo.is_file():
            valores = {}
            for linea in archivo.read_text(encoding="utf-8").splitlines():
                linea = linea.strip()
                if not linea or linea.startswith("#") or "=" not in linea:
                    continue
                clave, _, valor = linea.partition("=")
                clave = clave.strip()
                if clave.startswith("export "):
                    clave = clave[len("export "):].strip()
                valores[clave] = valor.strip().strip('"').strip("'")
            return valores
    return {}


def main():
    ap = argparse.ArgumentParser(description="Transcribe audios con Gemini.")
    ap.add_argument("audios", nargs="+", help="Ruta(s) de audio (.mp3, .m4a, .wav)")
    ap.add_argument("--modelo", default=None, help=f"Modelo (por defecto {MODELO_POR_DEFECTO})")
    args = ap.parse_args()

    rutas = [Path(a).expanduser() for a in args.audios]
    faltan = [str(r) for r in rutas if not r.is_file()]
    if faltan:
        sys.exit("ERROR: no existe(n): " + ", ".join(faltan))

    env = leer_env(Path(__file__).resolve().parent)
    clave = env.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not clave:
        sys.exit("ERROR: falta GEMINI_API_KEY. Agrégala al archivo .env en la raíz del proyecto.")

    try:
        from google import genai
    except ImportError:
        sys.exit("ERROR: falta google-genai. Ejecuta: python3 -m pip install --user google-genai")

    modelo = args.modelo or env.get("GEMINI_MODEL") or MODELO_POR_DEFECTO
    from google.genai import types
    client = genai.Client(api_key=clave, http_options=types.HttpOptions(timeout=60000))
    hubo_error = False

    for ruta in rutas:
        print(f"## {ruta.name}")
        archivo = None
        try:
            # Copia con nombre ASCII: los nombres con tilde ("grabación") rompen la subida.
            with tempfile.TemporaryDirectory() as tmp:
                copia = Path(tmp) / ("audio" + ruta.suffix.lower())
                shutil.copyfile(ruta, copia)
                archivo = client.files.upload(file=str(copia))
            limite = time.time() + 90
            while getattr(archivo.state, "name", str(archivo.state)) == "PROCESSING":
                if time.time() > limite:
                    raise RuntimeError("Gemini tardó más de 90 s en procesar el audio")
                time.sleep(2)
                archivo = client.files.get(name=archivo.name)
            estado = getattr(archivo.state, "name", str(archivo.state))
            if estado != "ACTIVE":
                raise RuntimeError(f"Gemini no pudo procesar el audio (estado: {estado})")
            texto, ultimo = "", None
            for ronda in range(2):  # el 503 por demanda suele ser pasajero: segunda ronda tras una pausa
                if ronda:
                    time.sleep(8)
                for m in [modelo] + [x for x in RESPALDO if x != modelo]:
                    try:
                        r = client.models.generate_content(model=m, contents=[archivo, PROMPT])
                        texto = (r.text or "").strip()
                        if texto:
                            break
                    except Exception as e:  # noqa: BLE001  (503, timeout...: probar el siguiente modelo)
                        ultimo = e
                if texto:
                    break
            if not texto:
                raise RuntimeError(str(ultimo) if ultimo else "respuesta vacía")
            print(texto)
        except Exception as e:  # noqa: BLE001
            hubo_error = True
            print(f"ERROR: {str(e).replace(clave, '***')[:300]}")
        finally:
            if archivo is not None:
                try:
                    client.files.delete(name=archivo.name)
                except Exception:
                    pass
        print()

    sys.exit(1 if hubo_error else 0)


if __name__ == "__main__":
    main()
