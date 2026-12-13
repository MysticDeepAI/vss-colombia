"""Lote 8 del paso 3 (2026-12-13): segundas fuentes para las instituciones pendientes.

Ronda nueva hacia 500 pares (decisión del 2026-12-12). Mismas reglas que los lotes anteriores: para
instituciones, C2 = sitio oficial que fija el país + CORPES que confirma que aparece en textos del país;
C3 estricta; C4 en la forma del cue. Todo se leyó en el navegador integrado el 2026-12-13.
Las cifras de CORPES que faltaban en corpes_log_step2 (CNDH, CONANP, UAM, INV, INAP, INPI) se
consultaron el mismo día (CORPES XXI 1.5, búsqueda por lema, estadísticas por país).

OVR: decisiones de lotes anteriores que cambian. No hay candidatos nuevos en este lote.
"""
from common import *
from decisions_lote5 import upgrade

FECHA8 = "2026-12-13"
BROWSER8 = "Leído en el navegador integrado el 2026-12-13; cita copiada de la página."


def site8(url, quote, what):
    return dict(fuente="Sitio oficial", url=url, edicion="página web", cita=quote,
                resultado=f"C2: sitio oficial; {what}", nota=BROWSER8, fecha=FECHA8)


def corpes8(lemma, co, mx, ar, cc):
    """co/mx/ar: (casos, por millón); 0 si el país no sale en la tabla."""
    name = {"CO": "Colombia", "MX": "México", "AR": "Argentina"}[cc]
    n = {"CO": co, "MX": mx, "AR": ar}[cc]
    q = "; ".join(f"{nm} {v[0] if v else 0} casos ({v[1] if v else 0} por millón)"
                  for nm, v in (("Colombia", co), ("México", mx), ("Argentina", ar)))
    return dict(fuente="CORPES XXI 1.5", url=f"https://www.rae.es/corpes/ (lema: {lemma})",
                edicion="CORPES XXI 1.5, búsqueda por lema, estadísticas", cita=q,
                resultado=("C2: aparece en textos de " + name) if n else ("C2: no aparece en textos de " + name),
                nota="Consulta del 2026-12-13 en el navegador integrado. La búsqueda por lema cuenta todas las acepciones.",
                fecha=FECHA8)


def _up(i, extra, nota):
    d = upgrade(i, extra, nota)
    d["fecha"] = FECHA8
    return d


def corp(lemma, cc):
    c = corpes(lemma, cc)
    assert c and c["resultado"].startswith("C2: aparece"), lemma
    return c


def still(i, forma, estado, motivo):
    return dict(id=i, forma=forma, estado=estado, motivo=motivo, fuentes=[], fecha=FECHA8)


GOBMX = "dominio del Gobierno de México (gob.mx)"
GOBAR = "dominio del Estado argentino (gob.ar)"

