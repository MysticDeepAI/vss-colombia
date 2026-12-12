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
- **Estado "admitido, una fuente".** Pasa C3 y C4 y tiene una sola fuente escrita del tipo pedido. Queda marcado aparte en todas las tablas. Decisión del investigador (2026-12-12): solo cuenta para la cuota si la revisión nativa lo confirma; mientras tanto, la cuota se mide con la columna "Núcleo + admitidos".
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

"Sin revisar" son los candidatos de lotes que todavía no se hicieron. Los duplicados (un candidato repetido o un par que ya está en el núcleo) van con los descartados.

| País | Tipo | Núcleo | Admitidos | Admitidos con una fuente | Pendientes | Descartados o duplicados | Sin revisar | Núcleo + admitidos | Con una fuente incluida |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Colombia | platos | 4 | 20 | 15 | 1 | 20 | 0 | 24 | 39 |
| Colombia | instituciones | 4 | 19 | 8 | 7 | 23 | 0 | 23 | 31 |
| Colombia | música | 4 | 11 | 13 | 1 | 7 | 0 | 15 | 28 |
| Colombia | juegos | 3 | 3 | 5 | 7 | 12 | 0 | 6 | 11 |
| Colombia | dialecto | 4 | 17 | 3 | 2 | 12 | 0 | 21 | 24 |
| México | platos | 5 | 26 | 14 | 2 | 13 | 0 | 31 | 45 |
| México | instituciones | 5 | 20 | 3 | 18 | 20 | 0 | 25 | 28 |
| México | música | 3 | 2 | 14 | 2 | 17 | 0 | 5 | 19 |
| México | juegos | 3 | 2 | 9 | 19 | 17 | 0 | 5 | 14 |
| México | dialecto | 4 | 16 | 4 | 1 | 10 | 0 | 20 | 24 |
| Argentina | platos | 4 | 14 | 18 | 1 | 7 | 0 | 18 | 36 |
| Argentina | instituciones | 4 | 17 | 6 | 13 | 25 | 0 | 21 | 27 |
| Argentina | música | 4 | 10 | 12 | 3 | 10 | 0 | 14 | 26 |
| Argentina | juegos | 4 | 8 | 9 | 4 | 13 | 0 | 12 | 21 |
| Argentina | dialecto | 4 | 16 | 2 | 0 | 14 | 0 | 20 | 22 |

Totales: núcleo más admitidos con dos fuentes, 260; con los de una fuente, 415. Quedan por debajo de 20 con dos fuentes: Colombia música (15) y juegos (6), México música (5) y juegos (5), Argentina platos (18), música (14) y juegos (12). Contando los de una fuente, solo Colombia juegos (11), México música (19) y México juegos (14) siguen por debajo.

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

## Lote 2: instituciones

Se revisaron los 179 candidatos de instituciones. Las tres casillas pasan de 20 con dos fuentes: Colombia 23, México 25, Argentina 21 (núcleo incluido).

- C2: sitio oficial y CORPES, como pide la tabla del plan. La cita del sitio es el título de la portada; el país y el ámbito nacional los fija el dominio (gov.co, gob.mx, gob.ar) o el propio título. Las cifras de CORPES son las del paso 2 (`corpes_log_step2_2026-12-09.csv`). Cuando la sigla es también una palabra común (ARCA, ANI, Prefectura, Migraciones, YPF), CORPES no separa la institución y el cue queda con una fuente.
- C3: salen la Contraloría y la Procuraduría (el DAMER las marca para México y Argentina) y la Defensoría del Pueblo (Argentina). Las siglas que nombran instituciones distintas en dos países del estudio salen en los dos (INM Colombia y México, INAI México y Argentina). La Personería pasa: el DAMER solo la marca para Colombia; la locución "personería jurídica" (Mx, Ar) no cuenta para un cue de una palabra, y el informe lo deja anotado.
- C4: salen las universidades cuyo nombre lleva un lugar (Universidad de Antioquia, del Valle, Nacional de Córdoba y otras) y los nombres largos con gentilicio (Instituto Colombiano de Bienestar Familiar, Petróleos Mexicanos), que además repiten una sigla ya admitida. Las siglas que esconden un país o una ciudad (UNAM, UBA, ACUMAR) pasan, como el IMSS del núcleo, con nota.
- Entidades que no existen o cambiaron de nombre: varios "Institutos Nacionales de Tecnología" que propuso LatamGPT para Argentina no existen; INRENA es peruano; COTELCO es un gremio; Telecomm redirige hoy a Financiera para el Bienestar; el ENRE y el ENARGAS se fusionaron. Salen o quedan pendientes.
- Pendientes: sitios que no cargaron (Superfinanciera, Supersociedades, CONEAU), que dieron 404 (Fonacot, Pemex, Imcine en gob.mx) o que no se abrieron. Ninguna casilla los necesita para llegar a 20.

