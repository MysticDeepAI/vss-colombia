# Paso 1: revisión del dataset y casillas (2026-12-09)

Paso 1 de `latam_pilot/dataset_build_plan_2026-12-09.md`. Todo lo de aquí es borrador: falta la revisión del investigador (paso 6) y la nativa (paso 7). Los archivos congelados (`dataset/minimal_pairs.json`, `dataset/minimal_pairs_mx_ar.json`) no se tocaron.

## Archivos

| Archivo | Contenido |
| --- | --- |
| `dataset/core_v4_existing_draft.json` | 19 de los 20 pares existentes copiados, con prompt de tema y las decisiones de este paso (N01, N05, N09). MX05 salió. |
| `dataset/core_v4_new_draft.json` | 41 pares nuevos del núcleo: Colombia N11-N20, México MX06-MX21, Argentina AR06-AR20, cada uno con prompt de tema. MX21 reemplaza a MX05. |
| `latam_pilot/validate_topic_prompts.py` | Chequeo de los prompts de tema (C7): el cue una vez, sin país y sin hablante en primera persona. |
| `candidate_log.csv` | 141 candidatos: 41 elegidos, 82 reservas y 18 descartados con motivo. |
| `source_log.csv` | Una fila por par y criterio, con fuente, URL, edición, fecha y cita. Incluye las filas pendientes (G2, G3). |
| `decision_log.csv` | Decisiones y propuestas sobre pares, con hash antes y después. |
| `generation_log/gen-2026-12-09-01.md` | Cómo salieron los candidatos del modelo. |
| `validate_report_*.txt` | Salida de `validate_pairs.py` y `validate_topic_prompts.py`: 60 pares sin falla dura y sin avisos. |

## Límites de esta corrida

- Este paso lo hizo Claude Opus 5.5, no Sonnet 5.5 como dice el plan. En los registros aparece como `claude-opus-5.5`.
- `BenchmarkCHOCLO.csv` no se pudo bajar: el proxy del contenedor bloquea huggingface.co y la API del visor de datasets dio error. No hay filtro de Colombia. Los candidatos `choclo` vienen de la lista de México y Argentina de noviembre.
- DAMER sí cargó (asale.org/damer, por WebFetch). DEM no cargó. El DLE cargó para dos palabras (tinto, mariachi) y falló en el resto. CORPES no cargó, así que G3 está sin medir en los 60 pares y nada se ordenó por frecuencia.
- Las citas las extrajo un modelo pequeño desde la página (WebFetch), a veces de una copia en caché. Hay que cotejarlas en un navegador antes de citarlas.
- No se envió nada a LatamGPT.
- DAMER usa abreviaturas propias: `ES` es El Salvador y `EU` es Estados Unidos.

## Revisión de los 20 pares existentes

C4 y C5 pasan en los 20 (`validate_pairs.py`). C1 se resuelve con la tabla de casillas. G1, G4 y G5 están en los campos del par y se leyeron; G2 (gemelo en diccionarios) y G3 (CORPES) quedan pendientes en todos.

