# Paso 2: candidatos por casilla (2026-12-09)

Paso 2 de `latam_pilot/dataset_build_plan_2026-12-09.md`. Aquí solo hay candidatos. Ninguno está comprobado contra C1 a C7: eso es el paso 3. Los archivos congelados no se tocaron. MX05 (alberca) salió del núcleo por decisión del investigador del 2026-12-09: queda en `core_v4_existing_20_draft.json` con `group: excluded` y en `decision_log.csv`.

## Resultado

Las 15 casillas (5 tipos por 3 países) tienen más candidatos que huecos para llegar a 20 por tipo y país. En total hay 553 candidatos nuevos, más 80 reservas del paso 1 que siguen abiertas. Esta es la segunda versión del informe: se agregaron LatamGPT, juegos de mesa de marca, otras listas escritas de juegos y una segunda muestra del DAMER para juegos (ver "Segunda vuelta para juegos").

| País | Tipo | Núcleo | Faltan para 20 | Candidatos disponibles | Nuevos | Reservas del paso 1 |
| --- | --- | --- | --- | --- | --- | --- |
| Colombia | Platos | 4 | 16 | 56 | 56 | 0 |
| Colombia | Instituciones | 4 | 16 | 57 | 55 | 2 |
| Colombia | Música | 4 | 16 | 32 | 26 | 6 |
| Colombia | Juegos | 3 | 17 | 26 | 20 | 6 |
| Colombia | Dialecto | 4 | 16 | 34 | 28 | 6 |
| México | Platos | 5 | 15 | 55 | 47 | 8 |
| México | Instituciones | 5 | 15 | 61 | 53 | 8 |
| México | Música | 3 | 17 | 35 | 31 | 4 |
| México | Juegos | 3 | 17 | 46 | 42 | 4 |
| México | Dialecto | 3 | 17 | 31 | 25 | 6 |
| Argentina | Platos | 4 | 16 | 40 | 34 | 6 |
| Argentina | Instituciones | 4 | 16 | 61 | 55 | 6 |
| Argentina | Música | 4 | 16 | 35 | 29 | 6 |
| Argentina | Juegos | 4 | 16 | 32 | 26 | 6 |
| Argentina | Dialecto | 4 | 16 | 32 | 26 | 6 |

"Núcleo" cuenta los pares del núcleo (59 desde que MX05, alberca, salió por decisión del investigador del 2026-12-09; México dialecto necesita ahora 17) (dataset-v3 y paso 1) por tipo; el Éxito queda fuera porque está en casilla libre. "Candidatos disponibles" es lo que puede entrar al paso 3 para esa casilla.

Que una casilla tenga más candidatos que huecos no quiere decir que se vaya a llenar. En el paso 1 cayó más o menos un tercio de los candidatos por C2 o C3, y la regla C3 estricta va a sacar muchos de los que proponen el modelo y las listas de juegos, porque son de uso panhispánico (trompo, canicas, rayuela, escondida, lotería). En la primera versión los juegos eran lo más justo (México 20 para 17, Argentina 20 para 16). Con la segunda vuelta quedan México 46, Argentina 32 y Colombia 26. Colombia es ahora la casilla de juegos más corta: 26 para 17, y varios de sus candidatos son panhispánicos.

## Archivos

| Archivo | Contenido |
| --- | --- |
| `step2_candidates_by_slot_2026-12-09.md` | Una tabla por casilla, en orden de frecuencia en CORPES para el país. Los primeros N (N = lo que falta para 20) van marcados "tanda 1" y el resto "reserva". |
| `candidate_log_step2_2026-12-09.csv` | Una fila por candidato propuesto en este paso, con las columnas del `candidate_log.csv` del paso 1: casilla, candidato, `proposed_by`, id del prompt, fecha, resultado y motivo. Los que ya estaban en el núcleo o en el paso 1 conservan su estado ("ya en el núcleo", "reserva del paso 1, propuesto de nuevo", "descartado en el paso 1"). |
| `corpes_log_step2_2026-12-09.csv` | Una fila por lema consultado en CORPES: fecha, versión, documentos, frecuencia total y frecuencia absoluta y por millón en Colombia, México y Argentina. |
| `generation_log/gen-2026-12-09-02.md` | Las 15 respuestas a la plantilla fija, sin editar. |
| `generation_log/gen-2026-12-09-03.md` y `gen-2026-12-09-03_raw.json` | Las 15 respuestas de LatamGPT (Copuchat) a la misma plantilla, sin editar. |
| `generation_log/gen-2026-12-09-05.md` y `gen-2026-12-09-05_raw.json` | La corrida repetida de LatamGPT, con sesión limpia por prompt e identificadores. |
| `generation_log/gen-2026-12-09-04.md` | Juegos de mesa de marca, variante de la plantilla, respondida por Opus 5.5. |
| `choclo_slot_entities_2026-12-09.csv` | Entidades de CHOCLO de los tres países en las categorías dish, tradition y object, con los otros países que CHOCLO da para el mismo nombre. La escribe `latam_pilot/choclo_slot_entities.py`. |
| `step2_build/` | Las listas de entrada (selección de CHOCLO, muestra del DAMER, listados oficiales, listas de juegos, salida del modelo) y los dos scripts que arman el registro y las tablas. `python latam_pilot/dataset_v4/step2_build/write_step2_outputs.py` los regenera. |

