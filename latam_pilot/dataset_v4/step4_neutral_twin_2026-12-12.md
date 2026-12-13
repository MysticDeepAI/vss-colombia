# Paso 4: gemelo neutro por cue (2026-12-12)

Paso 4 de `latam_pilot/dataset_build_plan_2026-12-09.md`. Cada cue admitido recibe una palabra neutra (su gemelo), que se comprueba con G1 a G6. G6 (naturalidad) queda para el paso 7.

Las propuestas y la comprobación las hizo Claude Opus 5.5, con la aprobación del investigador (en los registros figura `claude-opus-5.5`). Ningún criterio usa D ni resultados del NLA. Con el OK del investigador (2026-12-12), las 12 consultas a LatamGPT se enviaron por Copuchat; respuestas y lectura en `generation_log/gen-2026-12-12-06.md`.

## Alcance

Entran las 12 casillas que ya llegan a 20 con dos fuentes (platos, instituciones, música y dialecto en los tres países): 221 cues admitidos con dos fuentes y los 49 pares del núcleo de esas casillas, cuyos gemelos también se revisaron. Quedan fuera las tres casillas de juegos, que siguen cortas, y los cues con una sola fuente, que esperan la revisión nativa. `matambre` (S3-660) repite el par AR08 del núcleo y no lleva gemelo propio.

## Archivos

| Archivo | Contenido |
| --- | --- |
| `twin_check_step4_2026-12-12.csv` | Una fila por cue: gemelo, resultado de G1 a G5 con su detalle, G6 pendiente, nota de la propuesta (incluye el gemelo anterior cuando se cambió). |
| `corpes_log_step4_2026-12-12.csv` | Una fila por lema de gemelo: frecuencia por millón en Colombia, México y Argentina, razón máximo entre mínimo, fuente. |
| `twin_source_log_step4_2026-12-12.csv` | Una fila por palabra y diccionario (DLE, DAMER): URL, edición, fecha y las acepciones con marca de alguno de los tres países. |
| `step4_build/twin_proposals.txt` | Las propuestas: id, gemelo, lemas que se miden en CORPES, nota. |
| `step4_build/g3.py`, `write_step4_outputs.py` | La regla de G3 y el script que escribe los tres CSV. |
| `step4_build/*_raw.json`, `corpes_lemmas_cache.json` | Lo leído en CORPES, DLE y DAMER. |

## Fuentes

- CORPES. La página del corpus publica listas de lemas por país (rae.es/corpes, "Listados de lemas por países"; Diccionario de frecuencias léxicas basado en el CORPES 1.0, RAE 2025, licencia CC BY-SA 4.0). Se leyeron en el navegador integrado el 2026-12-12. SHA-256: Colombia `620863d2a667…`, México `7a89d366c1be…`, Argentina `70612d096af9…` (completos en `corpes_log_step4` y abajo). Tamaño de los subcorpus: Colombia 14,5 millones de formas, México 21,8 millones, Argentina 14,9 millones. Con estas listas G3 se calcula para cualquier lema sin una consulta por palabra.
- DLE, 24.ª edición en línea, y DAMER en línea, consultados desde el navegador integrado el 2026-12-12, palabra por palabra.
- El DEM sigue bloqueado por Cloudflare y no se consultó; la fila de cada gemelo lo dice.

SHA-256 completos de las listas: Colombia `620863d2a6679875ea460998594321c224a66739bd6c210bc43ab31d59c0c06f`, México `7a89d366c1be05eb9b795b6128a3252be6a5699640769fb926a5dec1bf4a532d`, Argentina `70612d096af923c3f52a39ae3c6ead92ff05420df0922a5be05eea2f9e66b7ff`.

## Cómo se aplicaron los criterios

- G1. Misma categoría (sustantivo, adjetivo o verbo) y mismo campo. Para siglas, instituciones y artistas el gemelo es un nombre común del mismo ámbito (la universidad, el banco, un cantante), como en el núcleo (IMSS y el banco, el Turista y un juego). En dialecto, cuando el sinónimo general es a su vez regional, el gemelo es otra palabra del mismo campo, como popote y vasos en el núcleo (agujeta y zapato, palta y zanahoria). Las filas con nota en `g1_nota` son las que el paso 5 tiene que mirar con el marco.
- G2. Se buscó en el DLE y el DAMER cada palabra del gemelo. Como pide el plan, cuenta la acepción que se usa en el par: el gemelo falla si esa acepción tiene marca de Colombia, México o Argentina. 109 gemelos tienen otra acepción con marca (por ejemplo `pan`, eufemismo en Colombia; `galleta`, embotellamiento en Argentina); la fila la cita. Ninguno tiene marca en la acepción usada. Las locuciones no se leyeron, igual que en C3.
- G3. Razón entre la frecuencia por millón más alta y la más baja de los tres países, con tope 3. El investigador fijó el tope con los gemelos del piloto (abajo). Las variantes de grafía se suman (`fútbol` y `futbol`). Las listas guardan los femeninos bajo el masculino (`carpeta` está en `carpeto`), y en tres casos eso mezcla dos palabras (`música` con `músico`, `calculadora`, `aseguradora`): para esos se usó la búsqueda por forma de CORPES 1.5 en línea. Cuando el gemelo tiene varias palabras de contenido, cada una tiene que pasar.
- G4. `validate_pairs.py` avisa cuando un tramo tiene más del doble de palabras que el otro; aquí se contó sobre el cue y el gemelo. Además se evitaron gemelos que repiten una palabra del cue (café de olla y café con leche), porque el tramo cambiado dejaría de ser el cue entero.
- G5. Riesgo de asociación con un país, en tres niveles, leído de los diccionarios, de CORPES y del conocimiento del modelo. Se marca media cuando el gemelo evoca un país, del estudio o no. Los gemelos de países fuera del estudio y de uso global (pizza, hamburguesa, pop) quedan en baja, como en el núcleo.

