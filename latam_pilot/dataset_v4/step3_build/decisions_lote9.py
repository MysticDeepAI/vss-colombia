"""Lote 9 del paso 3 (2026-12-13): ronda nueva de candidatos de platos, música y dialecto.

Candidatos: propuestas de Claude Opus 5.5 con la plantilla fija (gen-2026-12-13-08, ver
round2_2026-12-13/). De 190 propuestas nuevas, el barrido del DAMER (damer_scan_2026-12-13.txt) dejó
solo las que tienen marca del país y ninguna marca de los otros dos países del estudio (C3 estricta);
las que ya estaban en el núcleo o en la lista maestra se quitaron antes. Aquí van las 66 que quedan.

C2 por tipo (tabla del plan): platos y música = DAMER + DLE con marca del país o CHOCLO;
dialecto = DAMER + ejemplos de CORPES del país. Todo se leyó en el navegador integrado el
2026-12-13 (DAMER y DLE por fetch desde sus pestañas, CORPES por lema). El DEM no se consultó.

CORPES cuenta todas las acepciones del lema. Cuando la palabra tiene un sentido general o es también
un apellido (gil, bardo, posta, piola, morro, guache), CORPES no separa la acepción con marca y no
cuenta como segunda fuente (mismo criterio que ARCA en el lote 2): quedan con una fuente.
"""
from common import *
from decisions_lote8 import corpes8

FECHA9 = "2026-12-13"
NOTA9 = "Leído en el navegador integrado el 2026-12-13 (fetch desde la pestaña del diccionario); cita copiada de la página."
BASE = 663  # primera fila nueva de master_list.csv


def _fix(src):
    return dict(src, fecha=FECHA9, nota=NOTA9)


def dam9(word, quote):
    return _fix(damer(word, quote, "C2: marca del país. C3: sin los otros dos países del estudio."))


def dle9(word, quote):
    return _fix(dle(word, quote, "C2: el DLE lo ubica en el país. C3: sin los otros dos países del estudio."))


def cho9(entity, cc):
    c = choclo(entity, cc)
    assert c is not None, entity
    return dict(c, fecha=FECHA9)


def cor9(lemma, cc, co=None, mx=None, ar=None, weak=False):
    c = corpes8(lemma, co, mx, ar, cc)
    if weak:
        c = dict(c, resultado="Confirma uso: " + c["resultado"][4:] + " (no cuenta: el lema tiene otros sentidos)")
    return c


_n = [0]


def P(cc, forma, srcs, nota=""):
    """Decide la fila siguiente de la ronda: cuenta fuentes C2 que no son 'no aparece'."""
    i = BASE + _n[0]
    _n[0] += 1
    n = sum(1 for x in srcs if x["resultado"].startswith("C2") and "no aparece" not in x["resultado"])
    st, mot = (ADM, "Dos fuentes escritas o más.") if n >= 2 else ((ADM1, "Una sola fuente escrita.") if n == 1 else (PEND, "Sin fuente escrita encontrada."))
    return dict(id=i, forma=forma, estado=st, motivo=(mot + " " + nota).strip(), fuentes=srcs, fecha=FECHA9)


