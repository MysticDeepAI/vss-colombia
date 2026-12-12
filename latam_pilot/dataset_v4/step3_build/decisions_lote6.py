"""Lote 6 del paso 3 (2026-12-12): segundas fuentes para Argentina (juegos, música, platos).

Misma receta que el lote 5: sitios oficiales para artistas, DAMER y DLE para géneros, juegos y platos,
páginas oficiales argentinas (argentina.gob.ar, cultura.gob.ar) para juegos que solo tenían el DAMER.
Todo se leyó en el navegador integrado el 2026-12-12.

OVR: decisiones de lotes anteriores que cambian porque se sumó una fuente.
D: candidatos nuevos (filas 647 a 660 de master_list.csv).
"""
from common import *
from decisions_lote5 import dam5, dle5, site, gov, upgrade, new

OVR = [
# ================= ARGENTINA, juegos =================
upgrade(636, [gov("Subsecretaría de Deportes, Juegos Nacionales Evita (argentina.gob.ar)",
    "https://www.argentina.gob.ar/turismoydeportes/juegosevita/pelota-paleta",
    "La Pelota Paleta es una disciplina que se originó a principios del siglo XX y es una variante argentina del juego original de Pelota Vasca.",
    "sitio oficial del Gobierno de Argentina")],
    "Locución del DAMER (Ar) y página de los Juegos Evita. Es también un deporte."),
upgrade(75, [gov("Museo Histórico Nacional (cultura.gob.ar)",
    "https://museohistoriconacional.cultura.gob.ar/actividad/metegoooooool-2/",
    "¿Estás preparado/a para romperla con tu equipo en el metegol? Aceitá esas muñecas y sumate al taller de técnica y estrategia de metegol.",
    "sitio oficial de un museo nacional de Argentina que lo presenta como juego")],
    "DAMER (Py, Ar) y Museo Histórico Nacional."),
# ================= ARGENTINA, música =================
upgrade(566, [site("https://www.mercedessosa.org/la-fundacion/",
    "Nuestra muestra permanente de Mercedes Sosa «La Voz de la Tierra» es un homenaje a nuestra querida gran artista tucumana, quien llevó la música argentina por el mundo.",
    who="sitio oficial de la Fundación Mercedes Sosa")],
    "CHOCLO y sitio de la Fundación Mercedes Sosa (la artista murió en 2009; la fundación administra su legado)."),
# ================= ARGENTINA, platos =================
upgrade(468, [dle5("bizcochito", "1. m. Argentina Pan pequeño y redondo, por lo común salado, hecho con harina, levadura y grasa.")],
    "CHOCLO y DLE ('bizcochito', con la acepción del plato). El DAMER solo tiene un 'bizcochito' de Venezuela, otro dulce."),
upgrade(486, [dle5("pastelito", "1. m. Argentina Dulce hecho con dos cuadrados de masa hojaldrada superpuestos de manera irregular, relleno por lo común con dulce de membrillo o de batata, frito y cubier"),
              dam5("pastelito", "I.1.m. Ar. Postre hecho con masa de harina, grasa, agua y sal, rellena con un dado de dulce de membrillo o batata, que se fríe y luego se baña en almíbar.")],
    "CHOCLO, DLE y DAMER ('pastelito'; las otras acepciones del DAMER son de Ho, Ni, RD y Pa). 'Criollos' no es gentilicio."),
]