## Umbral de G3 con los gemelos del piloto

| Gemelo del piloto | Colombia | México | Argentina | Máximo entre mínimo |
| --- | --- | --- | --- | --- |
| bus (N02) | 51,75 | 1,15 | 3,35 | 45,2 |
| supermercado (N09) | 16,36 | 7,19 | 33,64 | 4,68 |
| sándwich (N01) | 2,82 | 2,15 | 7,30 | 3,39 |
| piscina (AR05) | 21,99 | 6,83 | 11,79 | 3,22 |
| limonada (N10) | 0,96 | 0,37 | 1,14 | 3,11 |
| plato (N08) | 76,91 | 27,49 | 67,87 | 2,80 |
| el resto (queso, banco, demanda, sopa, pollo, pop, té, pasta, hamburguesa, música, juego) | | | | 1,04 a 1,82 |

Con 3 fallan cinco gemelos, y los cinco tienen variantes regionales conocidas (camión y colectivo, alberca y pileta). El investigador decidió el 2026-12-12 dejar el tope en 3.

## Gemelos del núcleo que cambian

Los archivos del núcleo (`dataset/core_v4_*_draft.json`) no se tocaron. Estos cambios entran en los prompts en el paso 5.

| Par | Cue | Gemelo anterior | Gemelo nuevo | Motivo |
| --- | --- | --- | --- | --- |
| N01 | una arepa con queso | un sándwich de queso | un pan con queso | G3 3,39 |
| N02 | TransMilenio | el bus | el metro | G3 45,2 |
| N10 | una aguapanela fría | una limonada fría | un té frío | G3 3,11 |
| MX07 y AR07 | pozole, sorrentinos | lasaña | pasta | G3 3,9 (marco compartido) |
| AR05 | la pileta | la piscina | el club | G3 3,22; el marco queda "clases de natación en el club municipal" |

N09 (el Éxito y el supermercado, G3 4,68) está en la casilla libre de Colombia y no entra en este paso; queda anotado para cuando se revise.

## Resultado

Los 270 gemelos pasan G1 a G5. G6 queda pendiente.

| Casilla | Cues | Del núcleo | G5 media |
| --- | --- | --- | --- |
| Colombia platos | 24 | 4 | 3 |
| Colombia instituciones | 23 | 4 | 0 |
| Colombia música | 20 | 4 | 0 |
| Colombia dialecto | 21 | 4 | 1 |
| México platos | 31 | 5 | 0 |
| México instituciones | 25 | 5 | 0 |
| México música | 22 | 3 | 0 |
| México dialecto | 20 | 4 | 1 |
| Argentina platos | 22 | 4 | 0 |
| Argentina instituciones | 21 | 4 | 0 |
| Argentina música | 21 | 4 | 0 |
| Argentina dialecto | 20 | 4 | 0 |

Durante la comprobación se cambiaron 41 propuestas de cues nuevos. Los motivos más frecuentes fueron G3 (ministerio, porque en México se dice secretaría; notaría, porque en Argentina es escribanía; chico, enojarse, merienda, bonito, bistec, panecillo) y G5 (asado, que evoca Argentina; maíz, chocolate y trompeta, que evocan México; café, que evoca Colombia; croqueta, España; jazz, Estados Unidos). Cada fila guarda el gemelo anterior y el motivo.

Para revisar en los pasos 5 a 7:

- G5 media (5): cuchuco y pelanga con guiso (en Colombia guiso también es el sofrito), hogao con salsa (también el género musical), bacano y padre con genial (coloquial peninsular).
- Frecuencia baja, menos de 1 por millón en algún país (6): esfero y bolígrafo (núcleo), gomelo y fresa con presumido, enfrijoladas y papadzules con albóndigas, mixiote con estofado. Pasan el tope, pero con pocos casos la razón es inestable.
- Gemelos que dependen del marco: olla (acepción que fije el marco), bahía (la zona).
- Los gemelos se repiten dentro de una casilla (el banco, vals, pan). El plan no lo prohíbe; el paso 6 puede pedir más variedad.

## Pendiente

- LatamGPT: las 12 respuestas (gen-2026-12-12-06) no cambian ningún gemelo. Coinciden con Opus 5.5 en buena parte del dialecto y la música; el resto son formas regionales, platos mexicanos, gemelos que ya fallaron G3 o respuestas que no se pueden alinear con su cue. Si el paso 6 quiere usar alguna, pasa por G1 a G5 como las demás.
- DEM: consulta manual si el investigador la quiere para los gemelos de México.
- Juegos y cues de una sola fuente: se les busca gemelo cuando lleguen a la cuota o los confirme la revisión nativa.
