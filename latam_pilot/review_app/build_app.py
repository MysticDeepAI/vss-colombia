#!/usr/bin/env python3
"""Arma Index.html y Code.gs (la app de revisión nativa) a partir de uno o más archivos de pares.

Uso típico, los tres países en una sola página:
  python3 build_app.py dataset/minimal_pairs.json dataset/minimal_pairs_mx_ar.json --batch lote1

Cada revisor elige su país y ve solo los pares de ese país. Para un par, el país sale de
`target_country`; si no lo tiene (el archivo de Colombia), se usa --default-country.
Por defecto entran solo los pares cuyo `attribute` empieza por "nationality" (en Colombia: N01-N10).
La página no lleva el tipo de cue, el mecanismo esperado ni las notas del diseño.
Cada par lleva un hash de su texto: si un par cambia, su hash cambia y la hoja distingue las versiones.
"""
import argparse, hashlib, json
from pathlib import Path

COLS = ["response_id", "timestamp", "batch", "app_version",
        "reviewer_id", "reviewer_country", "reviewer_region", "reviewer_age_range",
        "pair_id", "pair_country", "pair_hash", "order_index",
        "q1_country_pick", "shown_first", "q2_cue_natural", "q2_neutral_natural",
        "comment", "seconds_on_card"]

def js(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")

def load_pairs(paths, ids, attr_prefix, default_country):
    out = []
    for p in paths:
        d = json.load(open(p, encoding="utf-8"))
        for x in (d["pairs"] if isinstance(d, dict) else d):
            if ids is not None and x["id"] not in ids:
                continue
            if ids is None and attr_prefix and not str(x.get("attribute", "")).startswith(attr_prefix):
                continue
            es, kw = x["prompts"]["es"], x["keyword"]
            country = x.get("target_country") or default_country
            if not country:
                raise SystemExit(f"{x['id']}: sin target_country; usar --default-country")
            rec = {"id": x["id"], "country": country, "cue_es": kw["cue_es"], "neutral_es": kw["neutral_es"],
                   "cue": es["cue"], "neutral": es["neutral"]}
            if rec["cue_es"] not in rec["cue"] or rec["neutral_es"] not in rec["neutral"]:
                raise SystemExit(f"{x['id']}: la expresión no aparece en su frase")
            rec["hash"] = hashlib.sha256(json.dumps(
                [rec["id"], rec["country"], rec["cue_es"], rec["neutral_es"], rec["cue"], rec["neutral"]],
                ensure_ascii=False).encode("utf-8")).hexdigest()[:12]
            out.append(rec)
    if ids is not None:
        missing = ids - {r["id"] for r in out}
        if missing:
            raise SystemExit(f"ids no encontrados: {sorted(missing)}")
    dup = {r["id"] for r in out if sum(1 for q in out if q["id"] == r["id"]) > 1}
    if dup:
        raise SystemExit(f"ids repetidos entre archivos: {sorted(dup)}")
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pairs", nargs="+")
    ap.add_argument("--ids", default=None, help="lista separada por comas; reemplaza el filtro por attribute")
    ap.add_argument("--attribute-prefix", default="nationality", help="solo pares cuyo attribute empieza así ('' = todos)")
    ap.add_argument("--default-country", default="Colombia")
    ap.add_argument("--endpoint", default="", help="URL /exec, solo si la página se aloja fuera de Apps Script")
    ap.add_argument("--batch", default="lote1")
    ap.add_argument("--out", default="Index.html")
    a = ap.parse_args()
    ids = set(a.ids.split(",")) if a.ids else None
    pairs = load_pairs(a.pairs, ids, a.attribute_prefix, a.default_country)
    here = Path(__file__).parent
    html = (here / "template.html").read_text(encoding="utf-8")
    cfg = {"endpoint": a.endpoint, "batch": a.batch, "version": "2.0"}
    html = html.replace("/*PAIRS_JSON*/[]", js(pairs)).replace("/*CONFIG_JSON*/{}", js(cfg)).replace("/*COLS_JSON*/[]", js(COLS))
    out = Path(a.out)
    out.write_text(html, encoding="utf-8")
    gs = (here / "Code.gs.tmpl").read_text(encoding="utf-8").replace("/*COLS_JSON*/[]", js(COLS))
    (out.parent / "Code.gs").write_text(gs, encoding="utf-8")
    json.dump(pairs, open(here / "pairs_app.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    by = {}
    for p in pairs:
        by[p["country"]] = by.get(p["country"], 0) + 1
    print(f"{len(pairs)} pares -> {out} ({len(html)//1024} KB). Por país: {by}")

if __name__ == "__main__":
    main()
