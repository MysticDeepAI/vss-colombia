# Paso 2: candidatos por casilla (2026-12-09)

Paso 2 de `latam_pilot/dataset_build_plan_2026-12-09.md`. Aquí solo hay candidatos. Ninguno está comprobado contra C1 a C7: eso es el paso 3. Los archivos congelados no se tocaron, y MX05 (alberca) sigue pendiente de decisión del investigador.

## Resultado

Las 15 casillas (5 tipos por 3 países) tienen más candidatos que huecos para llegar a 20 por tipo y país. En total hay 384 candidatos nuevos, más 59 reservas del paso 1 que siguen abiertas.

| País | Tipo | Núcleo | Faltan para 20 | Candidatos disponibles | Nuevos | Reservas del paso 1 |
| --- | --- | --- | --- | --- | --- | --- |
| Colombia | Platos | 4 | 16 | 45 | 45 | 0 |
| Colombia | Instituciones | 4 | 16 | 33 | 31 | 2 |
| Colombia | Música | 4 | 16 | 32 | 26 | 6 |
| Colombia | Juegos | 3 | 17 | 22 | 16 | 6 |
| Colombia | Dialecto | 4 | 16 | 28 | 22 | 6 |
| México | Platos | 5 | 15 | 49 | 41 | 8 |
| México | Instituciones | 5 | 15 | 33 | 25 | 8 |
| México | Música | 3 | 17 | 28 | 24 | 4 |
| México | Juegos | 3 | 17 | 20 | 16 | 4 |
| México | Dialecto | 4 | 16 | 27 | 21 | 6 |
| Argentina | Platos | 4 | 16 | 36 | 30 | 6 |
| Argentina | Instituciones | 4 | 16 | 33 | 27 | 6 |
| Argentina | Música | 4 | 16 | 29 | 23 | 6 |
| Argentina | Juegos | 4 | 16 | 20 | 14 | 6 |
| Argentina | Dialecto | 4 | 16 | 29 | 23 | 6 |

"Núcleo" cuenta los 60 pares del núcleo (dataset-v3 y paso 1) por tipo; el Éxito queda fuera porque está en casilla libre. "Candidatos disponibles" es lo que puede entrar al paso 3 para esa casilla.

Que una casilla tenga más candidatos que huecos no quiere decir que se vaya a llenar. En el paso 1 cayó más o menos un tercio de los candidatos por C2 o C3, y la regla C3 estricta va a sacar muchos de los que proponen el modelo y las listas de juegos, porque son de uso panhispánico (trompo, canicas, rayuela, escondida, lotería). Los juegos son lo más justo: México y Argentina tienen 20 para 17 y 16 huecos. Hace falta más de una fuente para juegos antes o durante el paso 3 (ver "Pendiente").

## Archivos

| Archivo | Contenido |
| --- | --- |
| `step2_candidates_by_slot_2026-12-09.md` | Una tabla por casilla, en orden de frecuencia en CORPES para el país. Los primeros N (N = lo que falta para 20) van marcados "tanda 1" y el resto "reserva". |
| `candidate_log_step2_2026-12-09.csv` | Una fila por candidato propuesto en este paso, con las columnas del `candidate_log.csv` del paso 1: casilla, candidato, `proposed_by`, id del prompt, fecha, resultado y motivo. Los que ya estaban en el núcleo o en el paso 1 conservan su estado ("ya en el núcleo", "reserva del paso 1, propuesto de nuevo", "descartado en el paso 1"). |
| `corpes_log_step2_2026-12-09.csv` | Una fila por lema consultado en CORPES: fecha, versión, documentos, frecuencia total y frecuencia absoluta y por millón en Colombia, México y Argentina. |
| `generation_log/gen-2026-12-09-02.md` | Las 15 respuestas a la plantilla fija, sin editar. |
| `choclo_slot_entities_2026-12-09.csv` | Entidades de CHOCLO de los tres países en las categorías dish, tradition y object, con los otros países que CHOCLO da para el mismo nombre. La escribe `latam_pilot/choclo_slot_entities.py`. |
| `step2_build/` | Las listas de entrada (selección de CHOCLO, muestra del DAMER, listados oficiales, listas de juegos, salida del modelo) y los dos scripts que arman el registro y las tablas. `python latam_pilot/dataset_v4/step2_build/write_step2_outputs.py` los regenera. |

## Fuentes y cómo se usaron

Cada candidato lleva `proposed_by`. Si dos fuentes lo propusieron, van las dos separadas por punto y coma (29 casos).

| `proposed_by` | Candidatos nuevos | Casillas | Cómo salió |
| --- | --- | --- | --- |
| `choclo` | 156 | platos y música | Selección a mano sobre `choclo_slot_entities_2026-12-09.csv`. |
| `claude-opus-5.5` | 110 | todas | Plantilla fija, 15 prompts. |
| `official-list` | 61 | instituciones | Listados oficiales de entidades nacionales. |
| `dictionary` | 59 | sobre todo dialecto | Muestra del DAMER. |
| `written-list` | 27 | juegos | Listas publicadas de juegos tradicionales. |

`official-list` y `written-list` no están en la lista de valores del plan. Se agregaron porque CHOCLO no tiene categoría de instituciones y casi no tiene juegos, y sin otra fuente esas casillas quedaban cortas.

### CHOCLO

