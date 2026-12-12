"""Lote 5 del paso 3 (2026-12-12): segundas fuentes para las casillas cortas.

Mismas reglas que los lotes 1 a 4 (C2 con dos fuentes escritas, C3 estricta, C4 en la forma del cue).
Se buscaron sitios oficiales para los artistas que solo tenían CHOCLO, diccionarios para los géneros e
instrumentos, y fuentes escritas oficiales (gob.mx, sep.gob.mx, gov.co) para los juegos que solo tenían
el DAMER. Todo se leyó en el navegador integrado el 2026-12-12. El DEM no se consultó.

OVR: decisiones de lotes anteriores que cambian porque se sumó una fuente.
D: candidatos nuevos (filas 637 a 646 de master_list.csv).
"""
import csv, os, re, importlib
from common import *

FECHA5 = "2026-12-12"
BROWSER5 = "Leído en el navegador integrado el 2026-12-12; cita copiada de la página."
_M = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "master_list.csv"))))


def _f(src):
    src = dict(src)
    src["nota"] = src["nota"].replace("2026-12-09", FECHA5)
    src["fecha"] = FECHA5
    return src


def dam5(word, quote, result="C2: marca del país. C3: sin los otros dos países del estudio."):
    return _f(damer(word, quote, result))


def dle5(word, quote, result="C2: el DLE lo ubica en el país. C3: sin los otros dos países del estudio."):
    return _f(dle(word, quote, result))


def site(url, quote, who="sitio oficial del artista"):
    return dict(fuente="Sitio oficial", url=url, edicion="página web", cita=quote,
                resultado=f"C2: {who}; lo ubica en el país", nota=BROWSER5, fecha=FECHA5)


def gov(fuente, url, quote, what):
    return dict(fuente=fuente, url=url, edicion="página web", cita=quote,
                resultado=f"C2: {what}", nota=BROWSER5, fecha=FECHA5)


def _n(fuentes):
    return sum(1 for x in fuentes if x["resultado"].startswith("C2") and "no aparece" not in x["resultado"])


def upgrade(i, extra, nota):
    """Toma la decisión de un lote anterior, le suma fuentes y recalcula el estado."""
    base = None
    for mod in ("decisions_juegos", "decisions_instituciones", "decisions_colombia", "decisions_mexico_argentina"):
        for d in importlib.import_module(mod).D:
            if d["id"] == i:
                base = d
    assert base is not None and base["estado"] in (ADM1, PEND), (i, base and base["estado"])
    f = base["fuentes"] + extra
    n = _n(f)
    st = ADM if n >= 2 else (ADM1 if n == 1 else PEND)
    mot = ("Dos fuentes escritas o más." if n >= 2 else "Una sola fuente escrita.") + " " + nota
    return dict(id=i, forma=base["forma"], estado=st, motivo=mot.strip(), fuentes=f, fecha=FECHA5,
                antes=base["estado"])


def new(i, forma, cc, **kw):
    d = auto(i, forma, cc, **kw)
    d["fuentes"] = [_f(x) if x.get("fuente") in ("DAMER", "DLE") else dict(x, fecha=FECHA5) for x in d["fuentes"]]
    d["fecha"] = FECHA5
    return d