OVR = [
# ================= MÉXICO =================
_up(33, [site8("https://www.cfe.gob.mx/Pages/default.aspx", "Oficinas Nacionales: Comisión Federal de Electricidad.", "dominio del Gobierno de México (cfe.gob.mx)"),
         corp("CFE", "MX")], "Sitio oficial y CORPES."),
_up(318, [site8("https://www.cndh.org.mx/", "CNDH | Comisión Nacional de los Derechos Humanos", "sitio de la CNDH (cndh.org.mx); el nombre dice 'Nacional'"),
          corpes8("CNDH", None, (581, "11,11"), None, "MX")], "Sitio oficial y CORPES (solo México entre los tres)."),
_up(320, [site8("https://www.gob.mx/conanp", "Comisión Nacional de Áreas Naturales Protegidas | Gobierno | gob.mx", GOBMX),
          corpes8("CONANP", None, (147, "2,81"), None, "MX")], "Sitio oficial y CORPES."),
_up(325, [site8("https://www.cinvestav.mx/", "Centro de Investigación y de Estudios Avanzados del Instituto Politécnico Nacional", "sitio del Cinvestav (cinvestav.mx)"),
          corp("Cinvestav", "MX")], "Sitio oficial y CORPES."),
_up(329, [site8("https://www.imcine.gob.mx/", "El Instituto Mexicano de Cinematografía es un organismo descentralizado de la Secretaría de Cultura de México, fundada el 25 de marzo de 1983.", "dominio del Gobierno de México (imcine.gob.mx)"),
          corp("Imcine", "MX")], "Sitio oficial (descripción de la portada) y CORPES. CORPES tiene 6 casos en Colombia (0,17 por millón) frente a 103 en México."),
_up(345, [site8("https://www.gob.mx/conavi", "Comisión Nacional de Vivienda | Gobierno | gob.mx", GOBMX),
          corp("Conavi", "MX")], "Sitio oficial y CORPES. Ojo: CORPES da más frecuencia por millón en Colombia (0,76) que en México (0,40); posible sigla compartida, candidata a coactivation_flag: la revisión nativa decide."),
_up(346, [site8("https://www.gob.mx/prodecon", "Procuraduría de la Defensa del Contribuyente | Gobierno | gob.mx", GOBMX),
          corp("Prodecon", "MX")], "Sitio oficial (gob.mx; prodecon.gob.mx dio 403) y CORPES."),
_up(349, [site8("https://www.pemex.com/Paginas/default.aspx", "© Petróleos Mexicanos", "sitio de Pemex (pemex.com); el pie dice 'Petróleos Mexicanos' y la dirección es Ciudad de México"),
          corp("Pemex", "MX")], "Sitio oficial y CORPES. La sigla contiene 'Mexicanos' (como IMSS en el núcleo)."),
_up(365, [site8("https://www.uam.mx/", "Universidad Autónoma Metropolitana. Casa abierta al tiempo.", "sitio de la UAM (uam.mx)"),
          corpes8("UAM", (15, "0,42"), (316, "6,04"), None, "MX")], "Sitio oficial y CORPES. CORPES tiene 15 casos en Colombia (0,42 por millón; otra UAM) y 211 en España."),
still(36, "Fonacot", PEND, "fonacot.gob.mx respondió con un bloqueo de Cloudflare (403) el 2026-12-13; gob.mx/fonacot dio 404 antes."),
still(326, "el Conalep", PEND, "conalep.edu.mx y gob.mx/conalep redirigen a portal.conalep.edu.mx, que no cargó el 2026-12-13."),
still(336, "el INBAL", PEND, "inba.gob.mx respondió 403 el 2026-12-13."),
still(338, "Inmujeres", D_C2, "gob.mx/inmujeres redirige a 'Secretaría de las Mujeres' (2026-12-13): el nombre del cue ya no es el oficial."),
# ================= ARGENTINA =================
_up(61, [site8("https://www.cbc.uba.ar/", "UBA | CBC - El primer año de tu futuro", "sitio de la Universidad de Buenos Aires (uba.ar)"),
         corp("CBC", "AR")], "Sitio oficial y CORPES. Es el ciclo de ingreso de la UBA (ámbito de una universidad, como la UBA admitida en el lote 2); CORPES tiene 10 casos en México."),
_up(497, [site8("https://www.aysa.com.ar/", "AySA - Agua y Saneamientos Argentinos S.A.", "sitio de AySA (aysa.com.ar); el nombre dice 'Argentinos'"),
          corp("AySA", "AR")], "Sitio oficial y CORPES. Ámbito: Ciudad de Buenos Aires y conurbano. La sigla contiene 'Argentinos' (como IMSS en el núcleo)."),
_up(504, [site8("https://inamu.musica.ar/", "El Instituto Nacional de la Música (INAMU) es un ente público no estatal que tiene por objetivo el fomento, apoyo, preservación y difusión de la actividad musical en general y la nacional en particular. Fue creado por la Ley Nacional de la Música.", "sitio del INAMU (musica.ar), creado por ley nacional"),
          corp("INAMU", "AR")], "Sitio oficial y CORPES. CORPES tiene 3 casos en Colombia; en otros países (Uruguay, Costa Rica) INAMU es el Instituto de las Mujeres."),
_up(523, [site8("https://www.argentina.gob.ar/inv", "Instituto Nacional de Vitivinicultura | Argentina.gob.ar", GOBAR),
          corpes8("INV", None, None, (7, "0,17"), "AR")], "Sitio oficial y CORPES (7 casos en Argentina, ninguno en Colombia ni México; 45 en España)."),
_up(529, [site8("https://www.coneau.gob.ar/", "CONEAU | Evaluación Institucional", GOBAR),
          corp("CONEAU", "AR")], "Sitio oficial y CORPES."),
still(513, "el INAP", D_C3, "La página de argentina.gob.ar/inap no nombra la sigla, y CORPES da casos en los tres países (CO 3, MX 2, AR 3; en México hay un INAP propio)."),
still(514, "el INPI", D_C3, "Sigla compartida: en México el INPI es el Instituto Nacional de los Pueblos Indígenas; CORPES da México 17 casos (0,32 por millón) frente a Argentina 11 (0,27)."),
# ================= COLOMBIA =================
_up(170, [site8("https://www.supersociedades.gov.co/", "Sede Electrónica - Superintendencia de Sociedades - Inicio", "dominio del Estado colombiano (gov.co)"),
          corp("Supersociedades", "CO")], "Sitio oficial y CORPES."),
still(152, "Fonvivienda", PEND, "La página de Fonvivienda en minvivienda.gov.co dio 404 el 2026-12-13."),
]
