"""Lote 7 del paso 3 (2026-12-12): segundas fuentes para música de Colombia y de México.

Mismas reglas que los lotes anteriores: C2 con dos fuentes escritas, C3 estricta como está en el plan,
C4 en la forma del cue. Fuentes nuevas: sitios oficiales de artistas, páginas oficiales colombianas
(cartagena.gov.co, Secretaría del Senado) y mexicanas (gob.mx, Secretaría de Cultura), y una fila de
CHOCLO que el lote 3 no había cruzado ('Cumbia (Colombia)'). Todo se leyó en el navegador integrado el
2026-12-12. El DEM no se consultó.

OVR: decisiones de lotes anteriores que cambian porque se sumó una fuente.
D: candidatos nuevos (filas 661 y 662 de master_list.csv).
"""
from common import *
from decisions_lote5 import FECHA5, site, gov, upgrade, new


def cho7(entity, cc):
    c = choclo(entity, cc)
    assert c is not None, entity
    return dict(c, fecha=FECHA5)


OVR = [
# ================= COLOMBIA, música =================
upgrade(200, [cho7("Cumbia (Colombia)", "CO")],
    "DLE y CHOCLO (entidad 'Cumbia (Colombia)', solo bajo Colombia; el lote 3 no la había cruzado porque buscó 'Cumbia'). "
    "Sigue la nota del lote 3: la cumbia tiene versiones mexicana y argentina muy difundidas, candidata a coactivación; la revisión nativa decide."),
upgrade(0, [gov("Alcaldía Mayor de Cartagena de Indias (cartagena.gov.co)",
    "https://www.cartagena.gov.co/noticias/consagracion-cultural-champeta-fue-reconocida-como-patrimonio-cultural-inmaterial-nacion",
    "La Alcaldía Mayor de Cartagena celebra la aprobación oficial del Plan Especial de Salvaguardia (PES) del Conjunto de Expresiones Culturales asociadas a la Champeta del Caribe colombiano, declarándola Patrimonio Cultural Inmaterial de la Nación por el Consejo Nacional de Patrimonio Cultural.",
    "sitio oficial de una alcaldía de Colombia; la declara patrimonio de la Nación")],
    "CHOCLO y página de la Alcaldía de Cartagena (declaratoria de patrimonio cultural inmaterial de la Nación)."),
upgrade(216, [gov("Secretaría General del Senado de Colombia (secretariasenado.gov.co), Ley 997 de 2005",
    "http://secretariasenado.gov.co/senado/basedoc/ley_0997_2005.html",
    "ARTÍCULO 1o. Declárese patrimonio cultural y artístico de la Nación el Tiple, como símbolo y expresión de nuestra música y folclor y lo exalta como instrumento autóctono nacional.",
    "ley de Colombia que lo declara instrumento autóctono nacional")],
    "CHOCLO y Ley 997 de 2005 (texto en el sitio de la Secretaría del Senado). 'Tiple' es también la voz aguda en español general: el marco tiene que forzar el instrumento."),
# ================= MÉXICO, música =================
upgrade(370, [gov("Secretaría de Cultura (gob.mx)",
    "https://www.gob.mx/cultura/prensa/los-cardencheros-de-sapioriz-tradicion-vocal-unica-que-se-niega-a-morir",
    "Este canto se originó en la comarca Lagunera de Durango en años posteriores a la Colonia",
    "sitio oficial del Gobierno de México")],
    "CHOCLO y nota de la Secretaría de Cultura. La cita nombra Durango, pero el cue ('canto cardenche') no: pasa C4."),
upgrade(367, [gov("Secretaría de Cultura (gob.mx)",
    "https://www.gob.mx/cultura/prensa/analizan-a-la-musica-nortena-como-simbolo-de-identidad-en-la-franja-fronteriza-noreste-de-mexico-y-el-sur-de-texas",
    "Tras la Revolución Mexicana, dijo, en las primeras décadas del siglo XX, en el noreste de México, una de las razones por las que se comenzó a difundir el gusto por el acordeón, y luego por el bajo sexto, fue la conveniencia de pagar pocas monedas",
    "sitio oficial del Gobierno de México")],
    "CHOCLO y nota de la Secretaría de Cultura. La nota lo liga también al sur de Texas (fuera del estudio)."),
upgrade(373, [gov("Secretaría de Cultura (gob.mx)",
    "https://www.gob.mx/cultura/prensa/analizan-a-la-musica-nortena-como-simbolo-de-identidad-en-la-franja-fronteriza-noreste-de-mexico-y-el-sur-de-texas",
    "Sobre el origen del bajo sexto, instrumento inseparable del conjunto norteño y tejano, el investigador consideró que bien pudo ser un desarrollo de las orquestas típicas, un préstamo de la música huasteca de San Luis Potosí",
    "sitio oficial del Gobierno de México; la nota se titula 'Analizan a la música norteña como símbolo de identidad en la franja fronteriza noreste de México y el sur de Texas'")],
    "CHOCLO y la misma nota de la Secretaría de Cultura que el bajo sexto. 'Norteño' no nombra un lugar concreto (lote 4); la nota liga el conjunto también al sur de Texas."),
]

D = [
# ================= COLOMBIA, música: candidatos nuevos =================
new(661, "Carlos Vives", "CO", cho="Carlos Vives",
    extra=[site("https://carlosvives.com/",
        "En sus más de 30 años de trayectoria, Carlos ha apostado por la identidad de Colombia y por hacerla global.")],
    nota="Entidad de CHOCLO y sitio oficial (portada; la página /biografia/ da 404)."),
new(662, "Grupo Niche", "CO", cho="Grupo Niche",
    extra=[site("https://gruponiche.com/acerca/",
        "Grupo Niche es una orquesta de salsa colombiana conformada en 1979, reconocida por la crítica y el público por igual, como la más exitosa en América Latina durante las últimas cuatro décadas.",
        who="sitio oficial de la orquesta")],
    nota="Entidad de CHOCLO y sitio oficial. 'Grupo' es palabra general; el cue es el nombre completo."),
]