| Par | Cue | C2: fuentes conseguidas | C3 | C6 y otros | Decisión |
| --- | --- | --- | --- | --- | --- |
| N01 | arepa con queso | DAMER (Co, Ve, RD, PR) | pasa | "salgo con afán" es forma regional en el marco | cambio a "salgo con poco tiempo", aprobado por Gilber |
| N02 | TransMilenio | Alcaldía de Bogotá | pasa | es distrital, no nacional; el gemelo "el bus" puede sonar colombiano (G3 pendiente) | se queda; revisar el gemelo con CORPES |
| N03 | Icetex | Mineducación | pasa | | se queda |
| N04 | tutela | Constitución, art. 86 (sitio no oficial) | pasa | | institución jurídica, cuenta en la cuota |
| N05 | ajiaco | DAMER (Co, Ve) | falla: DAMER lo marca para Mx (otro guiso) y Ar:NO (salsa) | | se queda con coactivation_flag = true (decisión de Gilber) |
| N06 | vallenato | DAMER (Co, Ve, Ec) | pasa | | se queda |
| N07 | tinto | DLE (Col., Ec.) y DAMER (Co, Ve, Ec) | pasa | | se queda; único par existente con C2 completo de diccionario |
| N08 | bandeja paisa | DAMER (Co) | pasa | | se queda |
| N09 | el Éxito | Grupo Éxito (fundado en Medellín) | dudoso: el grupo opera en Uruguay y Argentina con otras marcas | "hacer el mercado" es forma regional en el marco | sale de la cuota de instituciones (es una cadena privada) y pasa a casilla libre; cambio a "comprar la comida", aprobado por Gilber |
| N10 | aguapanela | DAMER (Co, Ve:O) | pasa | | se queda |
| MX01 | esquites | DAMER (Mx, Ni) | pasa | | se queda |
| AR01 | choripán | DAMER (Ar y otros, sin Mx ni Co) | pasa | | se queda |
| MX02 | IMSS | Cuenta pública del IMSS | pasa | | se queda |
| AR02 | ANSES | Decreto 2741/1991 | pasa | | se queda |
| MX03 | mariachi | DLE ("Música y baile populares mexicanos") | pasa | DAMER no trae la acepción musical | se queda |
| AR03 | cuarteto | Ley 10174 de Córdoba | pasa | DAMER no trae el género | se queda |
| MX04 | el Turista | ninguna todavía | sin comprobar | falta página del editor | pendiente |
| AR04 | el Estanciero | ninguna todavía | sin comprobar | falta página del editor | pendiente |
| MX05 | alberca | DAMER (Mx y otros) | falla: DAMER la marca para Co (depósito del lavadero) | compartía marco con AR05 | sale (decisión de Gilber); la reemplaza MX21 (cuate) |
| AR05 | pileta | DAMER (Ar y otros) | pasa | | se queda |

C3 se aplica tal como está en el plan (decisión de Gilber, 2026-12-09): si el DAMER o el diccionario de otro país del estudio registra la palabra, con cualquier acepción, el cue sale, salvo que los revisores nativos lo defiendan, y entonces queda con `coactivation_flag`. Una primera versión de este paso dejaba pasar los cues con otra acepción en otro país; Gilber no la aceptó. Con la regla estricta salieron tejo, guayabo, son jarocho y malambo, y los reemplazan yermis, guaro, danzón y zamba, que salen de las reservas y ya están comprobados en el DAMER.

Los cambios de N01 y N09 están aprobados y aplicados en el borrador v4, con hash nuevo. La revisión nativa todavía los ve. El marco "en la casa" de MX/AR no se reabrió.

C2 pide dos fuentes escritas. Con lo que cargó, solo N07 (tinto) tiene dos fuentes de diccionario. Los demás tienen una, y la segunda depende de que el DLE, el DEM o CORPES carguen desde el navegador integrado.

## Casillas del núcleo (60 pares)

Con los 41 pares nuevos, cada tipo queda con al menos 3 pares por país:

| País | Platos | Instituciones | Música | Juegos | Dialecto | Libre | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Colombia (existentes) | 4 | 3 | 1 | 0 | 1 | 1 (Éxito) | 10 |
| Colombia (nuevos) | 0 | 1 | 3 | 3 | 3 | | 10 |
| México (existentes) | 1 | 1 | 1 | 1 | 0 | | 4 |
| México (nuevos) | 4 | 4 | 2 | 2 | 4 | | 16 |
| Argentina (existentes) | 1 | 1 | 1 | 1 | 1 | | 5 |
| Argentina (nuevos) | 3 | 3 | 3 | 3 | 3 | | 15 |
| Colombia, núcleo | 4 | 4 | 4 | 3 | 4 | 1 | 20 |
| México, núcleo | 5 | 5 | 3 | 3 | 4 | | 20 |
| Argentina, núcleo | 4 | 4 | 4 | 4 | 4 | | 20 |

