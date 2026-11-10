---
name: Post_Linkedin
description: Redacta posts de LinkedIn institucionales de CORVI en la voz de Freddy (tercera persona de empresa, una oración por línea, sin emojis ni hashtags) y los guarda en contenido/Linkedin. Úsalo siempre que el usuario pida un post, publicación, anuncio o texto para LinkedIn de CORVI o de otra empresa suya, aunque no diga "skill" ni "voz".
---

# Posts de LinkedIn en la voz de Freddy

Entrega un texto listo para pegar en LinkedIn. No publica vía API: redacta, guarda y ya.

## Antes de escribir

1. Lee `VOICE.md` (sección 1 registro LinkedIn, sección 6 "lo que nunca uso" y checklist de la sección 7) y el `AUDIENCE-*.md` de la empresa que corresponda.
2. Identifica: empresa, tema y el hecho a comunicar. Si falta alguno, pregunta en una sola tanda.
3. Pide cualquier cifra, norma, certificación, aliado, nombre o fecha que el post necesite y no tengas. Nunca los inventes.

## Estructura (de `VOICE.md`)

1. Gancho con el nombre de la empresa y el valor: "En CORVI seguimos innovando y…"
2. El hecho: alianza, tecnología o llegada al país.
3. Prueba: certificaciones, aliados, cifra de personas o proyectos.
4. Peso del momento, sin adjetivos exagerados.
5. Proceso de apoyo (capacitación, asistencia), si aplica.
6. Cierre con disponibilidad práctica.

## Reglas de estilo

- Sujeto: la empresa ("CORVI", "se ha…", "seguimos…"). Nunca "yo" ni "nosotros".
- Una oración por línea, cada una en su renglón. Total de 6 a 7 líneas.
- Al menos un número concreto. Números sin símbolo de moneda y con coma de miles; pulgadas con comillas rectas (3").
- Con tildes y ortografía cuidada.
- Sin emojis, hashtags, negritas, viñetas, exclamaciones, preguntas retóricas, menciones (@) ni llamados a la acción ("Comparte", "Contáctanos").
- Sin superlativos de marketing ("líder", "el mejor", "revolucionario", "orgullosos de anunciar").
- El cierre es disponibilidad práctica, no una pregunta.

## Captura de la web mencionada

Si el post habla de una herramienta, empresa o web identificable (por ejemplo un aliado, un software o una feria):

1. Busca la página web que mejor encaje con el contenido del post (la página del producto, alianza o anuncio concreto, no solo la portada, si existe). Si hay duda entre varias, o no la encuentras, pregunta; no adivines la URL.
2. Ejecuta la captura desde la raíz del proyecto, guardándola junto al borrador y con el mismo nombre:

```bash
node .claude/skills/Post_Linkedin/scripts/captura.js <url> contenido/Linkedin/Borrador/AAAA-MM-DD-tema.png
```

3. Si el comando falla, dilo y deja la URL en "Por confirmar"; no inventes la imagen.
4. Anota en el borrador la URL usada, para que Freddy la valide.

## Entrega

Guarda el texto en `contenido/Linkedin/Borrador/AAAA-MM-DD-tema.md`. Contenido: el post, y debajo una lista "Por confirmar" con los datos que Freddy debe validar. Antes de entregar, repasa el checklist de `VOICE.md` sección 7. En el chat, resume solo lo pendiente de confirmar.
