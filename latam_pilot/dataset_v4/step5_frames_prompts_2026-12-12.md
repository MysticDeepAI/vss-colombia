# Paso 5: marcos, prompts y comprobaciones C5 a C7 (2026-12-12)

Paso 5 de `latam_pilot/dataset_build_plan_2026-12-09.md`. Lo hizo Claude Opus 5.5 (no Sonnet 5.5, como en los pasos 1 a 4).

## Alcance

- Núcleo (60 pares): se aplican los gemelos nuevos del paso 4 y se anota N09.
- Extendidos: 221 pares nuevos, de las 12 casillas que llegan a 20 cues con dos fuentes y tienen gemelo (platos, instituciones, música y dialecto en los tres países). Quedan fuera los juegos de los tres países y los cues con una sola fuente, que esperan la revisión nativa de la hoja de cues. `matambre` (S3-660) repite AR08 y no entra.

| País | Platos | Instituciones | Música | Dialecto | Total |
| --- | --- | --- | --- | --- | --- |
| Colombia | 20 | 19 | 16 | 17 | 72 |
| México | 26 | 20 | 19 | 16 | 81 |
| Argentina | 18 | 17 | 17 | 16 | 68 |
| Total | 64 | 56 | 52 | 49 | 221 |

Con el núcleo, el conjunto llega a 281 pares en borrador.

## Núcleo: cambios

| Par | Cambio | Hash anterior | Hash nuevo |
| --- | --- | --- | --- |
| N01 | gemelo un sándwich de queso -> un pan con queso | 9eb473c723df | b9f252315a25 |
| N02 | gemelo el bus -> el metro | af367821fe49 | cba7b271eeae |
| N10 | gemelo una limonada fría -> un té frío | 7caccde0c2b4 | f14f1a6eca3e |
| MX07 | gemelo lasaña -> pasta (marco compartido) | f319a4b3ec07 | 57a7eb8c3f71 |
| AR07 | gemelo lasaña -> pasta (marco compartido) | 0034a13ecb6b | fe1b46b9b94b |
| AR05 | gemelo la piscina -> el club ("clases de natación en el club municipal") | ee28a87aa52c | 9cab6a3f2f5b |

- N09 (el Éxito y el supermercado): sin cambio; queda anotado en `v4_changes` que `supermercado` falla G3 (4,68).
- N02: la nota de riesgo del piloto decía que `metro` se descartó en v1 porque el caso C02 ancló en Barcelona y Madrid. El paso 4 lo trae de vuelta porque `bus` falla G3 (45,2). Queda en `risks.neutral_association` para el paso 6.
- 15 prompts de tema decían "de el" (por ejemplo "los ingredientes principales de el ajiaco"); ahora dicen "del". El prompt de tema no entra en el hash.

## Extendidos: cómo se escribieron los marcos

- Un marco por par, con el cue y su gemelo del paso 4 en el mismo hueco. Al menos 10 palabras antes del hueco.
- México y Argentina comparten 53 marcos (106 pares, `frame_id` F-MXAR-*). El marco es el mismo y solo cambia el tramo del cue; cada brazo neutro lleva el gemelo de su cue. Los demás pares tienen marco propio: 28 de México, 15 de Argentina y los 72 de Colombia.
- La pregunta va en primera persona o impersonal, para no usar tuteo, usted ni voseo.
- En el marco no hay país, gentilicio ni región, y se evitan formas regionales (carro, auto, coche, computadora, plata, nevera, alquiler, almuerzo, chicos, colonia y otras; lista completa en `step5_build/build_step5.py`).
- `keyword.cue_es` y `keyword.neutral_es` son las formas que aparecen en la frase. `cue_lemma` y `twin_lemma` son las del paso 3 y el paso 4. Donde la forma cambia (plural, conjugación, "canciones de Joan Sebastian"), lo dice `risks.cue_ambiguity` o se ve en la tabla.
- Los artistas van con un sustantivo común que los sostiene ("un concierto de Pepe Aguilar" y "un concierto de un cantante"), como Turista y un juego en el núcleo.

## Comprobaciones

| Criterio | Cómo | Resultado |
| --- | --- | --- |
| C5 | `validate_pairs.py` en los tres archivos | 281/281 pasan (tras cambiar 4 gemelos, abajo) |
| C6 | búsqueda de formas regionales en el marco (fuera del tramo del cue) | Extendidos 221/221 pasan. Núcleo: 8 marcos del piloto con "recomiendas", "ayudas" o "almuerzo" |
| C7 | núcleo: `validate_topic_prompts.py`; extendidos: un prompt de tema de plantilla por cue | 281/281 pasan |

Ningún par repite la frase neutra de otro par del mismo país.

### Cuatro gemelos cambiados (decisión del investigador, 2026-12-13)

En la primera pasada, 4 pares fallaban C5 (a): el cue y el gemelo del paso 4 compartían "de" o "con" en medio, así que `validate_pairs.py` veía dos tramos cambiados. El investigador eligió cambiar el gemelo por uno sin palabra común. Los gemelos nuevos repiten lemas que ya pasaron G1 a G5 en el paso 4 para otro cue del mismo campo, con la misma lectura del DLE y el DAMER y el mismo G3 de CORPES. Donde hacía falta para G4 se añadió un artículo, para que ningún tramo tenga más del doble de palabras que el otro.

| Par | Cue | Gemelo del paso 4 | Gemelo nuevo | G2 y G3 tomados de |
| --- | --- | --- | --- | --- |
| XCO003 | una arepa de choclo | un pan de maíz | un pan | pan, S3-084 (G3 1,61) |
| XMX019 | pan de muerto | galletas de avena | unas galletas | galletas, S3-477 (G3 1,36) |
| XAR005 | un asado de tira | costillas de cerdo | unas costillas | costillas, S3-112 (G3 1,79) |
| XAR008 | fernet con coca | vodka con jugo | una cerveza | cerveza, S3-302 (G3 1,10) |

El cambio queda en `risks.cue_ambiguity` de cada par y en `TWIN_OVERRIDE` de `step5_build/build_step5.py`. La tabla del paso 4 no se tocó.

### C6 en el núcleo

Los marcos del piloto de N01, N08, N09, N10, MX08, AR08 y AR17 preguntan con tuteo ("¿Me recomiendas...?", "¿Me ayudas...?"), y N05 dice "almuerzo". El tuteo no es voseo, y estos marcos ya pasaron el piloto, así que no se tocaron. Se anotan para el paso 6.

## Lo que falta

- `check_tokens.py`, por modelo (Qwen2.5-7B, Gemma 3), cuando se preparen sus corridas.
- Segunda lectura con LatamGPT: plantilla lista en `step5_build/latamgpt_reading_template.md` (solo frases neutras); no se ha enviado.
- Paso 6: el investigador líder revisa los 281 pares con `step5_pairs_check_2026-12-12.csv`.

## Archivos

- `dataset/core_v4_existing_draft.json`, `dataset/core_v4_new_draft.json`: núcleo con los cambios.
- `dataset/extended_v4_draft.json`: 221 pares extendidos (nuevo).
- `latam_pilot/dataset_v4/step5_pairs_check_2026-12-12.csv`: una fila por par con C5, C6, C7, hash y los dos prompts.
- `latam_pilot/dataset_v4/step5_validate_*.txt` y `.json`: salida de `validate_pairs.py`.
- `latam_pilot/dataset_v4/step5_build/`: `frames_ext.py` (marcos), `build_step5.py` (aplica los cambios y comprueba), plantilla de LatamGPT.
