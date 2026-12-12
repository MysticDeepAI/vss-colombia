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

"Sin revisar" son los candidatos de lotes que todavía no se hicieron. La tabla ya incluye los lotes 5, 6 y 7 (2026-12-12). Los duplicados (un candidato repetido o un par que ya está en el núcleo) van con los descartados.

| País | Tipo | Núcleo | Admitidos | Admitidos con una fuente | Pendientes | Descartados o duplicados | Sin revisar | Núcleo + admitidos | Con una fuente incluida |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Colombia | platos | 4 | 20 | 15 | 1 | 20 | 0 | 24 | 39 |
| Colombia | instituciones | 4 | 19 | 8 | 7 | 23 | 0 | 23 | 31 |
| Colombia | música | 4 | 16 | 10 | 1 | 7 | 0 | 20 | 30 |
| Colombia | juegos | 3 | 6 | 2 | 7 | 13 | 0 | 9 | 11 |
| Colombia | dialecto | 4 | 17 | 3 | 2 | 12 | 0 | 21 | 24 |
| México | platos | 5 | 26 | 14 | 2 | 13 | 0 | 31 | 45 |
| México | instituciones | 5 | 20 | 3 | 18 | 20 | 0 | 25 | 28 |
| México | música | 3 | 19 | 5 | 2 | 17 | 0 | 22 | 27 |
| México | juegos | 3 | 5 | 7 | 19 | 17 | 0 | 8 | 15 |
| México | dialecto | 4 | 16 | 4 | 1 | 10 | 0 | 20 | 24 |
| Argentina | platos | 4 | 19 | 16 | 1 | 7 | 0 | 23 | 39 |
| Argentina | instituciones | 4 | 17 | 6 | 13 | 25 | 0 | 21 | 27 |
| Argentina | música | 4 | 17 | 11 | 3 | 11 | 0 | 21 | 32 |
| Argentina | juegos | 4 | 12 | 9 | 4 | 13 | 0 | 16 | 25 |
| Argentina | dialecto | 4 | 16 | 2 | 0 | 14 | 0 | 20 | 22 |

Totales (después de los lotes 5 a 7): núcleo más admitidos con dos fuentes, 304; con los de una fuente, 419. Después del lote 6 eran 296 y 417; antes del lote 5, 260 y 395 (este informe decía 415 por un error de suma; la tabla siempre sumó 395). Siguen por debajo de 20 con dos fuentes solo los juegos: Colombia (9), México (8) y Argentina (16). Contando los de una fuente, Colombia juegos (11) y México juegos (15) siguen por debajo.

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

## Lote 5: segundas fuentes para las casillas cortas (2026-12-12)

Se buscaron segundas fuentes escritas para los cues que solo tenían una, en este orden: México música, México juegos y Colombia juegos. Argentina se trabajó en el lote 6. Mismas reglas que los lotes anteriores: C2 con dos fuentes escritas, C3 estricta como está en el plan, C4 en la forma del cue. Todo se leyó en el navegador integrado el 2026-12-12; el DEM no se consultó. Las decisiones están en `step3_build/decisions_lote5.py` y las filas llevan `lote5` y fecha 2026-12-12.

| Casilla | Antes | Después | Qué cambió |
| --- | --- | --- | --- |
| México música | 5 | 19 | 5 artistas con sitio oficial, pirekua con diccionarios, 8 candidatos nuevos |
| México juegos | 5 | 8 | Basta y charrería con fuente oficial, papalote nuevo |
| Colombia juegos | 6 | 9 | la lleva, teléfono roto y chaza con fuente oficial |

Cues que pasan de una fuente a dos:

- Artistas de México (CHOCLO + sitio oficial del artista, como pide la tabla del plan): Natalia Lafourcade, Pepe Aguilar, Joan Sebastian, Vicente Fernández y Lila Downs. La cita es una frase del sitio que los ubica en México.
- Pirekua: el lote 4 buscó "pirekua" y no la halló; el DAMER y el DLE la registran como "pirecua", marcada solo para México. La grafía del cue se fija con el marco.
- Basta (DAMER Mx, Gu) y charrería (DAMER Mx): la segunda fuente es una página oficial (ficha de la SEP; Secretaría de Cultura en gob.mx). La charrería sigue siendo más deporte que juego.
- La lleva (DAMER Co:C, Pa), teléfono roto (locución del DAMER solo para Colombia) y chaza (DAMER Co:SO): la segunda fuente es una página oficial colombiana (BibloRed, la red de bibliotecas públicas de Bogotá, y la Cámara de Representantes). La chaza también se describe como deporte.

