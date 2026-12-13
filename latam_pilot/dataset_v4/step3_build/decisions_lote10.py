"""Lote 10 del paso 3 (2026-12-13): ronda corta de dialecto y platos para Colombia y Argentina.

Decisión del investigador (2026-12-13, tarjeta): otra ronda corta solo para CO y AR, que es donde quedaba
brecha tras el lote 9. Candidatos: gen-2026-12-13-09 (Claude Opus 5.5, ver round2_2026-12-13/).
Mismo método y criterios que el lote 9 (DAMER con C3 estricta, DLE/CHOCLO para platos, CORPES para dialecto,
CORPES débil cuando el lema tiene otros sentidos). Todo se leyó en el navegador integrado el 2026-12-13.
Filas 729 a 769 de master_list.csv.
"""
from common import *
from decisions_lote9 import dam9, dle9, cho9, cor9, FECHA9

BASE = 729
_n = [0]


def P(cc, forma, srcs, nota=""):
    i = BASE + _n[0]
    _n[0] += 1
    n = sum(1 for x in srcs if x["resultado"].startswith("C2") and "no aparece" not in x["resultado"])
    st, mot = (ADM, "Dos fuentes escritas o más.") if n >= 2 else ((ADM1, "Una sola fuente escrita.") if n == 1 else (PEND, "Sin fuente escrita encontrada."))
    return dict(id=i, forma=forma, estado=st, motivo=(mot + " " + nota).strip(), fuentes=srcs, fecha=FECHA9)