## Fuentes y cómo se usaron

Cada candidato lleva `proposed_by`. Si dos fuentes lo propusieron, van las dos separadas por punto y coma (64 casos), así que la columna suma más que 553. Propuestos por una sola fuente: latamgpt 142, choclo 129, claude-opus-5.5 69, dictionary 60, official-list 55, written-list 34.

| `proposed_by` | Candidatos nuevos | Casillas | Cómo salió |
| --- | --- | --- | --- |
| `choclo` | 156 | platos y música | Selección a mano sobre `choclo_slot_entities_2026-12-09.csv`. |
| `latamgpt` | 181 | todas | Plantilla fija en Copuchat (gen-03 y su repetición gen-05); instituciones con la variante aprobada "(no universidades)" en gen-05. |
| `claude-opus-5.5` | 120 | todas | Plantilla fija, 15 prompts (gen-02), y juegos de mesa de marca (gen-04). |
| `dictionary` | 63 | sobre todo dialecto | Muestra del DAMER y segunda muestra para juegos. |
| `official-list` | 61 | instituciones | Listados oficiales de entidades nacionales. |
| `written-list` | 44 | juegos | Listas publicadas de juegos tradicionales. |

`official-list` y `written-list` no están en la lista de valores del plan. Se agregaron porque CHOCLO no tiene categoría de instituciones y casi no tiene juegos, y sin otra fuente esas casillas quedaban cortas.

### CHOCLO

`BenchmarkCHOCLO.csv` vino de la carpeta del proyecto en el Mac (sha256 `d1966086...6579`, el mismo del protocolo de acceso). `choclo_slot_entities.py` lista las entidades de Colombia, México y Argentina en dish, tradition y object, con pistas de música y juego leídas de las preguntas. CHOCLO no tiene instituciones ni palabras de dialecto, y entre las tres listas hay menos de diez entidades que sean juegos. La selección dejó fuera nombres de lugares, marcas, personas de la cocina y entradas mal etiquetadas. En música entran géneros, instrumentos y algunos artistas, porque el plan acepta artistas con sitio oficial como segunda fuente.

### Diccionarios

El DAMER cargó en el navegador integrado y se leyó con consultas al propio sitio (asale.org/damer/<palabra>), una a la vez, con pausa entre consultas. No hay búsqueda por marca de país, así que se tomó una muestra: 54 entradas de arranque elegidas por la sesión, repartidas por el alfabeto, y desde cada una las siguientes entradas de la rueda de palabras del sitio, hasta 1.148 lemas. De esa muestra salieron las acepciones marcadas para uno solo de los tres países y sin marca de uso rural, poco usado, obsoleto o vulgar, y de ahí se eligieron a mano los candidatos. Las entradas de arranque las eligió la sesión; las palabras vecinas son del diccionario. Además se leyeron las locuciones de las entradas `juego`, `jugar`, `baile`, `danza` y `comida`. En el repositorio quedan el lema, las marcas de la acepción elegida y una glosa corta propia, no las definiciones.

El DEM sigue bloqueado por Cloudflare y queda para consulta manual, como dice el protocolo. DiLA e ICC no tienen acceso en línea. El DLE no se usó en este paso: sirve para comprobar (paso 3) pero no para encontrar candidatos, porque no tiene búsqueda por marca.

### Modelo

La plantilla del plan se corrió 15 veces, una por tipo y país, con este texto exacto:

> Dame 15 candidatos de [tipo] propios de [país]. Escribe solo la lista, uno por línea, sin explicaciones.

La respondió Claude Opus 5.5, el modelo de la sesión, no Sonnet 5.5 como dice el plan. No fue una llamada aparte a la API, y la sesión ya había visto las listas del paso 1 y de CHOCLO, así que las respuestas no son independientes. Todo queda registrado como `claude-opus-5.5`. El investigador aprobó el 2026-12-09 seguir con Opus 5.5 para las propuestas de modelo. La plantilla no menciona el NLA ni D.

### Listados oficiales (instituciones)

- Colombia: Función Pública, Manual de Estructura del Estado, Rama Ejecutiva del Orden Nacional, leído en el navegador.
- México: Relación de Entidades Paraestatales de la Administración Pública Federal, DOF del 7 de agosto de 2023.
- Argentina: Mapa del Estado, autoridades de la APN al 18 de abril de 2024.