Candidatos nuevos (filas 637 a 646 de `master_list.csv`):

- Desde CHOCLO, con sitio oficial: Juan Gabriel, Guadalupe Pineda, Aída Cuevas y Ezequiel Peña (los cuatro aparecen en CHOCLO solo bajo México).
- Desde CHOCLO, con diccionarios: jarabe (DAMER Mx, Ni; DLE México) y huéhuetl (DAMER Mx; DLE México).
- Desde el DAMER, con el DLE como segunda fuente: jarana y teponastle (música), papalote (juegos).
- Turmequé (Colombia, juegos) tiene dos diccionarios con marca solo de Colombia, pero es el nombre de un municipio de Boyacá: queda descartado por C4, con nota por si la revisión nativa lo quiere defender.

Notas para el marco y para la revisión nativa:

- 'Jarabe' y 'jarana' tienen un sentido general (almíbar; diversión bulliciosa). El marco tiene que forzar la danza o la música. Para 'jarabe', C3 se leyó sobre las acepciones del lema; la locución 'jarabe tapatío' (Mx, Co) no cuenta, como en el lote 2.
- Papalote es un juguete y la charrería un deporte: el paso 6 decide si cuentan como juegos.
- Estos cues nuevos no se ordenaron por CORPES. Si hay más candidatos que lugares, falta medir su frecuencia.

Lo que no se pudo subir:

- Chavela Vargas y Lola Beltrán siguen con una fuente: no tienen sitio oficial que cargue (solo redes sociales). Chavela Vargas además nació en Costa Rica.
- Los géneros bajo sexto, bolero ranchero, canto cardenche, conjunto norteño, quebradita y zapateado no tienen entrada con marca de México en el DAMER ni en el DLE.
- Juegos con una fuente escrita que necesitan un diccionario (víbora de la mar, kimbomba, ulama, congelados, rejo quemado) no lo tienen; una segunda lista escrita no cumple la tabla del plan. Los que solo tienen el DAMER (chingolingo, vencidas, salto de burro, rueda de la fortuna) no aparecen en ninguna página oficial que se haya encontrado.
- Se descartaron por C3 al buscar candidatos: corrido (DAMER Co:E), tambora (Co:O, Ar:NE), roña (DLE Colombia), balero (Co:O, Ar), pirinola (Co), chucha (Ar).
- Candidatos posibles con una sola fuente, no agregados: grupero (DAMER Mx, Ho, Ni, Pa), huapanguero (DAMER y DLE, pero es una persona y repite el huapango del núcleo), zumbambico (DAMER Co, Ec).

## Lote 6: Argentina (2026-12-12)

Misma receta que el lote 5, para las tres casillas cortas de Argentina. Decisiones en `step3_build/decisions_lote6.py`; filas con `lote6`.

| Casilla | Antes | Después | Qué cambió |
| --- | --- | --- | --- |
| Argentina juegos | 12 | 16 | pelota paleta y metegol con fuente oficial; tinenti y figuritas nuevos |
| Argentina música | 14 | 21 | Mercedes Sosa con sitio oficial; 6 candidatos nuevos |
| Argentina platos | 18 | 23 | bizcochitos de grasa y pastelitos criollos con el DLE; 3 candidatos nuevos |