OVR = [
# ================= MÉXICO, música: artistas con sitio oficial =================
upgrade(383, [site("https://www.natalialafourcade.com.mx/es/biografia",
    "Natalia Lafourcade es una compositora, artista, cantante y productora musical mexicana que se ha convertido en una de las voces fundamentales de la cultura popular latina de este siglo.")],
    "CHOCLO y sitio oficial (biografía)."),
upgrade(384, [site("https://www.pepeaguilar.com/biography?lang=es", "Pepe Aguilar: Un Ícono de la Música Mexicana")],
    "CHOCLO y sitio oficial (biografía; la cita es el título de la sección)."),
upgrade(380, [site("https://joansebastianoficial.com/", "Nació el 8 de abril de 1951 en la localidad de Juliantla, Guerrero, México.")],
    "CHOCLO y sitio oficial."),
upgrade(396, [site("https://historia.vicentefernandez.mx/",
    "Para este punto de su carrera Vicente no era tan conocido en toda la República Mexicana, pero se empezaba a escuchar por sus giras en caravanas artísticas donde era el que abría dichos conciertos.")],
    "CHOCLO y sitio oficial (historia.vicentefernandez.mx, sección del sitio vicentefernandez.mx)."),
upgrade(381, [site("https://liladowns.mx/",
    "Una artista que reivindica sus raíces mexicanas a través de los idiomas mixteco, zapoteco, maya, purépecha y náhuatl.")],
    "CHOCLO y sitio oficial."),
# ================= MÉXICO, música: género con diccionario =================
upgrade(385, [dam5("pirecua", "I.1.f. Mx. Canción tradicional de un grupo indígena de Michoacán."),
              dle5("pirecua", "1. f. México Canción tradicional tarasca, cantada en esta lengua, típica de Michoacán y generalmente de tema amoroso.")],
    "Los diccionarios lo escriben 'pirecua' (el lote 4 buscó 'pirekua' y no lo halló); la grafía del cue se fija con el marco."),
# ================= MÉXICO, juegos =================
upgrade(402, [gov("SEP, Nueva Escuela Mexicana Digital", "https://nuevaescuelamexicana.sep.gob.mx/contenido/coleccion/a-b-c-ch-d-basta/",
    "¡A, b, c, ch, d, … basta! […] el primero en terminar de escribir las palabras en cada una de las cuatro columnas, dirá basta y contará del uno al diez",
    "ficha escolar de la Secretaría de Educación Pública de México que describe el juego")],
    "DAMER (Mx, Gu) y ficha de la SEP."),
upgrade(408, [gov("Secretaría de Cultura (gob.mx)", "https://www.gob.mx/cultura/articulos/la-charreria-es-ya-patrimonio-cultural-inmaterial-de-la-humanidad",
    "Se le conoce como nuestro “deporte nacional” porque su práctica es parte de la cultura intrínseca de México; nos referimos a la charrería que, recientemente fue reconocida por la UNESCO como Patrimonio Cultural Inmaterial de la Humanidad.",
    "sitio oficial de la Secretaría de Cultura de México")],
    "DAMER y Secretaría de Cultura. Sigue siendo más deporte o tradición que juego: el paso 6 decide si cuenta en la casilla."),
# ================= COLOMBIA, juegos =================
upgrade(13, [gov("BibloRed (Red Distrital de Bibliotecas Públicas de Bogotá, gov.co)", "https://www.biblored.gov.co/programate/juguemos-la-lleva",
    "A los niños les encanta jugar, por eso este mes exploraremos el juego tradicional de la lleva.",
    "sitio oficial de una entidad pública de Colombia que lo llama juego tradicional")],
    "DAMER (Co:C, Pa) y BibloRed."),
upgrade(633, [gov("BibloRed (Red Distrital de Bibliotecas Públicas de Bogotá, gov.co)", "https://www.biblored.gov.co/programate/diviertete-con-el-juego-tradicional-telefono-roto",
    "¡Diviértete con el juego tradicional teléfono roto!",
    "sitio oficial de una entidad pública de Colombia que lo llama juego tradicional")],
    "Locución del DAMER marcada solo para Colombia y BibloRed."),
upgrade(220, [gov("Cámara de Representantes de Colombia (gov.co)", "https://www.camara.gov.co/el-juego-tradicional-de-la-chaza-sera-reconocido-como-deporte-nacional/",
    "El juego tradicional de la Chaza será reconocido como deporte nacional",
    "sitio oficial del Congreso de Colombia; la cita es el título de la noticia")],
    "DAMER (Co:SO) y Cámara de Representantes. La página la llama también deporte (se juega con raqueta)."),
]