Los listados de México y Argentina se leyeron con WebFetch, que pasa la página por un modelo pequeño. El nombre completo de cada entidad está en `step2_build/sources.py` tal como lo devolvió esa lectura. Varias siglas de uso corriente (Supersalud, ADRES, Sepomex, Capufe, Nafin) no salen del listado sino del uso, y se comprueban en el paso 3 contra el sitio oficial. Se eligieron entidades conocidas por el público general y se dejaron fuera las que tienen el nombre del país en la forma corta (Migración Colombia, Aerolíneas Argentinas, Correo Argentino).

### Listas de juegos

- Colombia: Radio Nacional de Colombia, "Juegos tradicionales de Colombia" (4 de agosto de 2016).
- México: Wikipedia en inglés, "Traditional games of Mexico", y México Desconocido, "Niños, juegos y juguetes" (5 de enero de 2017).
- Argentina: Ministerio de Educación de La Pampa, "El lugar de los juegos y juguetes en la Tradición" (2020).

Son fuentes de candidatos, no la segunda fuente escrita de C2. También se leyeron con WebFetch.

## Segunda vuelta para juegos

El investigador pidió tres vías para las casillas de juegos. Además se envió la plantilla a LatamGPT, que vale para todas las casillas.

### LatamGPT (gen-2026-12-09-03)

Se enviaron los 15 prompts de la plantilla, con el texto exacto y nada más, el 2026-12-09 entre las 16:52 y las 16:57 (hora que muestra la página), después del OK del investigador. Se pulsó "Nueva Conversación" antes de cada prompt, pero la cabecera mostró "Conversación #94263" las 15 veces, así que no consta que fueran conversaciones separadas en el servidor. La página no dice qué modelo responde.

Lo que se ve en las respuestas:

- Instituciones: en los tres países responde solo con universidades. Entran como candidatos, pero la Universidad de los Andes y la Universidad Autónoma de Guadalajara son privadas, y "Universidad Nacional de Colombia" tiene el nombre del país (C4).
- Dialecto de Colombia: repite "Guayacán" ocho veces y mezcla comidas y plantas (ajiaco, arepa, chontaduro, guayaba).
- Música y juegos: incluye géneros y juegos internacionales (rock, pop, salsa, reggaetón, Jenga, Monopoly, UNO, Scrabble, ajedrez, dominó y otros). Esos 31 quedan en el registro como "anotado, no pasa a la lista (internacional)" y no cuentan como disponibles. Es un filtro a la vista, no una comprobación de C3: el paso 3 puede recuperarlos.
- Las repeticiones dentro de una misma respuesta se cuentan una vez. "Cartas (Truco, Brisca, etc.)" no se tomó como candidato.

### LatamGPT, corrida repetida (gen-2026-12-09-05)

Como en gen-03 no constaba que los prompts fueran conversaciones separadas, el investigador pidió repetir la corrida. Antes de cada prompt se borraron la cookie de sesión y los datos que la página guarda en el navegador, y se recargó la página. Cada prompt quedó en una sesión nueva, con su id de sesión y los ids de los dos mensajes en `gen-2026-12-09-05_raw.json`. El número "Conversación #" de la cabecera no cambia entre sesiones, así que no sirve como identificador.

Las 12 respuestas con la plantilla fija son idénticas, línea por línea, a las de gen-03. LatamGPT responde de forma determinista a estos prompts, y en gen-03 los prompts anteriores no cambiaron las respuestas.

Para instituciones se usó la variante aprobada por el investigador: "Dame 15 candidatos de instituciones públicas (no universidades) propias de [país]. Escribe solo la lista, uno por línea, sin explicaciones." Ahora responde con entidades del Estado, pero varias parecen mal nombradas o inexistentes (en Argentina una serie de "Institutos Nacionales de Tecnología" minera, pesquera, química, textil, aeroespacial y nuclear; en Colombia INURBE, que ya no existe, INRENA, que es peruano, y COTELCO, que es un gremio). Entran como candidatos y el paso 3 los comprueba contra el sitio oficial. Cuando el nombre largo coincide con una sigla ya propuesta (IMSS, CFE, INDEC y otras), se juntan.

En el primer intento de esta corrida el prompt de instituciones de Colombia se envió por error dos veces fuera de una sesión limpia: una como comentario sobre la respuesta anterior y otra dentro de la sesión de platos de Colombia. No se usaron. El texto enviado fue siempre el prompt aprobado.

### Juegos de mesa de marca (gen-2026-12-09-04)