- Pelota paleta (locución del DAMER) y metegol (DAMER Py, Ar): segunda fuente en argentina.gob.ar (Juegos Evita) y en el Museo Histórico Nacional (cultura.gob.ar).
- Mercedes Sosa: sitio de la Fundación Mercedes Sosa, que administra su legado. León Gieco y Los Chalchaleros tienen sitio, pero su certificado está vencido o no coincide y el navegador no los abre; el de Soledad Pastorutti pide una verificación anti-robots. Abel Pintos, Horacio Guarany, Los Nocheros y Ramona Galarza no tienen un sitio que los ubique en el país. Siguen con una fuente.
- Bizcochitos de grasa y pastelitos criollos: el DLE registra 'bizcochito' y 'pastelito' con la acepción del plato, marcada para Argentina. Es la palabra núcleo del cue, no la locución completa; la nota de cada fila lo dice.
- Candidatos nuevos (filas 647 a 660): tinenti (mismo juego que la payana, con otro nombre), figuritas, rango y poliladrón (estos dos solo con el DAMER); Luciano Pereyra y Teresa Parodi (CHOCLO + sitio oficial); firmeza, payada, erke y estilo (CHOCLO + diccionarios); achuras, chinchulines y matambre (DAMER + DLE). Huella sale por C3: el DLE marca México en otra acepción.
- Avisos para el paso 6: 'firmeza', 'estilo' y 'rango' son palabras generales; 'estilo' probablemente no se pueda forzar con el marco. Figuritas es un objeto de juego. Tinenti repite la payana.
- No se encontró segunda fuente para gallo ciego, lota, mbopa, capichuá, ronda catonga ni saltar a la soga.

## Lote 7: música de Colombia y México (2026-12-12)

Última ronda de segundas fuentes para las dos casillas de música que seguían por debajo de 20. Mismas reglas: C2 con dos fuentes escritas, C3 estricta como está en el plan, C4 en la forma del cue; los "admitidos, una fuente" no cuentan hasta la revisión nativa. Todo se leyó en el navegador integrado el 2026-12-12; el DEM no se consultó. Decisiones en `step3_build/decisions_lote7.py`; filas con `lote7`.

| Casilla | Antes | Después | Qué cambió |
| --- | --- | --- | --- |
| Colombia música | 15 | 20 | cumbia, champeta y tiple con segunda fuente; Carlos Vives y Grupo Niche nuevos |
| México música | 19 | 22 | canto cardenche, bajo sexto y conjunto norteño con fuente oficial |

- Cumbia: el lote 3 buscó la entidad 'Cumbia' en CHOCLO y no la cruzó con 'Cumbia (Colombia)', que está solo bajo Colombia. Con el DLE ya son dos fuentes. Sigue marcada como candidata a coactivación (hay cumbia mexicana y argentina muy difundidas): la revisión nativa decide si queda o si lleva `coactivation_flag`.
- Champeta: página de la Alcaldía de Cartagena sobre la declaratoria de patrimonio cultural inmaterial de la Nación.
- Tiple: Ley 997 de 2005, que lo declara instrumento autóctono nacional (texto en el sitio de la Secretaría del Senado). 'Tiple' es también la voz aguda: el marco tiene que forzar el instrumento.
- Canto cardenche, bajo sexto y conjunto norteño: notas de la Secretaría de Cultura (gob.mx). La del bajo sexto y el conjunto norteño los liga también al sur de Texas, fuera del estudio.
- Candidatos nuevos (filas 661 y 662): Carlos Vives y Grupo Niche, entidades de CHOCLO bajo Colombia con sitio oficial.
- Sin segunda fuente: Jorge Velosa (solo redes sociales; no tiene sitio oficial), Juanes (su sitio oficial no lo ubica en el país en ninguna página que se abrió). Joe Arroyo, Lucho Bermúdez, Pacho Galán, Chavela Vargas y Lola Beltrán no se buscaron de nuevo.
- Margen: Colombia música queda justo en 20 y uno de esos cues es cumbia. Si la revisión nativa la saca, falta uno; la caña de millo tiene un artículo en la revista A Contratiempo de la Biblioteca Nacional (PDF, no se abrió) que podría ser la segunda fuente.

## Pendiente

1. Revisión nativa de los "admitidos, una fuente" (decidido el 2026-12-12: cuentan solo si la revisión nativa los confirma).
2. Faltan para 20 con dos fuentes: México juegos 12, Colombia juegos 11, Argentina juegos 4 (música quedó cerrada en el lote 7). Juegos es la casilla difícil: casi no hay segundas fuentes de diccionario.
3. DEM: consulta manual para las palabras mexicanas de dialecto.
4. Cotejar en el navegador la cita del PDF de La Pampa.
