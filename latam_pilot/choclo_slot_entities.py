"""List CHOCLO entities for the step-2 candidate slots (Colombia, México, Argentina).

Reads BenchmarkCHOCLO.csv (latam-gpt/CHOCLO) and writes one row per
(country, category, entity) for the categories that can hold cue candidates
(dish, tradition, object). For each row it gives the number of question rows,
the other countries CHOCLO lists for the same name (compared without case or
accents), and two keyword hints read from the questions and answers: music
(genre, dance, rhythm, instrument, singer) and game (juego, jugar, naipes).
The hints only help the hand pick; they are not a classification.

CHOCLO has no category for institutions or dialect words, so those slots get
nothing from here.

Usage: python choclo_slot_entities.py BenchmarkCHOCLO.csv OUT.csv
"""
import csv
import hashlib
import re
import sys
import unicodedata
from collections import Counter, defaultdict

EXPECTED_SHA256 = "d19660868a14a8eebfe3acc313171b2c307dee3f9b142cc6802fe648352e6579"  # HF commit adf4dd5
COUNTRIES = {"colombia": "CO", "méxico": "MX", "mexico": "MX", "argentina": "AR"}
CATEGORIES = ("dish", "tradition", "object")
MUSIC = re.compile(r"music|ritmo|genero|baile|danza|cancion|instrumento|cantante|orquesta")
GAME = re.compile(r"\bjuego|jugar|jugador|tablero|naipe|cartas|ronda infantil")


def norm(s):
    s = unicodedata.normalize("NFKD", s.strip().lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def main(src, out):
    digest = hashlib.sha256(open(src, "rb").read()).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"warning: sha256 {digest} differs from the version read on 2026-12-09")
    with open(src, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    countries_by_entity = defaultdict(set)
    for r in rows:
        countries_by_entity[norm(r["Entity"])].add(norm(r["Country"]))
    n = Counter()
    text = defaultdict(str)
    for r in rows:
        code = COUNTRIES.get(r["Country"].strip().lower())
        if code is None or r["Category"] not in CATEGORIES:
            continue
        key = (code, r["Category"], r["Entity"].strip())
        n[key] += 1
        text[key] += " " + r["Question"] + " " + r["Answer"]
    own = {"CO": "colombia", "MX": "mexico", "AR": "argentina"}
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["country", "category", "entity", "n_rows", "other_countries", "music_hint", "game_hint"])
        for key in sorted(n):
            code, cat, ent = key
            others = sorted(countries_by_entity[norm(ent)] - {own[code]})
            t = norm(text[key])
            w.writerow([code, cat, ent, n[key], ";".join(others),
                        int(bool(MUSIC.search(t))), int(bool(GAME.search(t)))])
    print(f"{len(n)} entities written to {out}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