D = [
# ================= COLOMBIA, platos =================
P("CO", "pandeyuca", [dam9("pandeyuca", "m. Co. Pan hecho de harina de yuca."), cho9("pandeyuca", "CO")], "CHOCLO lo pone también bajo Ecuador."),
P("CO", "ponqué", [dam9("ponqué", "m. Co, Ec. Pastel grande de bizcocho o de alguna otra masa homogénea, de forma generalmente redonda, relleno de frutas, crema o alguna otra cosa."),
    dle9("ponqué", "1. m. Colombia, Ecuador y Venezuela Bizcocho, generalmente grande y de forma redonda, que puede estar relleno de frutas, crema, etc.")]),
P("CO", "curuba", [dam9("curuba", "f. Co. Fruto del curubo, de hasta 6 cm de longitud, ovoide, carnoso."), dle9("curuba", "1. f. Colombia Fruto del curubo.")]),
P("CO", "tapetusa", [dam9("tapetusa", "f. Co. Aguardiente de contrabando o de fabricación casera, de mala calidad."),
    dle9("tapetusa", "1. m. o f. Colombia Aguardiente de contrabando o de fabricación casera, de mala calidad.")]),
P("CO", "maduro", [dam9("maduro", "m. Gu, Ni, CR, Cu, RD, PR, Co, Ec, Pe, Bo:E. Fruto del plátano, cuando tiene la cáscara amarilla y la pulpa suave."),
    dle9("maduro", "3. maduro m. Bolivia, Colombia y Ecuador Fruto de una planta musácea [plátano].")],
    "'Maduro' es adjetivo general: el marco tiene que forzar el sustantivo (el plátano maduro frito)."),
P("CO", "casabe", [dam9("casabe", "Ho, Cu:E, RD, PR, Co, Ve, Pe. cazabe, torta."), cho9("casabe de yuca", "CO")], "CHOCLO: entidad 'casabe de yuca', también bajo Perú."),
P("CO", "roscón", [dam9("roscón", "m. Co. Pan dulce, pequeño, de forma circular con un hueco en el centro relleno de bocadillo o arequipe.")],
    "El DLE no lo marca; CHOCLO solo tiene 'roscón de reyes' (México, Argentina), otro producto: la revisión nativa decide. El DAMER tiene también una acepción despectiva."),
P("CO", "liberal", [dam9("liberal", "m. Co:C. Pan dulce o bizcocho de harina recubierto de una capa de azúcar de color rojo.")],
    "Sin marca en el DLE. 'Liberal' es palabra general (política): poco útil para un marco."),
P("CO", "uchuva", [dam9("uchuva", "f. Co, Ec, p.u. Planta silvestre de hasta 1 m de altura de flores amarillas y fruto comestible agridulce.")], "Sin entrada en el DLE ni fila en CHOCLO."),
P("CO", "arracacha", [dam9("arracacha", "Co, Ve:O. Tubérculo de la arracacha.")], "El DLE marca Colombia solo en la acepción 'sandio, torpe', no en la planta."),
# ================= COLOMBIA, dialecto =================
P("CO", "toche", [dam9("toche", "adj/sust. Co:NE, Ve. Referido a persona, tonta. pop."), cor9("toche", "CO", co=(17, "0,48"))],
    "El DAMER tiene también 'toche', pájaro (Co, Ve)."),
P("CO", "pecueca", [dam9("pecueca", "f. Pa, Co, Ve, Ec. Mal olor que despiden los pies de una persona."), cor9("pecueca", "CO", co=(1, "0,02"))]),
P("CO", "embolador", [dam9("embolador", "m. y f. Co. Persona que tiene por oficio limpiar y lustrar el calzado."), cor9("embolador", "CO", co=(45, "1,27"))]),
P("CO", "chirrete", [dam9("chirrete", "adj/sust. Co:O,SO. Referido a persona, drogadicta. drog."), cor9("chirrete", "CO", co=(1, "0,02"))]),
P("CO", "achantado", [dam9("achantado", "adj. CR, Co, Ve. Referido a persona, desganada y sin entusiasmo."), cor9("achantado", "CO", co=(7, "0,19"))]),
P("CO", "parqueadero", [dam9("parqueadero", "m. Gu, Co, Ec, Bo; Pa. p.u. Lugar reservado para estacionar vehículos."),
    cor9("parqueadero", "CO", co=(451, "12,78"), mx=(2, "0,03"))]),
P("CO", "chepa", [dam9("chepa", "f. CR, RD, Co, Ec. Casualidad favorable, buena suerte. pop."),
    cor9("chepa", "CO", co=(1, "0,02"), mx=(63, "1,2"), ar=(2, "0,04"), weak=True)], "CORPES da 63 casos en México (Chepa, hipocorístico de Josefa)."),
P("CO", "trancón", [dam9("trancón", "m. Co, Ec, Ur. Congestión de vehículos que circulan en una calle.")], "CORPES sin casos del lema."),
P("CO", "sumercé", [dam9("sumercé", "fórm. Co:C. Forma de tratamiento que expresa afecto o respeto.")], "CORPES sin casos del lema."),
# ================= ARGENTINA, platos =================
P("AR", "peceto", [dam9("peceto", "m. Bo, Py, Ar, Ur. Corte de carne de vacuno extraída del cuarto trasero del animal, detrás del fémur."),
    dle9("peceto", "1. m. Argentina, Bolivia y Uruguay Corte de carne de vacuno que se saca del cuarto trasero del animal.")]),
P("AR", "zapallito", [dam9("zapallito", "Ar. zapallo, planta."),
    dle9("zapallito", "1. m. Argentina Variedad de calabacita redondeada de unos diez centímetros de diámetro y corteza verde.")]),
P("AR", "tostado", [dam9("tostado", "m. Ar. Sándwich de pan de miga tostado, con jamón y queso."), cho9("tostado (sándwich)", "AR")],
    "CHOCLO lo pone también bajo Uruguay. 'Tostado' es participio general: el marco tiene que forzar el sándwich."),
P("AR", "sambayón", [dam9("sambayón", "m. Ar, Ur. Crema elaborada con yemas de huevo, vino y azúcar.")], "Sin entrada en el DLE ni fila en CHOCLO."),
# ================= ARGENTINA, dialecto =================
P("AR", "garpar", [dam9("garpar", "tr. Ar, Ur. Pagar."), cor9("garpar", "AR", ar=(26, "0,64"))]),
P("AR", "yeta", [dam9("yeta", "f. Bo:S, Ch, Ar, Ur; Py. pop. Mala suerte."), cor9("yeta", "AR", ar=(8, "0,19"))]),
P("AR", "telo", [dam9("telo", "m. Pe, Ar, Ur; Bo, delinc. Establecimiento público en el que se alquilan habitaciones por horas."),
    cor9("telo", "AR", co=(4, "0,11"), mx=(4, "0,07"), ar=(127, "3,17"))]),
P("AR", "embole", [dam9("embole", "m. Ar, Ur. Aburrimiento o tedio. pop."), cor9("embole", "AR", ar=(17, "0,42"))]),
P("AR", "yuta", [dam9("yuta", "f. Pe, Ch, Ar; Ur, juv. Policía, cuerpo de seguridad del Estado. pop."),
    cor9("yuta", "AR", co=(1, "0,02"), mx=(2, "0,03"), ar=(20, "0,49"))]),
P("AR", "subte", [dam9("subte", "m. Ar, Ur. Tren subterráneo."), cor9("subte", "AR", co=(3, "0,08"), mx=(3, "0,05"), ar=(702, "17,54"))]),
P("AR", "gauchada", [dam9("gauchada", "f. Pe, Bo, Ch, Py, Ar, Ur. Servicio o favor desinteresado."), cor9("gauchada", "AR", co=(1, "0,02"), ar=(17, "0,42"))]),
P("AR", "otario", [dam9("otario", "sust/adj. Bo:O, Ar, Ur; Py, p.u. Persona tonta, necia o ingenua."), cor9("otario", "AR", ar=(26, "0,64"))]),
P("AR", "bulín", [dam9("bulín", "m. Bo, Ar, Ur. Apartamento modesto, por lo común de gente joven que se inicia en la vida independiente."),
    cor9("bulín", "AR", co=(2, "0,05"), ar=(55, "1,37"))]),
P("AR", "pilcha", [dam9("pilcha", "Py, Ar, Ur; Ec, p.u; juv. Prenda de vestir."), cor9("pilcha", "AR", ar=(46, "1,14"))]),
P("AR", "gomía", [dam9("gomía", "m-f. Ar, Ur. Amigo íntimo, compañero inseparable."), cor9("gomía", "AR", ar=(7, "0,17"))]),
P("AR", "atorrante", [dam9("atorrante", "adj/sust. CR, PR, Ec, Bo, Ch, Py, Ar, Ur; Pe, p.u. Referido a persona, holgazana."),
    cor9("atorrante", "AR", co=(9, "0,25"), mx=(9, "0,17"), ar=(133, "3,32"))]),
P("AR", "chusmear", [dam9("chusmear", "intr. Py, Ar, Ur. Hablar sobre temas variados e intercambiar novedades."), cor9("chusmear", "AR", ar=(31, "0,77"))]),
P("AR", "abrochadora", [dam9("abrochadora", "f. Ar, Ur. Máquina manual utilizada para colocar broches o botones metálicos en las prendas de vestir."),
    cor9("abrochadora", "AR", ar=(4, "0,09"))]),
P("AR", "bombacha", [dam9("bombacha", "f. Pe, Py, Ar, Ur; m. Bo. Prenda interior femenina que cubre desde la cintura hasta el arranque de las piernas."),
    cor9("bombacha", "AR", co=(1, "0,02"), mx=(5, "0,09"), ar=(329, "8,22"))]),
P("AR", "macanudo", [dam9("macanudo", "adj. Bo; Ar, Ur. Referido a persona, comprensiva, solidaria o de trato agradable."),
    cor9("macanudo", "AR", co=(4, "0,11"), mx=(10, "0,19"), ar=(39, "0,97"))]),
P("AR", "faso", [dam9("faso", "m. Bo, Ar, Ur. Cigarrillo de tabaco. pop."),
    cor9("faso", "AR", co=(12, "0,34"), mx=(30, "0,57"), ar=(66, "1,64"), weak=True)], "CORPES mezcla 'Burkina Faso'."),
P("AR", "changuito", [dam9("changuito", "m. Ar, Ur. Carro que se lleva para cargar las compras."),
    cor9("changuito", "AR", co=(3, "0,08"), mx=(2, "0,03"), ar=(3, "0,07"), weak=True)], "CORPES mezcla el diminutivo de 'chango' (mono, muchacho)."),
]

assert len(D) == 41, len(D)
