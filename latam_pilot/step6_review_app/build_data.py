"""Turn the step-6 review sheet (.xlsx) into pairs_paso6.json for the review app.

Usage:
    python build_data.py hoja_revision_paso6_2026-12-13.xlsx [pairs_paso6.json]

Copies the three country tabs and the Fuentes tab as they are; verdicts already
written in the sheet are carried over as "hoja" so they are not lost.
"""
import json
import sys
from collections import defaultdict

from openpyxl import load_workbook

COUNTRIES = ["Colombia", "México", "Argentina"]
REVIEW = {"veredicto (pasa / devuelto)": "veredicto", "razón (si devuelto)": "razon",
          "notas": "notas", "minutos (opcional)": "minutos"}


def rows(ws):
    it = ws.iter_rows(values_only=True)
    head = [h for h in next(it)]
    for r in it:
        if r and r[0]:
            yield {h: ("" if v is None else v) for h, v in zip(head, r)}


def main(xlsx, out="pairs_paso6.json"):
    wb = load_workbook(xlsx, read_only=True)
    sources = defaultdict(list)
    for r in rows(wb["Fuentes"]):
        sources[r["pair_id"]].append(r)
    pairs = []
    for c in COUNTRIES:
        for r in rows(wb[c]):
            prev = {v: r.pop(k, "") for k, v in REVIEW.items()}
            r["país"] = c
            r["_fuentes"] = sources.get(r["pair_id"], [])
            if prev["veredicto"]:
                r["_hoja"] = prev
            pairs.append(r)
    ids = [p["pair_id"] for p in pairs]
    assert len(ids) == len(set(ids)), "pair_id repetido"
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"fuente": xlsx.split("/")[-1], "pares": pairs}, f, ensure_ascii=False, indent=1)
    print(len(pairs), "pares ->", out)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(*sys.argv[1:])