D = [
# ================= COLOMBIA, platos =================
P("CO", "arequipe", [dam9("arequipe", "arequipe. Co, Ve. manjar blanco."),
    dle9("arequipe", "1. m. Colombia y Venezuela Dulce que se hace con leche azucarada, aromatizada generalmente con vainilla y sometida a cocción lenta y prolongada.")]),
P("CO", "chunchullo", [dam9("chunchullo", "m. y f. Co. Parte del intestino delgado de la res, del cerdo o del cordero, que se come asada o frita."),
    dle9("chunchullo", "1. m. Colombia Parte del intestino delgado de la res, del cerdo o del cordero, que se come asada o frita.")]),
P("CO", "sabajón", [dam9("sabajón", "m. Co. Bebida que se hace mezclando licor, yema de huevo y azúcar."),
    dle9("sabajón", "1. m. Colombia Bebida que se hace mezclando licor, yema de huevo y azúcar.")]),
P("CO", "masato", [dam9("masato", "m. Co, Ve:O, Ec. Bebida elaborada con arroz, piña o maíz, ligeramente fermentados, y agua, clavos de olor, canela y azúcar."),
    cho9("masato", "CO")], "CHOCLO lo pone también bajo Bolivia (fuera del estudio)."),
P("CO", "kumis", [dam9("kumis", "m. Co. Leche cortada y batida que se toma generalmente con azúcar.")], "Sin entrada en el DLE ni fila en CHOCLO."),
P("CO", "peto", [dam9("peto", "m. Co. Alimento que se prepara con granos de maíz enteros y sin hollejo, algunos triturados o cascados, cocidos en leche con azúcar o panela.")],
    "El DLE no tiene la acepción con marca; sin fila en CHOCLO. 'Peto' es también una prenda en español general: el marco tendría que forzar el alimento."),
# ================= COLOMBIA, dialecto =================
P("CO", "atembado", [dam9("atembado", "Co. apendejado. pop + cult → espon ^ desp."), cor9("atembado", "CO", co=(6, "0,17"))]),
P("CO", "chichipato", [dam9("chichipato", "adj/sust. Co. Referido a persona, que escatima en gastos, tacaño."), cor9("chichipato", "CO", co=(7, "0,19"))]),
P("CO", "chanda", [dam9("chanda", "f. Co. Perro que no es de raza."), cor9("chanda", "CO", co=(12, "0,34"))]),
P("CO", "gamín", [dam9("gamín", "m. y f. Co, Ve; Ec, p.u, pop. Niño o joven que vive en la calle mendigando o robando."),
    cor9("gamín", "CO", co=(65, "1,84"), mx=(4, "0,07"), ar=(3, "0,07"))]),
P("CO", "guandoca", [dam9("guandoca", "f. Co. Cárcel. pop ^ fest."), cor9("guandoca", "CO", co=(12, "0,34"))]),
P("CO", "tombo", [dam9("tombo", "m. CR, Co, Ve, Bo, Ur. Miembro del cuerpo de la policía. pop."),
    cor9("tombo", "CO", co=(116, "3,28"), mx=(1, "0,01"), ar=(7, "0,17"))]),
P("CO", "sardino", [dam9("sardino", "Co. pelado, persona joven. pop."), cor9("sardino", "CO", co=(11, "0,31"))]),
P("CO", "mamera", [dam9("mamera", "f. Co. Cosa que produce pereza o aburrimiento. pop."), cor9("mamera", "CO", co=(12, "0,34"))]),
P("CO", "lambón", [dam9("lambón", "adj/sust. Pa, RD, PR, Co, Ec. Referido a persona, aduladora. pop ^ desp."), cor9("lambón", "CO", co=(23, "0,65"))]),
P("CO", "guache", [dam9("guache", "sust/adj. Co, Ve. Persona de modales y comportamientos bruscos, maleducada, patán. pop ^ desp."),
    cor9("guache", "CO", co=(18, "0,51"), mx=(9, "0,17"), ar=(6, "0,14"), weak=True)], "'Guache' es también la técnica de pintura (gouache)."),
P("CO", "berriondo", [dam9("berriondo", "adj/sust. Co. Referido a persona, que desempeña muy bien una actividad u oficio. pop.")], "CORPES sin casos del lema."),
P("CO", "emberracarse", [dam9("emberracar", "tr. Pa, Co. Poner furioso a alguien. pop. (enverracar).")], "CORPES sin casos del lema."),
P("CO", "mamagallista", [dam9("mamagallista", "m-f. Co. Persona que toma el pelo a los demás y se burla de ellos. pop ^ fest.")], "CORPES sin casos del lema."),
P("CO", "pichurria", [dam9("pichurria", "f. Co. Cosa insignificante, de poco valor.")], "CORPES sin casos del lema."),
# ================= MÉXICO, platos =================
P("MX", "ate", [dam9("ate", "m. Mx. Dulce en forma de pasta, hecho a base de la pulpa de alguna fruta, como membrillo, durazno o guayaba, y azúcar."),
    dle9("ate", "1. m. México Pasta dulce o carne hecha de frutas como membrillo, durazno, guayaba, etc."), cho9("ate (dulce)", "MX")]),
P("MX", "birote", [dam9("birote", "m. Mx. Pan blanco bastante salado, en forma de barrita corta y ancha rematada por dos puntas pronunciadas."), cho9("birote", "MX")]),
P("MX", "cocol", [dam9("cocol", "m. Mx. Panecillo con forma de rombo."), dle9("cocol", "1. m. México Panecillo que tiene forma de rombo."), cho9("cocol", "MX")]),
P("MX", "jericalla", [dam9("jericalla", "f. Mx. Dulce hecho con leche, huevo y vainilla, de textura próxima al flan."),
    dle9("jericalla", "1. f. Honduras y México Dulce hecho con leche, huevo, vainilla y caramelo."), cho9("jericalla", "MX")]),
P("MX", "sincronizada", [dam9("sincronizada", "f. Mx. Tortilla de maíz o de trigo rellena de jamón y queso fundido."), cho9("sincronizada", "MX")]),
P("MX", "telera", [dam9("telera", "f. Mx. Pan de sal, de harina de trigo, semicircular, dividido en dos o tres partes paralelas al eje más largo."),
    cho9("telera (pan mexicano)", "MX")], "CHOCLO tiene también 'telera (pan dominicano)' (fuera del estudio)."),
P("MX", "tepache", [dam9("tepache", "m. Mx. Bebida fermentada hecha de piña y azúcar."), dle9("tepache", "1. m. México Bebida fermentada hecha de piña y azúcar."),
    cho9("tepache (bebida alcohólica)", "MX")]),
P("MX", "atole", [dam9("atole", "Mx, Ni, p.u. atol, bebida espesa."),
    dle9("atole", "1. m. Honduras y México Bebida caliente de harina de maíz disuelta en agua o leche, a la que se pueden agregar sabores edulcorantes.")],
    "CHOCLO lo pone bajo Guatemala (fuera del estudio)."),
P("MX", "champurrado", [dam9("champurrado", "m. Mx. Atole de chocolate, bebida caliente de harina de maíz y agua o leche."),
    dle9("champurrado", "2. m. México Atole de maíz con chocolate.")], "CHOCLO lo pone bajo Guatemala (fuera del estudio); el DLE tiene también una acepción de Cuba."),
P("MX", "huitlacoche", [dam9("huitlacoche", "Mx. cuitlacoche."), dle9("huitlacoche", "1. m. México cuitlacoche.")]),
P("MX", "gringa", [dam9("gringa", "f. Mx, Ho. Tortilla doblada que contiene fajitas de carne y queso con algún ingrediente más opcional y algún tipo de salsa.")],
    "El DLE no tiene esta acepción. 'Gringa' es también el femenino de 'gringo': el marco tendría que forzar el plato."),
P("MX", "machaca", [dam9("machaca", "f. Mx. Carne de res deshebrada y seca.")], "El DLE no tiene la acepción con marca; CHOCLO solo tiene 'machaca fest'."),
# ================= MÉXICO, dialecto =================
P("MX", "chapopote", [dam9("chapopote", "Mx, Gu. chapapote, asfalto."), cor9("chapopote", "MX", co=(1, "0,02"), mx=(48, "0,91"))]),
P("MX", "chiquear", [dam9("chiquear", "tr. Mx; Cu, pop + cult → espon. Mimar a una persona, tratarla con mucha consideración."), cor9("chiquear", "MX", mx=(9, "0,17"))]),
P("MX", "híjole", [dam9("híjole", "interj. Mx, Gu, Ho, ES, Ni, Ec, Bo. Expresa asombro o sorpresa. pop."),
    cor9("híjole", "MX", co=(1, "0,02"), mx=(77, "1,47"), ar=(1, "0,02"))]),
P("MX", "órale", [dam9("órale", "interj. Mx, Gu, Ho, ES. Expresa acuerdo, entendimiento o aceptación. pop + cult → espon."), cor9("órale", "MX", mx=(9, "0,17"))]),
P("MX", "jitomate", [dam9("jitomate", "m. Mx, ES, Ni. Tomate."), cor9("jitomate", "MX", mx=(1063, "20,34"))]),
P("MX", "tianguis", [dam9("tianguis", "m. Mx. Mercado provisional que generalmente se instala en determinado lugar un día fijo de la semana."),
    cor9("tianguis", "MX", co=(7, "0,19"), mx=(342, "6,54"))]),
P("MX", "escuincle", [dam9("escuincle", "m. y f. Mx, Ho:O. Niño. rur; pop ^ afec. (escuintle)."),
    cor9("escuincle", "MX", co=(2, "0,05"), mx=(189, "3,61"), ar=(1, "0,02"))]),
P("MX", "tlapalería", [dam9("tlapalería", "f. Mx. Tienda donde se venden utensilios para trabajos de electricidad, albañilería, plomería, carpintería, etc."),
    cor9("tlapalería", "MX", mx=(20, "0,38"))]),
P("MX", "zacate", [dam9("zacate", "m. Mx, Gu, Ho, ES, Ni, CR, Pa. Pasto, hierba usada como forraje. (sacate)."),
    cor9("zacate", "MX", co=(7, "0,19"), mx=(87, "1,66"), ar=(36, "0,89"))], "CORPES tiene 36 casos en Argentina (0,89 por millón): la revisión nativa confirma que no se usa allí."),
P("MX", "ejote", [dam9("ejote", "m. Mx, Gu, Ho, ES. Vaina del frijol cuando está tierna y es comestible."), cor9("ejote", "MX", mx=(94, "1,79"), ar=(1, "0,02"))]),
P("MX", "guajolote", [dam9("guajolote", "m. y f. Mx, Ho, ES, Ni. chompipe."),
    cor9("guajolote", "MX", co=(1, "0,02"), mx=(173, "3,31"), ar=(2, "0,04"))], "Distinto de 'guajolota' (torta de tamal), que ya está en la lista."),
P("MX", "betabel", [dam9("betabel", "m. Mx. Remolacha."), cor9("betabel", "MX", co=(1, "0,02"), mx=(86, "1,64"), ar=(3, "0,07"))]),
P("MX", "cacahuate", [dam9("cacahuate", "m. Mx, Ho, Ni. Cacahuete, planta papilionácea."),
    cor9("cacahuate", "MX", co=(9, "0,25"), mx=(303, "5,79"), ar=(4, "0,09"))]),
P("MX", "morro", [dam9("morro", "m. y f. Mx:N. Muchacho."), cor9("morro", "MX", co=(85, "2,4"), mx=(135, "2,58"), ar=(83, "2,07"), weak=True)],
    "Marca solo del norte de México; 'morro' es también 'hocico' en español general."),
# ================= ARGENTINA, platos y música =================
P("AR", "chimichurri", [dam9("chimichurri", "m. Ar, Ur. Salsa hecha con ajos, perejil, ají picante, sal y vinagre, que se emplea para aderezar la carne."),
    dle9("chimichurri", "1. m. Salsa propia de la Argentina y Uruguay, a base de ajos, perejil, ají picante, sal, aceite y vinagre, que se emplea para aderezar la carne."),
    cho9("chimichurri", "AR")], "CHOCLO lo pone también bajo Paraguay. La definición del DLE nombra el país, el cue no."),
P("AR", "bife", [dam9("bife", "m. Pe, Bo, Ch, Py, Ar, Ur. Lonja de carne para asar.")], "El DLE no lo marca para Argentina; sin fila en CHOCLO."),
P("AR", "bailanta", [dam9("bailanta", "f. Ar. Fiesta popular con baile."), dle9("bailanta", "1.a. f. Argentina Fiesta popular en la que se baila.")]),
# ================= ARGENTINA, dialecto =================
P("AR", "bancar", [dam9("bancar", "tr. Bo, Ar, Ur. Mantener una persona económicamente a alguien. pop + cult → espon."),
    cor9("bancar", "AR", co=(10, "0,28"), mx=(7, "0,13"), ar=(430, "10,74"))]),
P("AR", "chamuyo", [dam9("chamuyo", "m. Pe, Ch, Bo, Ar, Ur. Palabrería que tiene el propósito de impresionar o convencer. (chamullo)."), cor9("chamuyo", "AR", ar=(27, "0,67"))]),
P("AR", "ananá", [dam9("ananá", "Ar, Ur. ananás, planta y fruto."), cor9("ananá", "AR", mx=(3, "0,05"), ar=(9, "0,22"))]),
P("AR", "groso", [dam9("groso", "adj. Ch; Ar, pop. | juv. Referido a persona, sumamente buena o destacada por algo. (grosso)."),
    cor9("groso", "AR", co=(3, "0,08"), mx=(2, "0,03"), ar=(23, "0,57"))]),
P("AR", "cheto", [dam9("cheto", "m. y f. Py, Ar, Ur. juv. Persona que en sus maneras responde a la moda vigente entre la gente de altos ingresos y posición social elevada."),
    cor9("cheto", "AR", mx=(24, "0,45"), ar=(43, "1,07"))], "CORPES tiene 24 casos en México (0,45 por millón): la revisión nativa confirma."),
P("AR", "chomba", [dam9("chomba", "f. Py, Ar. Prenda de punto ligera, poco ceñida y larga hasta la cintura, con mangas cortas y cuello abierto."), cor9("chomba", "AR", ar=(2, "0,04"))]),
P("AR", "chanta", [dam9("chanta", "sust/adj. Bo, Ch, Py, Ar, Ur. Persona que destaca sus propias virtudes o presume de algo que no posee."), cor9("chanta", "AR", ar=(58, "1,44"))]),
P("AR", "escabio", [dam9("escabio", "m. Ar, Ur. Bebida alcohólica. pop."), cor9("escabio", "AR", ar=(7, "0,17"))]),
P("AR", "garrón", [dam9("garrón", "m. Ar, Ur. Situación dificultosa o desagradable. pop."), cor9("garrón", "AR", co=(4, "0,11"), ar=(28, "0,69"))]),
P("AR", "quincho", [dam9("quincho", "m. Py, Ar, Ur. Cobertizo con techo de paja sostenido solo por columnas, que se usa como resguardo en comidas al aire libre."),
    cor9("quincho", "AR", co=(1, "0,02"), mx=(5, "0,09"), ar=(152, "3,79"))]),
P("AR", "mersa", [dam9("mersa", "sust/adj. Ar, Ur. Persona que tiene mal gusto y costumbres poco refinadas."), cor9("mersa", "AR", mx=(1, "0,01"), ar=(13, "0,32"))]),
P("AR", "gil", [dam9("gil", "~ a cuadros. loc. sust/adj. Bo, Ar, Ur. Persona muy tonta. ◆ gil de cuarta."),
    cor9("gil", "AR", co=(231, "6,54"), mx=(115, "2,2"), ar=(168, "4,19"), weak=True)], "'Gil' es también apellido; CORPES da más casos en Colombia."),
P("AR", "bardo", [dam9("bardo", "m. Ar. Error cometido por descuido, precipitación o torpeza."),
    cor9("bardo", "AR", co=(34, "0,96"), mx=(88, "1,68"), ar=(79, "1,97"), weak=True)], "'Bardo' es también 'poeta' en español general."),
P("AR", "posta", [dam9("posta", "adj. Ar. Excelente, óptimo. pop + cult → espon."),
    cor9("posta", "AR", co=(60, "1,7"), mx=(44, "0,84"), ar=(352, "8,79"), weak=True)], "'Posta' tiene sentidos generales (carrera de relevos, puesto sanitario)."),
P("AR", "piola", [dam9("piola", "adj. Bo, Ar, Ur. Referido a persona, comprensiva, solidaria o de trato agradable."),
    cor9("piola", "AR", co=(24, "0,68"), mx=(10, "0,19"), ar=(109, "2,72"), weak=True)], "'Piola' es también 'cuerda delgada' en español general."),
P("AR", "changa", [dam9("changa", "f. Ar, Ur; pl. Ec. Trabajo temporal, generalmente informal, por el que se recibe una remuneración."),
    cor9("changa", "AR", co=(17, "0,48"), mx=(5, "0,09"))], "CORPES no tiene casos en Argentina (sí en Colombia, 17)."),
P("AR", "sánguche", [dam9("sánguche", "m. Ni, CR, Ve, Ch, Ar, Ur. Sándwich, emparedado. pop. (sángüiche).")], "Sin consulta de CORPES en este lote."),
]

assert len(D) == 66, len(D)
