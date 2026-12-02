---
name: analizador-de-videos
description: Analiza un archivo de vídeo con la API de Gemini y entrega qué pasa en el vídeo, la transcripción del audio y una valoración de marketing (qué funciona y qué no). Úsalo siempre que Freddy dé la ruta de un vídeo y pida analizarlo, transcribirlo, revisarlo o valorarlo (reel, anuncio, video de producto, entrevista), aunque no diga "skill" ni "Gemini".
---

# Analizador de vídeos (Gemini)

Entrega un análisis en texto de un vídeo local. No edita ni publica nada.

## Requisitos

- Python 3 y la librería `google-genai`.
- Archivo `.env` en la raíz del proyecto con la línea `GEMINI_API_KEY=...`.

Nunca pidas la clave en el chat ni la imprimas. Si falta, dile a Freddy que la agregue al `.env` y detente.

## Proceso

1. Confirma la ruta del vídeo. Si no la dio, pídela. Verifica que existe.
2. Verifica la librería. Si no está, instálala:
   ```bash
   python3 -c "import google.genai" 2>/dev/null || python3 -m pip install --user google-genai
   ```
3. Ejecuta el script (desde la raíz del proyecto):
   ```bash
   python3 .claude/skills/analizador-de-videos/scripts/analizar_video.py "RUTA/DEL/VIDEO.mp4"
   ```
   Opcionales: `--contexto "marca, objetivo, canal"` si Freddy lo dio; `--modelo gemini-3.1-pro-preview` para más calidad. Por defecto usa `gemini-3.8-flash` (también se puede fijar con `GEMINI_MODEL` en el `.env`).
   Los vídeos largos tardan: usa timeout alto (600000 ms) o ejecútalo en segundo plano.
4. El script sube el vídeo, espera a que Gemini lo procese, pide el análisis, imprime el resultado en stdout y borra el archivo subido.
5. Guarda el resultado en la misma carpeta del vídeo (o en la que Freddy indique), en dos archivos:
   - `transcripcion.md`: solo la sección 2 (transcripción con marcas de tiempo).
   - `analisis video.md`: las secciones 1 y 3 (qué pasa y valoración de marketing).
   Cada archivo lleva al inicio el nombre del vídeo, la duración aproximada y la fuente ("Gemini, sin revisión manual"). Si ya existen en esa carpeta, pregunta antes de sobrescribirlos.
6. Entrega a Freddy el resultado en texto claro, con tres secciones: qué pasa, transcripción (con marcas de tiempo) y valoración de marketing, e indica dónde quedaron guardados los archivos. No resumas la transcripción ni agregues opiniones propias sin separarlas de lo que dijo Gemini.

## Errores comunes

- `falta GEMINI_API_KEY`: la clave no está en `.env` o la variable tiene otro nombre.
- `API key not valid` / 403: clave inválida o sin acceso al modelo.
- `no pudo procesar el vídeo`: formato no soportado; probar con .mp4 (H.264).
- 404 `no longer available`: Google retiró el modelo; elegir otro con `--modelo` o `GEMINI_MODEL` (los disponibles se listan con `client.models.list()`).
- 429: límite de cuota del plan de Gemini; esperar o cambiar de modelo.

## Notas

- El vídeo se envía a los servidores de Google. Si es confidencial (clientes, obras sin anunciar), avisar a Freddy antes de subirlo.
- La transcripción de Gemini puede fallar con nombres propios y términos técnicos (CORVI, SONACA, PVC, NSF); señalarlo si aparecen distorsionados.
