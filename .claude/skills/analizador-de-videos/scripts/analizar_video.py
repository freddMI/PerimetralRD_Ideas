#!/usr/bin/env python3
"""Analiza un vídeo con la API de Gemini y imprime el resultado en texto.

Uso: python3 analizar_video.py RUTA_DEL_VIDEO [--modelo MODELO] [--contexto "texto"]
La clave se lee de GEMINI_API_KEY en el .env de la raíz del proyecto (nunca por argumento).
"""
import argparse
import os
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

MODELO_POR_DEFECTO = "gemini-3.8-flash"

PROMPT = """Analiza este vídeo y responde en español, con estas tres secciones y estos títulos exactos.

## 1. Qué pasa en el vídeo
Describe en orden cronológico escenas, personas, objetos, texto en pantalla y música o sonido relevante. Indica marcas de tiempo (mm:ss). Duración aproximada al inicio.

## 2. Transcripción del audio
Transcribe todo lo que se dice, con marcas de tiempo (mm:ss) y distinguiendo hablantes si hay más de uno. Si no hay voz, escribe "Sin voz". Si una parte no se entiende, escribe [inaudible]; no inventes palabras.

## 3. Valoración de marketing
- Qué funciona (con la marca de tiempo o el elemento concreto que lo justifica).
- Qué no funciona (con la marca de tiempo o el elemento concreto).
- Gancho de los primeros 3 segundos, claridad del mensaje, llamado a la acción, branding, ritmo, calidad de audio e imagen, y subtítulos.
- Una sola recomendación prioritaria para mejorarlo.

Reglas: sin emojis, sin lenguaje publicitario, solo lo que se ve y se oye. Si algo no se puede determinar, dilo en vez de suponerlo."""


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
    ap = argparse.ArgumentParser(description="Analiza un vídeo con Gemini.")
    ap.add_argument("video", help="Ruta del archivo de vídeo")
    ap.add_argument("--modelo", default=None, help=f"Modelo (por defecto {MODELO_POR_DEFECTO})")
    ap.add_argument("--contexto", default="", help="Contexto opcional (marca, objetivo, canal)")
    args = ap.parse_args()

    video = Path(args.video).expanduser()
    if not video.is_file():
        sys.exit(f"ERROR: no existe el archivo: {video}")

    env = leer_env(Path(__file__).resolve().parent)
    clave = env.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not clave:
        sys.exit("ERROR: falta GEMINI_API_KEY. Agrégala al archivo .env en la raíz del proyecto "
                 "(línea: GEMINI_API_KEY=tu_clave).")

    try:
        from google import genai
    except ImportError:
        sys.exit("ERROR: falta google-genai. Ejecuta: python3 -m pip install --user google-genai")

    modelo = args.modelo or env.get("GEMINI_MODEL") or MODELO_POR_DEFECTO
    client = genai.Client(api_key=clave)

    print(f"Subiendo {video.name} ({video.stat().st_size / 1e6:.1f} MB)...", file=sys.stderr)
    archivo = client.files.upload(file=str(video))
    try:
        while getattr(archivo.state, "name", str(archivo.state)) == "PROCESSING":
            time.sleep(3)
            archivo = client.files.get(name=archivo.name)
        estado = getattr(archivo.state, "name", str(archivo.state))
        if estado != "ACTIVE":
            sys.exit(f"ERROR: Gemini no pudo procesar el vídeo (estado: {estado}).")

        prompt = PROMPT
        if args.contexto:
            prompt += f"\n\nContexto del vídeo: {args.contexto}"
        print(f"Analizando con {modelo}...", file=sys.stderr)
        respuesta = client.models.generate_content(model=modelo, contents=[archivo, prompt])
        print(respuesta.text or "ERROR: Gemini devolvió una respuesta vacía.")
    finally:
        try:
            client.files.delete(name=archivo.name)
        except Exception:
            pass


if __name__ == "__main__":
    main()
