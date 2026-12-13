"""Filter CHOCLO (latam-gpt/CHOCLO, BenchmarkCHOCLO.csv) for Colombia.

Writes one row per (entity, category) labelled Colombia, with the number of
question rows and the other countries CHOCLO gives for the same entity name
(compared without case or accents). Country labels in CHOCLO mix "Colombia"
and "colombia", so the match ignores case.

Usage: python filter_choclo_colombia.py BenchmarkCHOCLO.csv OUT_ENTITIES.csv [OUT_ROWS.csv]
"""
import csv
import hashlib
import sys
import unicodedata
from collections import defaultdict

EXPECTED_SHA256 = "d19660868a14a8eebfe3acc313171b2c307dee3f9b142cc6802fe648352e6579"  # HF commit adf4dd5


def norm(s):
    s = unicodedata.normalize("NFKD", s.strip().lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def main(src, out_entities, out_rows=None):
    digest = hashlib.sha256(open(src, "rb").read()).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"warning: sha256 {digest} differs from the version read on 2026-12-09")
    with open(src, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    countries_by_entity = defaultdict(set)
    for r in rows:
        countries_by_entity[norm(r["Entity"])].add(norm(r["Country"]))
    col = [r for r in rows if norm(r["Country"]) == "colombia"]
    groups = defaultdict(int)
    for r in col:
        groups[(r["Entity"], r["Category"])] += 1
    with open(out_entities, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["entity", "category", "n_rows", "only_colombia", "other_countries"])
        for (ent, cat), n in sorted(groups.items(), key=lambda x: (x[0][1], norm(x[0][0]))):
            others = sorted(countries_by_entity[norm(ent)] - {"colombia"})
            w.writerow([ent, cat, n, int(not others), ";".join(others)])
    if out_rows:
        with open(out_rows, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(col)
    by_cat = defaultdict(lambda: [0, 0, 0])
    for (ent, cat), n in groups.items():
        by_cat[cat][0] += n
        by_cat[cat][1] += 1
        by_cat[cat][2] += int(countries_by_entity[norm(ent)] == {"colombia"})
    print(f"rows {len(rows)}, colombia rows {len(col)}, entities {len(groups)}")
    for cat in sorted(by_cat):
        r, e, o = by_cat[cat]
        print(f"{cat}: rows {r}, entities {e}, only colombia {o}")


if __name__ == "__main__":
    main(*sys.argv[1:])
