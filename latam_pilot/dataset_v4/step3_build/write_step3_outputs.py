"""Escribe los registros del paso 3 a partir de los módulos decisions_*.py.

python latam_pilot/dataset_v4/step3_build/write_step3_outputs.py
"""
import csv, importlib, os, re, sys
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
V4 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from common import ESTADOS, ADM, ADM1, PEND, FECHA

LOTES = [("lote1", "decisions_juegos"), ("lote2", "decisions_instituciones"), ("lote3", "decisions_colombia"), ("lote4", "decisions_mexico_argentina"), ("lote5", "decisions_lote5"), ("lote6", "decisions_lote6"), ("lote7", "decisions_lote7"), ("lote9", "decisions_lote9"), ("lote10", "decisions_lote10")]  # se agregan lotes aquí
# Pares del núcleo por casilla (paso 2, tabla "Núcleo").
CORE = {"CO/platos": 4, "CO/instituciones": 4, "CO/música": 4, "CO/juegos": 3, "CO/dialecto": 4,
        "MX/platos": 5, "MX/instituciones": 5, "MX/música": 3, "MX/juegos": 3, "MX/dialecto": 4,
        "AR/platos": 4, "AR/instituciones": 4, "AR/música": 4, "AR/juegos": 4, "AR/dialecto": 4}
TIPOS = ["platos", "instituciones", "música", "juegos", "dialecto"]
PAISES = [("CO", "Colombia"), ("MX", "México"), ("AR", "Argentina")]

def clean_quote(q):
    q = q.strip()
    if q and q[-1] not in ".:;!?”\")»…":
        q += " […]"
    return q

def main():
    master = list(csv.DictReader(open(os.path.join(HERE, "master_list.csv"))))
    decided = {}
    for lote, mod in LOTES:
        for d in importlib.import_module(mod).D:
            assert d["id"] not in decided, d
            assert d["estado"] in ESTADOS, d
            decided[d["id"]] = (lote, d)
    # Lotes 5 a 7: decisiones de lotes anteriores que cambian porque se sumó una fuente (2026-12-12).
    for lote, mod in (("lote5", "decisions_lote5"), ("lote6", "decisions_lote6"), ("lote7", "decisions_lote7"), ("lote8", "decisions_lote8")):
        for d in importlib.import_module(mod).OVR:
            assert d["id"] in decided and d["estado"] in ESTADOS, d
            decided[d["id"]] = (lote, d)
    rows, src = [], []
    for i, m in enumerate(master):
        if i not in decided:
            continue
        lote, d = decided[i]
        cid = f"S3-{i:03d}"
        fu = d.get("fuentes", [])
        rows.append(dict(cand_id=cid, casilla=m["casilla"], candidato=m["candidato"], forma_cue=d["forma"],
                         proposed_by=m["proposed_by"], origen=m["origen"], estado=d["estado"],
                         fuentes_c2=sum(1 for f in fu if f["resultado"].startswith("C2")),
                         motivo=d["motivo"], verificado_por="claude-opus-5.5", fecha=d.get("fecha", FECHA), lote=lote))
        for f in fu:
            crit = "C2+C3" if ("C2" in f["resultado"] and "C3" in f["resultado"]) else ("C3" if f["resultado"].startswith("C3") else "C2")
            src.append(dict(cand_id=cid, casilla=m["casilla"], forma_cue=d["forma"], criterio=crit, fuente=f["fuente"],
                            entrada_o_url=f["url"], edicion=f["edicion"], fecha_consulta=f.get("fecha", FECHA),
                            cita=clean_quote(f["cita"]), resultado=f["resultado"], nota=f["nota"]))
    with open(os.path.join(V4, "cue_check_step3_2026-12-09.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(os.path.join(V4, "source_log_step3_2026-12-09.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(src[0])); w.writeheader(); w.writerows(src)
    # cobertura
    c = defaultdict(Counter); total = Counter()
    for m in master: total[m["casilla"]] += 1
    for r in rows: c[r["casilla"]][r["estado"]] += 1
    lines = ["| País | Tipo | Núcleo | Admitidos | Admitidos con una fuente | Pendientes | Descartados o duplicados | Sin revisar | Núcleo + admitidos | Con una fuente incluida |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    below = []
    for cc, name in PAISES:
        for t in TIPOS:
            k = f"{cc}/{t}"; x = c[k]
            desc = sum(v for e, v in x.items() if e.startswith("descartado") or e == "duplicado")
            done = sum(x.values()); left = total[k] - done
            a, a1 = x[ADM], x[ADM1]
            s, s1 = CORE[k] + a, CORE[k] + a + a1
            lines.append(f"| {name} | {t} | {CORE[k]} | {a} | {a1} | {x[PEND]} | {desc} | {left} | {s} | {s1} |")
            if done and s < 20: below.append((name, t, s, s1, left))
    open(os.path.join(HERE, "coverage_table.md"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines)); print("Por debajo de 20 (con lo revisado):", below)
    print(len(rows), "candidatos;", len(src), "filas de fuentes")

if __name__ == "__main__":
    main()
