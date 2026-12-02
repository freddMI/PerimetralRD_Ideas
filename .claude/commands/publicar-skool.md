---
description: Publica en Skool (🎯 Misiones) los Fun Facts de una nota de voz, con revisión previa. Uso: /publicar-skool [ruta del audio]
argument-hint: [ruta del audio]
---

Ejecuta este proceso con el audio: $ARGUMENTS

Si no se pasó ruta, usa los audios de `contenido/Skool/Audios/` (.mp3, .m4a, .wav) como un solo conjunto, en orden de nombre, y dime cuáles elegiste antes de transcribir. Si la carpeta no tiene audios, dilo y detente.

1. **Redactar.** Usa el agente `publicar_mision_skool` solo hasta su paso 4 (transcribir, extraer Fun Facts, redactar con `VOICE.md` y guardar en `contenido/Skool/Borrador/`). Dile que NO publique todavía.
2. **Revisar.** Pasa al agente `revisor_post_skool` las rutas de la transcripción y del borrador (Revisión A). Si devuelve NO PASA, corrige solo lo que señala, vuelve a revisar una vez y, si sigue en NO PASA, enséñame los fallos y detente.
3. **Aprobación.** Muéstrame el texto, el veredicto del revisor (con sus AVISOS) y la categoría 🎯 Misiones. Espera mi "sí" en el chat.
4. **Publicar.** Reanuda al agente `publicar_mision_skool` con mi sí para que escriba el texto en el editor de Skool (sin pulsar Post). Guarda el snapshot del editor y pásalo al revisor con el borrador aprobado (Revisión B). Si devuelve NO PASA, no publiques.
5. **Pulsar Post.** Un hook me pedirá confirmar este clic; es normal. Después verifica en la captura que quedó en 🎯 Misiones.
6. **Archivar.** Mueve el borrador y la transcripción a `contenido/Skool/Publicado/` y reporta el texto publicado, el veredicto de ambas revisiones y las rutas.