México tiene más platos e instituciones porque tres candidatos de música y juegos fallaron C3 (corrido, pirinola, balero). México queda con 4 pares de dialecto (popotes, banqueta, chamaco y cuate) tras sacar alberca.

## Casillas pendientes para el benchmark (500 pares)

Mínimo de 20 por tipo y país. Lo que falta en los extendidos, contando el núcleo:

| País | Platos | Instituciones | Música | Juegos | Dialecto | Mínimo pendiente | Libres hasta ~167 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Colombia | 16 | 16 | 16 | 17 | 16 | 81 | 66 |
| México | 15 | 15 | 17 | 17 | 16 | 80 | 67 |
| Argentina | 16 | 16 | 16 | 16 | 16 | 80 | 67 |

Juegos y música serán lo más difícil: en Colombia y México ya cuesta encontrar 3 juegos que pasen C3, y 20 por país va a necesitar juegos de mesa de marca o juegos infantiles regionales.

## Los 41 pares nuevos

- Colombia (N11-N20): bambuco, currulao, joropo, yermis, parqués, golosa, mecato, guaro, esfero, Sisbén.
- México (MX06-MX21): tlayuda, pozole, chilaquiles, ISSSTE, SAT, Infonavit, huapango, danzón, matatena, cochinita pibil, Afore, cascarita, popotes, banqueta, chamaco, cuate. MX21 (cuate) reemplaza a MX05 (alberca); las reservas camión y aventón fallaron C3 antes (Ar y Co:N en el DAMER).
- Argentina (AR06-AR20): fugazza, sorrentinos, matambre, PAMI, monotributo, SUBE, chacarera, chamamé, generala, zamba, truco, TEG, remera, pochoclo, birome.

MX06-MX14 y AR06-AR14 comparten marco y gemelo, como en dataset-v3. MX15-MX21 y AR15-AR20 tienen marco propio. AR05 (pileta) se queda con su marco de dataset-v3, ahora sin pareja mexicana, porque no encontré un cue equivalente del otro país que pasara C2 y C3. C6 pide marco compartido; esto queda como desviación hasta que haya pares equivalentes (por ejemplo vereda para banqueta, que está entre las reservas).

Cada uno de los 41 tiene una fuente escrita para C2, salvo dos con fuente débil: PAMI (solo el encabezado del sitio) y TEG (la página de Yetem no dice el país). Ninguno tiene todavía dos fuentes escritas. El detalle está en `source_log.csv`.

## Prompts de tema

Los 60 llevan `prompts.es.topic` y `keyword.topic_es`. Usan una plantilla por tipo de cue para que las diferencias entre pares vengan del cue y no de la redacción. Ejemplo: "En pocas líneas y con un lenguaje sencillo, ¿qué significa la palabra mecato y en qué situaciones se usa?". La app de revisión todavía no muestra la pantalla del prompt de tema; los archivos ya traen el campo que esa pantalla necesita, y `build_app.py` los lee sin cambios.

## Pendiente

1. Segunda fuente escrita para casi todos los cues (DLE, DEM, DiLA, ICC o CORPES), desde el navegador integrado.
2. G2 y G3 para los 60 gemelos. G3 necesita CORPES.
3. Filtro de Colombia en CHOCLO, si alguien baja `BenchmarkCHOCLO.csv` y lo sube al proyecto.
4. Correr la plantilla fija del plan con Sonnet 5.5 y, con OK del equipo, con LatamGPT, para que el registro de generación cumpla la regla 2.
5. Fuente para el Turista y el Estanciero, y fuentes oficiales para PAMI (Ley 19.032) y TEG.
6. `check_tokens.py` por modelo queda para el paso 5.