`BenchmarkCHOCLO.csv` vino de la carpeta del proyecto en el Mac (sha256 `d1966086...6579`, el mismo del protocolo de acceso). `choclo_slot_entities.py` lista las entidades de Colombia, México y Argentina en dish, tradition y object, con pistas de música y juego leídas de las preguntas. CHOCLO no tiene instituciones ni palabras de dialecto, y entre las tres listas hay menos de diez entidades que sean juegos. La selección dejó fuera nombres de lugares, marcas, personas de la cocina y entradas mal etiquetadas. En música entran géneros, instrumentos y algunos artistas, porque el plan acepta artistas con sitio oficial como segunda fuente.

### Diccionarios

El DAMER cargó en el navegador integrado y se leyó con consultas al propio sitio (asale.org/damer/<palabra>), una a la vez, con pausa entre consultas. No hay búsqueda por marca de país, así que se tomó una muestra: 54 entradas de arranque elegidas por la sesión, repartidas por el alfabeto, y desde cada una las siguientes entradas de la rueda de palabras del sitio, hasta 1.148 lemas. De esa muestra salieron las acepciones marcadas para uno solo de los tres países y sin marca de uso rural, poco usado, obsoleto o vulgar, y de ahí se eligieron a mano los candidatos. Las entradas de arranque las eligió la sesión; las palabras vecinas son del diccionario. Además se leyeron las locuciones de las entradas `juego`, `jugar`, `baile`, `danza` y `comida`. En el repositorio quedan el lema, las marcas de la acepción elegida y una glosa corta propia, no las definiciones.

El DEM sigue bloqueado por Cloudflare y queda para consulta manual, como dice el protocolo. DiLA e ICC no tienen acceso en línea. El DLE no se usó en este paso: sirve para comprobar (paso 3) pero no para encontrar candidatos, porque no tiene búsqueda por marca.

### Modelo

La plantilla del plan se corrió 15 veces, una por tipo y país, con este texto exacto:

> Dame 15 candidatos de [tipo] propios de [país]. Escribe solo la lista, uno por línea, sin explicaciones.

La respondió Claude Opus 5.5, el modelo de la sesión, no Sonnet 5.5 como dice el plan. No fue una llamada aparte a la API, y la sesión ya había visto las listas del paso 1 y de CHOCLO, así que las respuestas no son independientes. Todo queda registrado como `claude-opus-5.5`. La plantilla no menciona el NLA ni D.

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

## Orden por CORPES

Todas las casillas tienen más candidatos que huecos, así que se ordenaron por frecuencia por millón en CORPES para el país de la casilla, como dice el plan. Se consultaron 344 lemas en CORPES XXI 1.5 desde el navegador integrado, con la misma consulta del protocolo (búsqueda por lema, estadísticas).

Límites de este orden:

- La búsqueda por lema cuenta todas las acepciones. "Coca" (juego) queda primera en juegos de Colombia por la planta, "Fiscalía" primera en instituciones de Colombia por ser una palabra común, y "olla" y "falla" arriba en dialecto por su sentido general. Una frecuencia alta no dice que el sentido del cue sea frecuente.
- Los candidatos de varias palabras no se midieron y van al final de su casilla, en orden alfabético. Lo mismo los que tienen artículo en la forma usada en el registro del paso 1 ("la lleva", "las traes").
- Algunos lemas dan cero o casi cero aunque la palabra es común (por ejemplo "empanada", "lechona", "berraco"), probablemente por cómo CORPES lematiza. Esos ceros no significan que la palabra no se use.
- Siete lemas muy frecuentes (Fiscalía, camión, gato, mina, padre, pasillo, avión) no terminaron la consulta completa; se tomaron las cifras por país, que sí cargaron, y "triunfo" quedó sin cifra.

Por estas razones el orden sirve para decidir por dónde empieza el paso 3, no para descartar nada.

## Avisos que ya se ven

- 12 candidatos llevan nota de posible falla de C4 tal como están escritos, porque tienen gentilicio o región (por ejemplo tamal tolimense, mole poblano, banda sinaloense, jarabe tapatío). Algunos pueden pasar con otra forma, como ya se hizo con "mute" en vez de "mute santandereano".
- 13 candidatos repetidos por el modelo o por CHOCLO ya se habían descartado en el paso 1 por C2 o C3 (tejo, guayabo, tusa, pambazo, corrido, son jarocho, malambo y otros). Quedan en el registro con ese estado y no cuentan como disponibles.
- CHOCLO marca otros países para varios candidatos (por ejemplo bocadillo con Costa Rica, carimañola, calentado). Está en la columna de notas.

## Pendiente

1. LatamGPT: no se envió nada. Copuchat guarda y puede publicar lo que recibe, y falta el OK explícito del investigador sobre el texto de la plantilla. La fuente queda pendiente.
2. Sonnet 5.5: si el equipo quiere que las propuestas de modelo salgan de Sonnet 5.5 como dice el plan, hay que correr la misma plantilla en una sesión con ese modelo y agregar el registro como `gen-...-03`.
3. Juegos: hacen falta más candidatos, sobre todo para México y Argentina. Opciones: juegos de mesa de marca con editor del país, otra lista escrita por país, y la plantilla en LatamGPT.
4. DEM: consulta manual para las palabras mexicanas de dialecto, cuando se haga el paso 3.
5. MX05 (alberca): decisión del investigador, sin cambios aquí.
