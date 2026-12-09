"""Fuentes y estados comunes del paso 3."""
FECHA = "2026-12-09"
DAMER_ED = "Diccionario de americanismos (ASALE 2010), consulta en línea"
DLE_ED = "Diccionario de la lengua española, 24.ª ed. (2026), versión en línea"
BROWSER = "Leído en el navegador integrado (consulta al propio sitio) el 2026-12-09; cita copiada de la página."
WEBFETCH = "Leído con WebFetch el 2026-12-09; la cita la extrajo un modelo pequeño: cotejar en navegador antes de citarla en el paper."

def damer(word, quote, result):
    return dict(fuente="DAMER", url=f"https://www.asale.org/damer/{word}", edicion=DAMER_ED, cita=quote, resultado=result, nota=BROWSER)

def dle(word, quote, result):
    return dict(fuente="DLE", url=f"https://dle.rae.es/{word}", edicion=DLE_ED, cita=quote, resultado=result, nota=BROWSER)

def web(fuente, url, edicion, quote, result, fetched="browser"):
    return dict(fuente=fuente, url=url, edicion=edicion, cita=quote, resultado=result, nota=BROWSER if fetched == "browser" else WEBFETCH)

# Estados
ADM = "admitido"            # C2 con dos fuentes escritas, C3 y C4 pasan
ADM1 = "admitido, una fuente"  # C3 y C4 pasan, una sola fuente escrita del tipo pedido
PEND = "pendiente"          # falta fuente o consulta manual (DEM, editor)
D_C3 = "descartado (C3)"    # otro país del estudio lo registra
D_C2 = "descartado (C2)"    # uso general: los diccionarios no lo ubican en el país
D_C4 = "descartado (C4)"    # nombra país, gentilicio o región
ESTADOS = [ADM, ADM1, PEND, D_C3, D_C2, D_C4]

DUP = "duplicado"           # repite otro candidato o un par del núcleo
ESTADOS.append(DUP)

import csv as _csv, os as _os
_CORPES = {r["lema"].lower(): r for r in _csv.DictReader(open(_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), "corpes_log_step2_2026-12-09.csv")))}
_KEY = {"CO": ("co", "Colombia"), "MX": ("mx", "México"), "AR": ("ar", "Argentina")}

def corpes(lemma, cc):
    """Fila de CORPES ya consultada en el paso 2 (corpes_log_step2). None si el lema no se midió."""
    r = _CORPES.get(lemma.lower())
    if not r or r["estado"] != "ok":
        return None
    k, name = _KEY[cc]
    n = int(float(r[f"{k}_abs"] or 0))
    q = "; ".join(f"{nm} {r[f'{kk}_abs']} casos ({r[f'{kk}_por_millon']} por millón)" for kk, nm in (("co", "Colombia"), ("mx", "México"), ("ar", "Argentina")))
    return dict(fuente="CORPES XXI 1.5", url=f"https://www.rae.es/corpes/ (lema: {r['lema']})",
                edicion="CORPES XXI 1.5, búsqueda por lema, estadísticas", cita=q,
                resultado=("C2: aparece en textos de " + name) if n > 0 else ("C2: no aparece en textos de " + name),
                nota="Cifras de la consulta del paso 2 (corpes_log_step2_2026-12-09.csv, navegador integrado). La búsqueda por lema cuenta todas las acepciones.")

def official(url, title, country_note):
    return dict(fuente="Sitio oficial", url=url, edicion="página web (portada)", cita=title,
                resultado=f"C2: sitio oficial; {country_note}", nota=BROWSER + " La cita es el título de la página.")
