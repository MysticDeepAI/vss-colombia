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