D = [
# ================= ARGENTINA, juegos =================
new(647, "tinenti", "AR",
    dam=("tinenti", "I.1.f. Ar. Juego infantil en el que se usan cinco piedras pequeñas y que consiste en recoger rápidamente las más posibles de cuatro colocadas en el suelo antes de agarrar una que se ha arrojado al aire."),
    dl=("tinenti", "1. m. Argentina payana (➝ 1)."),
    nota="Hallado en el DAMER. Es el mismo juego que la payana (id 73), con otro nombre: el paso 6 decide si entran los dos."),
new(648, "figuritas", "AR",
    dam=("figurita", "I.1.f. Ni, Pe, Py, Ar, Ur; Bo, pop. Estampa o tarjeta, generalmente pequeña, ilustrada con dibujos o fotografías, que coleccionan y utilizan en juegos los niños."),
    dl=("figurita", "1. f. Argentina, Bolivia, Nicaragua y Uruguay Estampa, papel o tarjeta con figuras en colores, especialmente la de pequeño tamaño destinada a juegos y colecciones propios de niños."),
    nota="Hallado en el DAMER. Es un objeto con el que se juega más que un juego: el paso 6 decide si cuenta en la casilla."),
new(649, "rango", "AR",
    dam=("rango", "I.1.m. Ar, Ur. Juego infantil en el que un niño va saltando por encima de otros que están encorvados y puestos en fila."),
    nota="Hallado en el DAMER; el DLE no tiene la acepción. 'Rango' es también palabra general (categoría)."),
new(650, "poliladrón", "AR",
    dam=("poliladrón", "I.1.m. Ar, Ur. Juego infantil en el que un grupo de niños que son los policías persigue a otro que son los ladrones."),
    nota="Hallado en el DAMER; el DLE no lo tiene."),
# ================= ARGENTINA, música =================
new(651, "Luciano Pereyra", "AR", cho="Luciano Pereyra",
    extra=[site("https://lucianopereyra.com/sobre-mi/",
        "Luciano Pereyra es una de las figuras más queridas, versátiles y convocantes de la música argentina en la actualidad.")],
    nota="Entidad de CHOCLO y sitio oficial."),
new(652, "Teresa Parodi", "AR", cho="Teresa Parodi",
    extra=[site("https://www.teresaparodi.com.ar/wp/",
        "Cuarenta y dos años de trabajo creativo incesante que, con su sello inconfundible y luz propia, forman parte integrante del acervo cultural argentino y latinoamericano.")],
    nota="Entidad de CHOCLO y sitio oficial."),
new(653, "firmeza", "AR", cho="Firmeza",
    dam=("firmeza", "I.1.f. Ar, Ur. Danza folclórica de pareja suelta, ritmo vivo y carácter picaresco, en la que las parejas ejecutan los pasos y figuras que se indican en el estribillo cantado."),
    dl=("firmeza", "3. f. Argentina y Uruguay Baile popular de galanteo, de pareja suelta, cuyos pasos y movimientos van ejecutándose según las órdenes expresadas en el estribillo, que siempre es cant"),
    nota="'Firmeza' es palabra general en español: el marco tiene que forzar la danza."),
new(654, "payada", "AR", cho="Payada",
    dam=("payada", "2.f. Pe, Bo, Ch, Ar, Ur. Canto del payador, cantor."),
    dl=("payada", "1.a. f. Argentina, Bolivia, Chile y Uruguay Canto del payador."),
    nota="CHOCLO la pone también bajo Chile (fuera del estudio)."),
new(655, "erke", "AR", cho="erke",
    dam=("erke", "I.1.m. Bo, Ch:N, Ar:NO. Instrumento musical de viento compuesto por una larga caña hueca y un pabellón que puede estar hecho de diferentes materiales; produce un sonido grave y potente y se utiliza en procesiones y bailes populares."),
    nota="Uso regional (noroeste). CHOCLO lo pone también bajo Bolivia."),
new(656, "estilo", "AR", cho="Estilo (folclore)",
    dam=("estilo", "I.1.m. Ar, Ur. Composición musical de origen popular, para guitarra y canto, de carácter evocativo y espíritu melancólico."),
    dl=("estilo", "6.a. m. Argentina y Uruguay Composición musical de origen popular, para guitarra y canto, de carácter evocativo y espíritu melancólico."),
    nota="Pasa las reglas, pero 'estilo' es una palabra muy general: es difícil escribir un marco que fuerce el género. Probable baja en el paso 6."),
new(657, "huella", "AR", cho="Huella (danza)",
    dam=("huella", "II.1.f. Ar, Ur. Baile campero de pareja suelta y paso moderadamente suave y cadencioso, cuyas coplas en seguidilla se acompañan con guitarra."),
    c3=("El DLE registra 'huella' para México (camino hecho por el paso de personas o animales).",
        [dle5("huella", "3.b. f. Argentina, Bolivia, Chile, Ecuador, México, Nicaragua, Paraguay, Perú, Uruguay y Venezuela Camino hecho por el paso, más o menos frecuente, de pers", "C3: falla, México.")])),
# ================= ARGENTINA, platos =================
new(658, "achuras", "AR",
    dam=("achura", "I.1.f. Pe:S, Bo:S, Py, Ur; f. pl. Ar. Víscera de una res; es comestible."),
    dl=("achura", "1. f. Argentina, Paraguay y Uruguay Víscera comestible de una res.U. m. en pl."),
    nota="Hallado al buscar segundas fuentes. En Argentina se usa en plural."),
new(659, "chinchulines", "AR",
    dam=("chinchulín", "I.1.m. Ec, Ch, Ar, Ur; Bo, pop + cult → espon. Intestino delgado comestible de ovinos o vacunos."),
    dl=("chinchulín", "1. m. Argentina, Bolivia y Uruguay Intestino delgado comestible de ovinos o vacunos."),
    nota="Hallado al buscar segundas fuentes. Las otras acepciones del DAMER son de El Salvador."),
new(660, "matambre", "AR",
    dam=("matambre", "I.1.m. Pe, Bo, Py, Ar, Ur. Capa de carne que se saca de entre el cuero y el costillar de vacunos y porcinos."),
    dl=("matambre", "1.a. m. Argentina, Bolivia, Paraguay y Uruguay Capa de carne que se saca de entre el cuero y el costillar de vacunos y porcinos."),
    nota="Hallado al buscar segundas fuentes. Las otras acepciones del DAMER son de Argentina y Honduras."),
]
