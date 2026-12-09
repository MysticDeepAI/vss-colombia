# Paso 3: comprobación de los cues (2026-12-09)

Paso 3 de `latam_pilot/dataset_build_plan_2026-12-09.md`, sobre los candidatos del paso 2 y las reservas del paso 1. Se trabaja por lotes; este informe se actualiza con cada lote. Los archivos congelados y los registros de los pasos 1 y 2 no se tocaron.

La comprobación la hizo Claude Opus 5.5 (no Sonnet 5.5, como dice el plan), con la aprobación del investigador. En los registros aparece como `claude-opus-5.5`. Ningún criterio usa D ni resultados del NLA. No se envió nada a LatamGPT ni a Copuchat en este paso.

## Archivos

| Archivo | Contenido |
| --- | --- |
| `cue_check_step3_2026-12-09.csv` | Una fila por candidato revisado: casilla, forma del cue, `proposed_by`, estado, número de fuentes de C2, motivo y lote. |
| `source_log_step3_2026-12-09.csv` | Una fila por consulta: fuente, URL, edición, fecha, cita copiada de la página y resultado (C2, C3 o ambos). |
| `step3_build/master_list.csv` | Los 633 candidatos de entrada (550 del paso 2 y 83 reservas del paso 1, sin repetidos por casilla) y los que se agregan en este paso. `master_list.py` la regenera. |
| `step3_build/decisions_*.py` | Las decisiones de cada lote, con sus citas. |
| `step3_build/write_step3_outputs.py` | Escribe los dos CSV y la tabla de cobertura. |

## Cómo se aplicaron los criterios

- **C2.** Hacen falta dos fuentes escritas distintas que ubiquen el cue en el país. Cuenta la fuente de la que salió el candidato cuando es escrita (CHOCLO, una lista publicada, un listado oficial, un diccionario) y la segunda tiene que ser del tipo que pide la tabla del plan (diccionario de país o DAMER con marca, DLE con marca, editor, sitio oficial). Una propuesta del modelo o de LatamGPT no cuenta. Cuando el diccionario fue a la vez la fuente del candidato y la única comprobación, cuenta como una sola fuente. Wikipedia no cuenta.
- **Estado "admitido, una fuente".** Pasa C3 y C4 y tiene una sola fuente escrita del tipo pedido. Queda marcado aparte en todas las tablas, para que el investigador decida si cuenta para la cuota.
- **C3** como está en el plan y como lo fijó el investigador: si el DAMER o el DLE registran la palabra para otro país del estudio, con cualquier acepción, el cue sale. Para un cue de una palabra se leen todas las acepciones del lema (sin sus locuciones); para un cue de varias palabras, las de esa locución. Cuando un cue que sale tiene buenas fuentes para su país (por ejemplo el pato en Argentina), el motivo lo dice, por si la revisión nativa lo quiere defender. El DEM sigue bloqueado y queda para consulta manual.
- **C4** se leyó en la forma del cue. Un gentilicio regional también falla (lotería campechana, pelota mixteca).
- **C5, C6 y C7** dependen del marco del par. Se comprueban en el paso 5 con `validate_pairs.py` y `validate_topic_prompts.py`; aquí ningún cue se descartó por ellos.
- Los cues de uso general (canicas, trompo, rayuela, lotería) salen por C2: ni el DAMER ni el DLE los ubican en un país, y casi siempre se propusieron también para otro.

## Cómo se consultaron las fuentes

- DAMER: `https://www.asale.org/damer/<palabra>`, leído desde el navegador integrado con consultas al propio sitio, una a una y con pausa. Se leyó cada acepción con sus marcas.
- DLE, 24.ª edición (2026): `https://dle.rae.es/<palabra>`, igual. Las marcas están escritas completas ("Argentina y Uruguay").
- Listas escritas y editores: abiertos en el navegador integrado y citados de la página. La única excepción es el PDF del Ministerio de Educación de La Pampa, que el navegador no muestra como texto: se leyó con WebFetch y la nota de la fila lo dice (hay que cotejar la cita).
- No hay citas de páginas que no se abrieron. Lo que no se pudo comprobar queda como pendiente.

