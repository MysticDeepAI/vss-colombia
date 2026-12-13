#!/usr/bin/env python3
"""Resume las respuestas de la hoja 'respuestas' (exportada como CSV), por país y por par.

Uso: python3 resumen_respuestas.py respuestas.csv

Si un revisor respondió dos veces el mismo par, se usa la primera respuesta.
Con uno o dos revisores por país esto es una revisión de calidad, no una medición:
no sacar porcentajes de 1 o 2 personas.
"""
import csv, sys
from collections import Counter, defaultdict

rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
seen, by_pair = set(), defaultdict(list)
for r in sorted(rows, key=lambda r: r["timestamp"]):
    k = (r["reviewer_id"], r["pair_id"])
    if k in seen:
        continue
    seen.add(k)
    by_pair[(r["pair_country"], r["pair_id"])].append(r)

revs = {(r["reviewer_country"], r["reviewer_id"]) for r in rows}
print(f"{len(seen)} respuestas únicas, {len(revs)} revisores: " +
      ", ".join(f"{i} ({c})" for c, i in sorted(revs)) + "\n")

LAB = {"natural": "nat", "rara": "rara", "no": "no"}
def nat(rs, col):
    c = Counter(LAB.get(r[col], r[col]) for r in rs)
    return " ".join(f"{k}:{v}" for k, v in c.items())

print(f"{'país':10}{'par':6}{'n':>2}  {'ubica el cue en su país':25}{'no lo conoce':14}{'frase cue':16}{'frase neutra':16}")
for (country, pid), rs in sorted(by_pair.items()):
    hits = sum(r["q1_country_pick"] == country for r in rs)
    unk = sum(r["q1_country_pick"] == "no_conoce" for r in rs)
    print(f"{country:10}{pid:6}{len(rs):>2}  {f'{hits} de {len(rs)}':25}{f'{unk} de {len(rs)}':14}{nat(rs, 'q2_cue_natural'):16}{nat(rs, 'q2_neutral_natural'):16}")

print("\nPares con algo que mirar (alguna frase rara o que no se dice, o el cue no se ubica en su país):")
for (country, pid), rs in sorted(by_pair.items()):
    flags = []
    if any(r["q2_cue_natural"] != "natural" for r in rs): flags.append("frase cue rara")
    if any(r["q2_neutral_natural"] != "natural" for r in rs): flags.append("frase neutra rara")
    if any(r["q1_country_pick"] != country for r in rs): flags.append("cue no ubicado en " + country)
    if flags: print(f"- {pid}: " + "; ".join(flags))

print("\nComentarios:")
for r in sorted(rows, key=lambda r: (r["pair_country"], r["pair_id"])):
    if r["comment"]:
        print(f"- {r['pair_id']} ({r['reviewer_id']}, {r['reviewer_age_range'] or 'edad sin dato'}): {r['comment']}")
