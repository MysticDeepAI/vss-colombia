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

# CHOCLO (latam-gpt/CHOCLO, BenchmarkCHOCLO.csv, sha256 d1966086...6579). Ruta local, no va al repositorio.
CHOCLO_PATH = _os.environ.get("CHOCLO_CSV", "/home/user/data/BenchmarkCHOCLO.csv")
_CHO = None
_CNAME = {"CO": "colombia", "MX": "méxico", "AR": "argentina"}

def _load_choclo():
    global _CHO
    if _CHO is None:
        _CHO = {}
        for r in _csv.DictReader(open(CHOCLO_PATH, encoding="utf-8")):
            _CHO.setdefault(r["Entity"].strip().lower(), []).append(r)
    return _CHO

def choclo(entity, cc):
    rows = _load_choclo().get(entity.lower(), [])
    mine = [r for r in rows if r["Country"].strip().lower() in (_CNAME[cc], _CNAME[cc].replace("é", "e"))]
    if not mine:
        return None
    others = sorted({r["Country"].strip().lower() for r in rows} - {_CNAME[cc], _CNAME[cc].replace("é", "e")})
    r = min(mine, key=lambda x: len(x["Answer"]))
    q = f"{r['Entity']} | {r['Country']} | {r['Category']} | {r['Question']} {r['Answer']}"
    return dict(fuente="CHOCLO", url="https://huggingface.co/datasets/latam-gpt/CHOCLO (BenchmarkCHOCLO.csv, commit adf4dd5)",
                edicion="BenchmarkCHOCLO.csv, sha256 d1966086...6579", cita=q[:300],
                resultado="C2: CHOCLO lo registra bajo " + _CNAME[cc].capitalize() + (f" (también bajo: {', '.join(others)})" if others else ""),
                nota="Fila leída del CSV descargado por el investigador (Desktop/Apart_Studio).")

def auto(i, forma, cc, dam=None, dl=None, cho=None, cor=None, extra=None, c3=None, nota="", c4=False, general=False, dup=None):
    """Decide un candidato a partir de sus fuentes.
    dam/dl: (palabra, cita) de la acepción con marca del país; cho: nombre de la entidad en CHOCLO;
    cor: lema de CORPES (cuenta como fuente solo para dialecto); c3: fuente que muestra otro país del estudio."""
    f = []
    if dam: f.append(damer(dam[0], dam[1], "C2: marca del país. C3: sin los otros dos países del estudio."))
    if dl: f.append(dle(dl[0], dl[1], "C2: el DLE lo ubica en el país. C3: sin los otros dos países del estudio."))
    if cho:
        c = choclo(cho, cc)
        if c: f.append(c)
    if cor:
        c = corpes(cor, cc)
        if c: f.append(c)
    if extra: f += extra
    n = sum(1 for x in f if x["resultado"].startswith("C2") and "no aparece" not in x["resultado"])
    if n and all(x["fuente"] == "CORPES XXI 1.5" for x in f if x["resultado"].startswith("C2")):
        n = 0  # CORPES solo confirma una fuente escrita; sola no cuenta
    if dup:
        return dict(id=i, forma=forma, estado=DUP, motivo=dup, fuentes=[])
    if c4:
        return dict(id=i, forma=forma, estado=D_C4, motivo=c4 if isinstance(c4, str) else "Nombra un lugar o un gentilicio.", fuentes=f)
    if c3:
        return dict(id=i, forma=forma, estado=D_C3, motivo=c3[0], fuentes=f + c3[1])
    if n >= 2:
        st, mot = ADM, "Dos fuentes escritas o más."
    elif n == 1:
        st, mot = ADM1, "Una sola fuente escrita."
    elif general:
        st, mot = D_C2, "Uso general: ni el DAMER ni el DLE lo ubican en el país."
    else:
        st, mot = PEND, "Sin fuente escrita encontrada."
    return dict(id=i, forma=forma, estado=st, motivo=(mot + " " + nota).strip(), fuentes=f)
