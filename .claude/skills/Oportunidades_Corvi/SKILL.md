---
name: Oportunidades_Corvi
description: Revisa los principales medios de República Dominicana, extrae las noticias de proyectos de construcción (hoteles, clínicas, centros comerciales, edificios, torres, acueductos, alcantarillados, plantas de tratamiento) y entrega un informe con los datos clave de cada proyecto y su fuente. Úsalo siempre que Freddy pida oportunidades para CORVI, noticias del sector construcción, proyectos nuevos, obras anunciadas o licitadas, "qué se está construyendo", seguimiento de obras o prospección de proyectos donde se use tubería, aunque no diga "skill".
---

# Oportunidades CORVI: noticias de construcción en RD

Convierte la prensa dominicana en una lista de proyectos que el equipo comercial de CORVI puede seguir. CORVI fabrica y distribuye tubería y accesorios plásticos (PVC, HDPE, PP-R, CPVC, Schedule 80), así que un proyecto es oportunidad cuando mueve agua, drenaje o instalaciones en una obra.

## Alcance

- Periodo: últimos 30 días contados desde hoy, salvo que Freddy indique otro rango.
- Tipos de proyecto: hoteles y resorts, clínicas y hospitales, centros comerciales, edificios y torres, residenciales, acueductos, alcantarillados y plantas de tratamiento, drenaje pluvial y riego. Descarta noticias sin una obra concreta (opiniones, cifras macro, estadísticas sin proyecto).
- Medios base: Listín Diario, Diario Libre, El Dinero, El Caribe, Hoy, Acento, N Digital, El Nuevo Diario, DR1 (inglés) e inmobiliario.do (https://inmobiliario.do/, periódico del sector inmobiliario y de la construcción). Si Freddy da otra lista, úsala en su lugar.
- Portales oficiales: Compras Dominicanas (Dirección General de Contratación Pública, comprasdominicana.gov.do), MOPC, INAPA, CAASD, CORAASAN y CORAAPLATA. Sirven para licitaciones y adjudicaciones; ahí el dato viene del organismo, no de la prensa. Si un portal no carga o no muestra datos sin sesión, anótalo en "Por confirmar" y sigue.
- Licitaciones adjudicadas: usan un rango propio de últimos 60 días (no 30), porque las adjudicaciones tardan en reportarse. Aplica a portales oficiales y a notas de prensa sobre adjudicaciones. La fecha que cuenta es la de la adjudicación, no la de la convocatoria.

## Cómo trabajar

1. Carga `WebSearch` y `WebFetch` con ToolSearch si están diferidos.
2. Combina dos vías. WebSearch no filtra por fecha y devuelve mucho material viejo, así que no dependas solo de ella:
   - Abre con `WebFetch` la portada o la sección de economía/país/inmobiliario de cada medio; es lo que da notas con fecha dentro del rango.
   - Complementa con búsquedas dirigidas por tipo y mes (por ejemplo "primer palazo hotel noviembre 2026", "acueducto INAPA licitación"). Descarta lo que salga fuera del rango.
   Si una URL de sección da 404, anótalo y sigue con búsqueda.
3. Abre cada nota candidata con `WebFetch` y extrae los datos del texto. Un titular solo no basta: el monto, el promotor y la fase suelen estar en el cuerpo.
4. Verifica la fecha de publicación. Si queda fuera del rango, descarta.
5. Si el mismo proyecto sale en varios medios, haz una sola entrada y lista todas las fuentes.
6. Si un medio no carga (paywall, bloqueo), dilo en el informe; no lo rellenes con memoria.
7. Medios fuera de la lista base (por ejemplo Revista Mercado) sirven como fuente si la nota está en rango; márcalos como "fuera de lista base".
8. Obras inauguradas o remodelaciones entran a la tabla, al final, porque indican quién construye; los anuncios fuera de rango van solo a "Por confirmar".
9. Si hay pocos proyectos, dilo tal cual. Es mejor un informe corto y verificado que relleno. La búsqueda es de cobertura parcial: no afirmes que no existen más proyectos.

## Datos por proyecto

Solo lo que dice la nota. Si un dato no aparece, escribe "No indicado". Nunca inventes ni completes montos, nombres o fechas.

- Proyecto y tipo
- Ubicación (provincia/municipio)
- Promotor y contratista
- Monto, con moneda y unidad tal como lo publica la nota (US$ 120 millones, RD$ 3,500 millones)
- Fase y fechas (anunciado, licitación, adjudicado, en construcción, inauguración; inicio/fin). Si está adjudicado, incluye empresa adjudicataria y fecha de adjudicación: es el contratista al que CORVI puede llegar.
- Relevancia para CORVI: una línea abierta sobre por qué el proyecto puede interesar a CORVI, sin atarla a una línea de producto ni nombrar materiales (PVC, HDPE, etc.). Es inferencia, no dato de la nota: márcala con "(inferido)".
- Fuente: medio, fecha y URL

## Entrega

Guarda en `contenido/Oportunidades/AAAA-MM-DD.md` (fecha de hoy; crea la carpeta si no existe). Estructura:

```
# Oportunidades CORVI, [rango de fechas]

Resumen: N proyectos; medios revisados: lista con cuáles dieron resultados y cuáles no. Una o dos líneas con lo más relevante (mayor monto, obras en fase de licitación).

| # | Proyecto | Tipo | Ubicación | Promotor / Contratista | Monto | Fase y fechas | Relevancia CORVI | Fuente |

## Por confirmar
Datos no indicados, medios que no cargaron y notas dudosas.
```

Ordena por fase: primero licitación, adjudicado o por iniciar (aún no compran), luego en construcción, al final inauguradas. Una obra en licitación es más accionable que una inaugurada.

En el chat entrega solo el resumen de dos líneas, la ruta del archivo y lo pendiente por confirmar. Responde en español, directo y sin lenguaje publicitario.
