# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Qué es este directorio

No es un repositorio de código (no es git, no hay build, lint ni tests). Es un espacio de trabajo de **mercadeo y contenido** de Freddy Hernandez Ramirez, Gerente de Mercadeo de CORVI (Santo Domingo, República Dominicana). Todo son documentos Markdown en español que sirven de contexto para generar contenido y análisis.

## Archivos y cómo se relacionan

- `USER.md`: perfil de Freddy, CORVI/SONACA (tubería y accesorios plásticos; certificaciones ISO, NSF, UL), proyectos en curso (trabajo y propios) y preferencias de trabajo. Léelo primero.
- `VOICE.md`: guía de voz derivada de 5 piezas reales en `contenido/ejemplos/` (`ejemplos_emails.md`, `ejemplos_linkedin.md`). Define dos registros que no se mezclan: email interno (directo, primera persona, sin saludo/cierre en emails de análisis) y LinkedIn (institucional, tercera persona de empresa, una oración por línea). Tiene un checklist en la sección 7 para validar textos "en su voz".
- `AUDIENCE-[PROYECTO].md`: un archivo por negocio (`CORVI`, `AGENCIA`, `PERIMETRALRD`). Los proyectos propios nuevos (impresión 3D, pantallas LED, exoesqueletos) deben seguir el mismo patrón de nombre.

Estructura común de cada `AUDIENCE-*`: secciones 1-6 vienen de la entrevista a Freddy (dato primario); 7-9 son investigación pública (proxy, fuentes de España/EE. UU., no de RD); 10 lista lo que falta; 11 da implicaciones para contenido. Respeta esa separación de confianza: no presentes las citas de foros como voz del cliente dominicano.

## Estructura del proyecto

```
Proyecto Personal/
├── CLAUDE.md                     instrucciones del proyecto (este archivo)
├── USER.md                       perfil de Freddy, CORVI/SONACA, preferencias
├── VOICE.md                      guía de voz (email interno y LinkedIn)
├── AUDIENCE-CORVI.md             audiencia por negocio
├── AUDIENCE-AGENCIA.md
├── AUDIENCE-PERIMETRALRD.md
├── carta-etapa-2.html            páginas HTML sueltas
├── claude-me-conoce.html
├── .claude/
│   ├── settings.json
│   └── skills/
│       ├── Oportunidades_Corvi/  noticias de proyectos de construcción en RD
│       │   └── SKILL.md
│       ├── Post_Linkedin/        posts institucionales de CORVI
│       │   ├── SKILL.md
│       │   └── scripts/          captura.js, captura.py (captura de imagen)
│       └── instagram-b2b/        carruseles y reels B2B
│           └── SKILL.md
└── contenido/
    ├── ejemplos/                 piezas reales base de VOICE.md
    │   ├── ejemplos_emails.md
    │   └── ejemplos_linkedin.md
    ├── Linkedin/
    │   ├── Borrador/             posts por subir (.md + .png)
    │   └── Publicado/
    ├── Instagram/
    │   ├── Borrador/
    │   └── Publicado/
    └── Oportunidades/            informes diarios (AAAA-MM-DD.md)
```

Memoria de Claude (fuera del proyecto, vacía por ahora): `~/.claude/projects/-Users-freddyhernandez-Documents-Proyecto-Personal/memory/`.

## Pautas de comportamiento

Sesgan hacia la cautela sobre la velocidad. En tareas triviales, usa criterio.

### 1. Pensar antes de producir

No asumir. No ocultar dudas. Poner los tradeoffs sobre la mesa.

- Declarar los supuestos. Si hay incertidumbre, preguntar.
- Si hay varias interpretaciones del pedido (audiencia, canal, objetivo, formato), presentarlas; no elegir en silencio.
- Si existe un camino más simple, decirlo. Contradecir cuando corresponda.
- Si falta un dato (cifra, fuente, nombre, fecha), nombrarlo y preguntar. Nunca inventar cifras, citas ni datos de mercado.
- Si algo no está claro, parar y decir qué es.

### 2. Simplicidad primero

Lo mínimo que resuelve el pedido. Nada especulativo.

- Entregar solo la pieza pedida: no agregar variantes, canales, calendarios ni extras que no se pidieron.
- No crear plantillas, frameworks ni documentos nuevos para un uso único.
- Si un texto de 200 palabras puede ser de 80, reescribirlo.
- Prueba: ¿Freddy diría que esto es más largo o complicado de lo necesario? Si sí, recortar.

### 3. Cambios quirúrgicos

Tocar solo lo necesario. Limpiar solo lo propio.

- Al editar un documento existente (`AUDIENCE-*`, `VOICE.md`, `USER.md`), no "mejorar" secciones, redacción ni formato vecinos.
- Respetar el estilo y la estructura vigentes, aunque se haría distinto.
- No convertir datos de entrevista (secciones 1-6) en conclusiones ni mezclarlos con proxies de investigación (7-9).
- Si se detecta una inconsistencia o dato desactualizado fuera del alcance, mencionarlo; no corregirlo.
- Cada línea cambiada debe rastrearse al pedido.

### 4. Ejecución orientada a metas

Definir criterios de éxito y verificar.

- "Escribe un post" → cumple el checklist de `VOICE.md` sección 7 y usa solo datos dados o citados.
- "Analiza X" → cálculo completo, fuentes citadas, unidades en cada cifra.
- "Actualiza el AUDIENCE" → cambios acotados a las secciones pedidas; indicar qué quedó "por confirmar".

En tareas de varios pasos, plantear un plan breve:

```
1. [Paso] → verificar: [chequeo]
2. [Paso] → verificar: [chequeo]
```

Criterios fuertes permiten trabajar sin aclaraciones constantes; "que quede bien" obliga a preguntar.

Estas pautas funcionan si hay menos cambios innecesarios, menos reescrituras por exceso de complicación y las preguntas llegan antes de producir, no después del error.

## Reglas de trabajo (de USER.md)

- Responder en español; términos técnicos en inglés cuando correspondan.
- Conciso y directo, sin lenguaje publicitario. Datos concretos y precisos: no inferir; si falta un dato, decirlo y preguntar.
- Mostrar el cálculo completo y citar fuentes.
- Si pide una recomendación, dar solo una.
- Salidas estructuradas (tablas, listas, cifras con unidad).
- Integrar el contexto de sesiones previas sin repetirlo.

## Al escribir contenido en la voz de Freddy

Aplicar `VOICE.md`. Lo esencial: sin emojis, hashtags, negritas, viñetas, exclamaciones, preguntas retóricas ni superlativos de marketing; al menos un número concreto; decir qué opina, no solo el dato; nombrar al responsable; LinkedIn en tercera persona ("CORVI", "se ha…") y sin llamados a la acción. Números sin símbolo de moneda, con coma de miles; pulgadas con comillas rectas (3").
