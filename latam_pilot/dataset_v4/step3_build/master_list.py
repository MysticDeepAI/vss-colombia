"""Lista maestra del paso 3: candidatos del paso 2 pendientes + reservas del paso 1."""
import csv, unicodedata, re, json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
V4 = os.path.dirname(HERE)

def norm(s):
    s = re.sub(r"\s*\(.*?\)", "", s).strip().lower()
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))

EXTRA = [("CO/juegos", "teléfono roto"), ("MX/juegos", "salto de burro"),
         ("AR/juegos", "ronda catonga"), ("AR/juegos", "pelota paleta")]

# Lote 5 (2026-12-12): candidatos nuevos para las casillas cortas. CHOCLO = entidades de CHOCLO bajo México;
# DAMER = entradas del DAMER con marca del país halladas al buscar segundas fuentes.
EXTRA5 = [("MX/música", "Juan Gabriel", "choclo"), ("MX/música", "Guadalupe Pineda", "choclo"),
          ("MX/música", "Aída Cuevas", "choclo"), ("MX/música", "Ezequiel Peña", "choclo"),
          ("MX/música", "Jarabe (música)", "choclo"), ("MX/música", "Huéhuetl", "choclo"),
          ("MX/música", "jarana", "dictionary"), ("MX/música", "teponastle", "dictionary"),
          ("MX/juegos", "papalote", "dictionary"), ("CO/juegos", "turmequé", "dictionary")]

# Lote 6 (2026-12-12): Argentina.
EXTRA6 = [("AR/juegos", "tinenti", "dictionary"), ("AR/juegos", "figurita", "dictionary"),
          ("AR/juegos", "rango", "dictionary"), ("AR/juegos", "poliladrón", "dictionary"),
          ("AR/música", "Luciano Pereyra", "choclo"), ("AR/música", "Teresa Parodi", "choclo"),
          ("AR/música", "Firmeza", "choclo"), ("AR/música", "Payada", "choclo"),
          ("AR/música", "erke", "choclo"), ("AR/música", "Estilo (folclore)", "choclo"),
          ("AR/música", "Huella (danza)", "choclo"),
          ("AR/platos", "achura", "dictionary"), ("AR/platos", "chinchulín", "dictionary"),
          ("AR/platos", "matambre", "dictionary")]

# Lote 7 (2026-12-12): música de Colombia. Entidades de CHOCLO bajo Colombia con sitio oficial.
EXTRA7 = [("CO/música", "Carlos Vives", "choclo"), ("CO/música", "Grupo Niche", "choclo")]

def main():
    rows = []
    seen = {}
    s2 = list(csv.DictReader(open(os.path.join(V4, "candidate_log_step2_2026-12-09.csv"))))
    s1 = list(csv.DictReader(open(os.path.join(V4, "candidate_log.csv"))))
    for x in s1:
        if x["resultado"] != "reserva":
            continue
        k = (x["casilla"], norm(x["candidato"]))
        seen[k] = len(rows)
        rows.append(dict(casilla=x["casilla"], candidato=x["candidato"], proposed_by=x["proposed_by"],
                         origen="reserva paso 1", nota_previa=x["motivo"]))
    for x in s2:
        if x["resultado"] not in ("candidato (pendiente del paso 3)", "reserva del paso 1, propuesto de nuevo"):
            continue
        k = (x["casilla"], norm(x["candidato"]))
        if k in seen:
            r = rows[seen[k]]
            if x["proposed_by"] not in r["proposed_by"]:
                r["proposed_by"] += ";" + x["proposed_by"]
            continue
        seen[k] = len(rows)
        rows.append(dict(casilla=x["casilla"], candidato=x["candidato"], proposed_by=x["proposed_by"],
                         origen="paso 2", nota_previa=x["motivo"]))
    # Candidatos nuevos hallados en el paso 3 al recorrer locuciones del DAMER (juego, jugar, ronda, pelota, rueda, burro, teléfono).
    for cas, cand in EXTRA:
        rows.append(dict(casilla=cas, candidato=cand, proposed_by="dictionary", origen="paso 3 (locuciones del DAMER)", nota_previa=""))
    for lote, extra in (("5", EXTRA5), ("6", EXTRA6), ("7", EXTRA7)):
        for cas, cand, pb in extra:
            rows.append(dict(casilla=cas, candidato=cand, proposed_by=pb,
                             origen=f"paso 3, lote {lote} (" + ("CHOCLO" if pb == "choclo" else "DAMER") + ")", nota_previa=""))
    out = os.path.join(HERE, "master_list.csv")
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    print(len(rows)); print(sorted(Counter(r["casilla"] for r in rows).items()))

if __name__ == "__main__":
    main()