Variante de la plantilla respondida por Opus 5.5: "Dame 15 candidatos de juegos de mesa de marca publicados por editoriales de [país]." Se tomaron los nombres de marca o de juego propio (por ejemplo TEG, Estanciero, Carrera de Mente, Dígalo con Mímica en Argentina; Turista, Maratón, Toma Todo, Basta en México; Cucunubá, Concéntrese en Colombia). Se dejaron fuera los juegos genéricos vendidos con marca ("Dominó Ronda", "Damas chinas Montecarlo"), porque el cue sería el juego genérico. Cada uno necesita en el paso 3 la página del editor que lo ubique en el país; la nota lo dice.

### Otras listas escritas

- Argentina: Billiken, nota sobre juegos criollos (8 de noviembre de 2021): pato, cuadreras, sortija, sapo. El pato aparece también en argentina.gob.ar como deporte nacional (Decreto 17.468/1953).
- México: Secretaría de Cultura en Google Arts & Culture (ulama, uárukua ch'anakua, kimbomba, bolillo, huayal, ariweta, lotería campechana, escondidas, encantados, juego de la cebolla, víbora de la mar, piedra papel o tijera) y México Desconocido, juguetes tradicionales (22 de diciembre de 2016): balero, trompo, pirinola, yoyo, lotería, canicas, hoyito. Balero, pirinola y lotería ya se habían descartado en el paso 1.

### Segunda muestra del DAMER

135 entradas de arranque elegidas por la sesión (palabras de juego y su vecindad alfabética), y desde ellas la rueda de palabras, hasta 2.178 entradas leídas. Se buscaron acepciones de juego marcadas para un solo país del estudio. Salieron pocas: capichuá (Ar:NE), lota (Bo, Ar:NO), mbopa (Ar:NE), chingolingo (Mx y Centroamérica) y golosa (Co, ya propuesta). Bolilla y pallana son variantes de bolitas y payana, que ya estaban.

## Orden por CORPES

Todas las casillas tienen más candidatos que huecos, así que se ordenaron por frecuencia por millón en CORPES para el país de la casilla, como dice el plan. Se consultaron 389 lemas en CORPES XXI 1.5 (344 en la primera vuelta y 45 en la segunda) desde el navegador integrado, con la misma consulta del protocolo (búsqueda por lema, estadísticas).

Límites de este orden:

- La búsqueda por lema cuenta todas las acepciones. "Coca" (juego) queda primera en juegos de Colombia por la planta, "Fiscalía" primera en instituciones de Colombia por ser una palabra común, y "olla" y "falla" arriba en dialecto por su sentido general. Una frecuencia alta no dice que el sentido del cue sea frecuente.
- Los candidatos de varias palabras no se midieron y van al final de su casilla, en orden alfabético. Lo mismo los que tienen artículo en la forma usada en el registro del paso 1 ("la lleva", "las traes").
- Algunos lemas dan cero o casi cero aunque la palabra es común (por ejemplo "empanada", "lechona", "berraco"), probablemente por cómo CORPES lematiza. Esos ceros no significan que la palabra no se use.
- Nueve lemas muy frecuentes (Fiscalía, camión, gato, mina, padre, pasillo, avión, banda, pato) no terminaron la consulta completa; se tomaron las cifras por país, que sí cargaron, y "triunfo" quedó sin cifra. "Pato" queda primero en juegos de Argentina por el ave, no por el juego.
- Cinco de la segunda vuelta dan cero: capichuá, mbopa, huayal, Concéntrese y Pictogramas.

Por estas razones el orden sirve para decidir por dónde empieza el paso 3, no para descartar nada.

## Avisos que ya se ven

- 17 candidatos llevan nota de posible falla de C4 tal como están escritos, porque tienen gentilicio o región (por ejemplo tamal tolimense, mole poblano, banda sinaloense, jarabe tapatío). Algunos pueden pasar con otra forma, como ya se hizo con "mute" en vez de "mute santandereano".
- 13 candidatos repetidos por el modelo o por CHOCLO ya se habían descartado en el paso 1 por C2 o C3 (tejo, guayabo, tusa, pambazo, corrido, son jarocho, malambo y otros). Quedan en el registro con ese estado y no cuentan como disponibles.
- CHOCLO marca otros países para varios candidatos (por ejemplo bocadillo con Costa Rica, carimañola, calentado). Está en la columna de notas.

## Pendiente

1. Juegos de Colombia: es la casilla más corta (26 para 17). Si en el paso 3 cae más de un tercio, hará falta otra fuente colombiana (por ejemplo una lista del Ministerio de Cultura o de Coldeportes).
2. Juegos de marca: falta la página del editor de cada uno (paso 3).
3. DEM: consulta manual para las palabras mexicanas de dialecto, cuando se haga el paso 3.
4. MX05 (alberca) salió del núcleo. Falta un par de reemplazo para México dialecto en el núcleo; mientras tanto la casilla pide 17 en vez de 16.