D = [
# ================= MÉXICO, música: candidatos nuevos =================
new(637, "Juan Gabriel", "MX", cho="Juan Gabriel",
    extra=[site("https://juangabriel.mx/", "UNO DE LOS CANTAUTORES MEXICANOS MÁS IMPORTANTES")],
    nota="Entidad de CHOCLO (solo bajo México) y sitio oficial."),
new(638, "Guadalupe Pineda", "MX", cho="Guadalupe Pineda",
    extra=[site("https://guadalupepineda.com/acerca/biography/",
        "She is the only Mexican artist included in global music collections such as France’s Buddha Bar and Italy’s Montecarlo Collection.")],
    nota="Entidad de CHOCLO (solo bajo México) y sitio oficial (biografía en inglés)."),
new(639, "Aída Cuevas", "MX", cho="Aída Cuevas",
    extra=[site("https://www.aidacuevas.com/",
        "Aída Cuevas, conocida como “La Reina de la Música Ranchera”, es una de las voces más icónicas y representativas de la música tradicional mexicana.")],
    nota="Entidad de CHOCLO (solo bajo México) y sitio oficial."),
new(640, "Ezequiel Peña", "MX", cho="Ezequiel Peña",
    extra=[site("https://chequepena.com/", "Ezequiel Peña – El Charro de México")],
    nota="Entidad de CHOCLO (solo bajo México) y sitio oficial (la cita es el título de la página)."),
new(641, "jarabe", "MX", cho="Jarabe (música)",
    dam=("jarabe", "I.1.m. Mx, Ni. Danza popular en pareja, influida por bailes españoles como la jota."),
    dl=("jarabe", "2. m. México Danza popular en pareja, influida por bailes españoles como la jota."),
    nota="C3 sobre las acepciones del lema; la locución 'jarabe tapatío' (Mx, Co en el DAMER) no cuenta para un cue de una palabra, como en el lote 2. 'Jarabe' es también 'almíbar' en español general: el marco tiene que forzar la danza."),
new(642, "huéhuetl", "MX", cho="Huéhuetl",
    dam=("huéhuetl", "I.1.m. Mx. Tambor alargado, construido con un tronco de árbol hueco y cubierto con piel; se emplea en fiestas religiosas y tradicionales."),
    dl=("huéhuetl", "1. m. México Tambor alargado construido a partir de un tronco de árbol hueco, con la abertura superior cubierta con piel, que se usa en fiestas religiosas y tradicionales."),
    nota="CHOCLO lo pone también bajo Guatemala (país fuera del estudio)."),
new(643, "jarana", "MX",
    dam=("jarana", "I.1.f. Mx. Música tradicional de la península de Yucatán que se enmarca en el género del son."),
    dl=("jarana", "4. f. México Instrumento de cuerda parecido a una guitarra pequeña."),
    nota="Hallada en el DAMER al buscar segundas fuentes. Las otras acepciones del DAMER son de RD, PR, Pe, Ho, ES, Ni, CR y Cu. 'Jarana' es también 'diversión bulliciosa' en español general: el marco tiene que forzar la música o el instrumento. 'Jarana jarocha' salió por C4 en el lote 4."),
new(644, "teponastle", "MX",
    dam=("teponastle", "I.1.m. Mx, Gu. Instrumento musical indígena, parecido a un tambor pequeño."),
    dl=("teponastle", "1. m. México Instrumento musical indígena, parecido a un tambor pequeño."),
    nota="Hallado en el DAMER al buscar segundas fuentes. CHOCLO tiene 'Teponaztli' bajo Guatemala y El Salvador, no bajo México."),
# ================= MÉXICO, juegos =================
new(645, "papalote", "MX",
    dam=("papalote", "I.1.m. Mx, Gu, Ho, Ni, CR, Cu, RD. Cometa de armazón plana y ligera, recubierta de tela o papel y adornada con una cola, que se sujeta con una cuerda y se arroja al aire para que el viento la eleve."),
    dl=("papalote", "1. m. Cuba, Honduras, México y República Dominicana Cometa de papel."),
    nota="Hallado en el DAMER al buscar segundas fuentes. Es un juguete (cometa); el paso 6 decide si cuenta en la casilla de juegos."),
# ================= COLOMBIA, juegos =================
new(646, "turmequé", "CO",
    dam=("turmequé", "I.1.Co:C. tejo, deporte."),
    dl=("turmequé", "1. m. Colombia Juego de origen indígena que consiste en lanzar tejos o discos metálicos para introducirlos en bocines colocados a flor de tierra y enfrentados a una distancia aproximada de unos 30 m."),
    c4="Es el nombre de un municipio de Boyacá; el DAMER dice que el juego se llama así por la población donde se originó. Tiene dos diccionarios con marca de Colombia y ninguno de los otros dos países: si la revisión nativa considera que no nombra un lugar, pasaría."),
]