## Cobertura

"Sin revisar" son los candidatos de lotes que todavía no se hicieron.

| País | Tipo | Núcleo | Admitidos | Admitidos con una fuente | Pendientes | Descartados | Sin revisar | Núcleo + admitidos | Con una fuente incluida |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Colombia | platos | 4 | 0 | 0 | 0 | 0 | 56 | 4 | 4 |
| Colombia | instituciones | 4 | 0 | 0 | 0 | 0 | 57 | 4 | 4 |
| Colombia | música | 4 | 0 | 0 | 0 | 0 | 32 | 4 | 4 |
| Colombia | juegos | 3 | 3 | 5 | 7 | 12 | 0 | 6 | 11 |
| Colombia | dialecto | 4 | 0 | 0 | 0 | 0 | 34 | 4 | 4 |
| México | platos | 5 | 0 | 0 | 0 | 0 | 55 | 5 | 5 |
| México | instituciones | 5 | 0 | 0 | 0 | 0 | 61 | 5 | 5 |
| México | música | 3 | 0 | 0 | 0 | 0 | 35 | 3 | 3 |
| México | juegos | 3 | 2 | 9 | 19 | 17 | 0 | 5 | 14 |
| México | dialecto | 4 | 0 | 0 | 0 | 0 | 31 | 4 | 4 |
| Argentina | platos | 4 | 0 | 0 | 0 | 0 | 40 | 4 | 4 |
| Argentina | instituciones | 4 | 0 | 0 | 0 | 0 | 61 | 4 | 4 |
| Argentina | música | 4 | 0 | 0 | 0 | 0 | 35 | 4 | 4 |
| Argentina | juegos | 4 | 8 | 9 | 4 | 13 | 0 | 12 | 21 |
| Argentina | dialecto | 4 | 0 | 0 | 0 | 0 | 32 | 4 | 4 |

## Lote 1: juegos

Se revisaron los 104 candidatos de juegos y cuatro locuciones nuevas que aparecieron al recorrer en el DAMER las entradas `juego`, `jugar`, `ronda`, `pelota`, `rueda`, `burro` y `teléfono` (teléfono roto, salto de burro, ronda catonga, pelota paleta).

Las tres casillas siguen por debajo de 20 si solo cuentan los admitidos con dos fuentes:

| País | Núcleo + admitidos | Con los de una fuente | Faltan para 20 (solo admitidos) |
| --- | --- | --- | --- |
| Colombia | 6 | 11 | 14 |
| México | 5 | 14 | 15 |
| Argentina | 12 | 21 | 8 |

Lo que más saca es C3 estricta: muchos juegos con fuentes claras para su país tienen otra acepción en otro país (pato, sapo, sortija, coca, bolillo, yoyo, escondidas, stop). Después, C2: los juegos tradicionales casi no tienen una segunda fuente escrita fuera del DAMER, y los juegos de marca no tienen página de editor que se pueda citar (solo tiendas). De los de marca solo Carrera de Mente tiene editor citado (Ruibal).

Notas por cue:

- `saltar lazo / jugar al lazo` y `yax (yas)`: la forma exacta se fija con el marco. Radio Nacional escribe "Yas" y "yaz"; el DAMER, "yax".
- `charrería` y `la rueda de la fortuna` pasan, pero son más deporte o atracción que juego. El paso 6 decide si cuentan en la casilla.
- Los juegos de marca del núcleo (MX04 el Turista, AR04 el Estanciero) siguen sin página del editor; tampoco la tienen Maratón, Toma Todo, Lotería Don Clemente, Concéntrese, Dígalo con Mímica ni Pictogramas. Se buscaron y solo aparecieron tiendas.

## Pendiente

1. Decisión del investigador sobre los juegos: si los "admitidos, una fuente" cuentan para la cuota y, si no, de dónde salen más candidatos (sobre todo para Colombia y México).
2. Lotes 2 a 4: instituciones, el resto de Colombia y el resto de México y Argentina.
3. DEM: consulta manual para las palabras mexicanas de dialecto.
4. Cotejar en el navegador la cita del PDF de La Pampa.