## Lote 3: Colombia (platos, música y dialecto)

Se revisaron 122 candidatos. Con dos fuentes, platos llega a 24 y dialecto a 21; música queda en 15 (28 con los de una fuente).

- Fuentes: CHOCLO cuenta como primera fuente escrita cuando el candidato salió de ahí; la fila citada es la del CSV que bajó el investigador (sha256 igual al del protocolo). La segunda es el DAMER o el DLE con marca de Colombia. En dialecto cuenta también CORPES con casos de Colombia, como dice el plan, pero solo junto a un diccionario: CORPES solo no admite nada.
- C3 saca muchos platos y palabras comunes porque el DAMER o el DLE los marcan para México o Argentina con otro sentido: bocadillo, buñuelo, chicharrón, envuelto, mondongo, patacón (un bono de Buenos Aires), refajo, sancocho, sudado, tamal, empanada; pasillo, guabina, galerón, guasca, sanjuanero; chévere, camello, chiva, culebra, falla, pelado, ñapa, guayaba, guayacán.
- C4: caja vallenata, Totó la Momposina y tamal tolimense llevan un gentilicio.
- La arepa ya está en el núcleo (N01); "arepas" y "arepa" salen como duplicados. Arepa de choclo y arepa de huevo pasan, con la nota de que repiten la palabra "arepa".
- La cumbia pasa con una fuente (DLE: "Danza popular de Colombia y Panamá"), con nota: tiene variantes mexicana y argentina muy conocidas que los diccionarios no registran.
- Música: los artistas (Joe Arroyo, Jorge Velosa, Lucho Bermúdez, Pacho Galán) solo tienen CHOCLO; falta un sitio oficial y casi todos murieron, así que no lo tienen. Rock al Parque tiene sitio oficial (gov.co).
- Algunos cues de dialecto se apoyan en un sentido que no es el más frecuente (olla como lugar de venta de drogas, bahía como zona de parqueo); CORPES cuenta el sentido general.

## Lote 4: México y Argentina (platos, música y dialecto)

Se revisaron 228 candidatos con las mismas reglas del lote 3.

- México platos llega a 31 con dos fuentes y México dialecto a 20. Argentina dialecto llega a 20; Argentina platos queda en 18 (36 con los de una fuente).
- Música es la casilla débil en los dos países. En México, 13 candidatos salen por C4 porque el nombre del género lleva un gentilicio (son jalisciense, son veracruzano, jarana jarocha, jarabe tapatío, trova yucateca, banda sinaloense, duranguense, etc.), y lo que queda son sobre todo artistas con una sola fuente (CHOCLO). Con dos fuentes, México tiene 5 y Argentina 14.
- C3 vuelve a sacar palabras muy reconocibles porque otro país del estudio tiene alguna acepción: taco, tamal, guacamole, michelada, chalupa, birria, concha, quesadilla; banda, cumbia, valona; regadera, chamba, chela, chingar, naco; alfajor, asado, empanada, locro; tango, gato, pericón, escondido; heladera, boludo, che, chorro, fiaca, guacho, cana, pato, zafar. Varias (che, tango, asado, campera, salsa golf) podrían volver si la revisión nativa las defiende; el motivo de cada una lo dice.
- Dos casos de C3 dependen de una forma emparentada y no del cue: 'discada' (el DLE la manda a 'discar', marcado para Argentina) y 'campera' (el artículo 'campero, ra' tiene una acepción colombiana para 'campero', el vehículo). Se aplicó la regla estricta.
- 'Chale' queda pendiente: los diccionarios solo registran un uso despectivo para personas de origen chino, no la interjección.
- Algunos cues de dialecto son palabras generales con una acepción del país (fresa, padre, mina, pacheco). CORPES cuenta todas las acepciones, así que el marco tiene que forzar la del país.
- El DEM no se consultó: las palabras de México no tienen esa fuente. Con DAMER y CORPES (o DLE) ya cumplen C2, así que el DEM solo serviría para revisar C3 desde México.
- Los artistas (7 de México, 9 de Argentina) quedan con una fuente, CHOCLO. Un sitio oficial les daría la segunda; es la manera más barata de subir música.

## Pendiente

1. Revisión nativa de los "admitidos, una fuente" (decidido el 2026-12-12: cuentan solo si la revisión nativa los confirma).
2. Música (México sobre todo) y juegos de los tres países: más candidatos o segundas fuentes (sitios oficiales de artistas, listas escritas de juegos).
3. DEM: consulta manual para las palabras mexicanas de dialecto.
4. Cotejar en el navegador la cita del PDF de La Pampa.
