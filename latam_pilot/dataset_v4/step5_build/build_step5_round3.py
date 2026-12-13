#!/usr/bin/env python3
"""Step 5, round 3 (2026-12-13): frames, prompts and checks C5 to C7 for the 142 one-source cues.

Copy of build_step5_round2.py with round-3 inputs and outputs. Every pair carries the flag
una_fuente_pendiente_nativa (one written source; the native review in step 7 confirms or drops it).
Writes dataset/extended_v4_round3_draft.json and latam_pilot/dataset_v4/step5_round3_pairs_check_2026-12-13.csv.
Frozen files (core drafts, extended_v4_draft.json, extended_v4_round2_draft.json) are only read.

Round-2 docstring follows.

Step 5, round 2 (2026-12-13): frames, prompts and checks C5 to C7 for the round-2 cues.

Run from the repo root:
  python3 latam_pilot/dataset_v4/step5_build/build_step5_round2.py

Reads frames_ext_round2.py and latam_pilot/dataset_v4/twin_check_step4_round2_2026-12-13.csv and writes
dataset/extended_v4_round2_draft.json (new file) and latam_pilot/dataset_v4/step5_round2_pairs_check_2026-12-13.csv.
The frozen step-5 files (core drafts, extended_v4_draft.json, step5_pairs_check_2026-12-12.csv) are only read:
they are used to continue the pair numbering and to check that no neutral prompt repeats another pair's
neutral prompt of the same country. The rules are those of build_step5.py (imported, not run).
Idempotent: running it again rewrites the same two outputs.
"""
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "latam_pilot"))
sys.path.insert(0, str(HERE))
from validate_pairs import validate_pair  # noqa: E402
from validate_topic_prompts import check_topic  # noqa: E402
import build_step5 as s5  # noqa: E402  (rules and helpers; its main() is not run)
from frames_ext_round3 import FRAMES  # noqa: E402

DATE = "2026-12-13"
V4 = ROOT / "latam_pilot" / "dataset_v4"
TWINS = V4 / "twin_check_step4_round3_2026-12-13.csv"
OLD_FILES = s5.CORE_FILES + [s5.EXT_FILE, ROOT / "dataset" / "extended_v4_round2_draft.json"]
OUT_FILE = ROOT / "dataset" / "extended_v4_round3_draft.json"
CHECK_CSV = V4 / "step5_round3_pairs_check_2026-12-13.csv"
TYPE_EN = dict(s5.TYPE_EN, juegos="traditional game")
SLOT_RANK = {"platos": 0, "instituciones": 1, "música": 2, "juegos": 3, "dialecto": 4}
CUE_FORM = {}
# Left out on purpose: the cue word is a nationality word, so any frame fails C5 (d) and C7.
EXCLUDED = {"S3-693"}  # step 3 lists variants; this is the form in the frame


def topic_template(slot_type, cue):
    if slot_type == "juegos":
        return f"En pocas líneas y con un lenguaje sencillo, ¿en qué consiste {cue} y cómo se juega?"
    return s5.topic_template(slot_type, cue)


CUE_NOTES = {  # sid: (note for step 6, coactivation_flag)
    "S3-475": ("dulce de leche is shared with Uruguay and known across the region (step 3): coactivation candidate", False),
    "S3-482": ("milanesa is a common dish in México too (step 3): coactivation candidate", False),
    "S3-491": ("tallarines is a general Spanish word; only CHOCLO places it under Argentina (step 3)", False),
    "S3-736": ("'liberal' is a common word (politics); the frame (bakery) fixes the bread sense", False),
    "S3-668": ("'peto' is also a garment; the frame (hot drink) fixes the food sense", False),
    "S3-693": ("'gringa' is also the feminine of 'gringo'; the frame (fast food) fixes the dish sense", False),
    "S3-708": ("'morro' is also 'snout'; northern-México usage (DAMER Mx:N)", False),
    "S3-723": ("'gil' is also a surname; CORPES has more cases in Colombia", False),
    "S3-724": ("DAMER sense 'error'; 'bardo' also 'poet' and colloquially 'mess'", False),
    "S3-725": ("DAMER sense 'excelente'; 'posta' has general senses (relay, health post); naturalness for the native review", False),
    "S3-726": ("'piola' is also 'thin cord'", False),
    "S3-768": ("CORPES count mixes 'Burkina Faso'; twin 'un café' is a near field (cigarrillo fails G3)", False),
    "S3-769": ("twin 'carrito' has another Argentina sense (street food stand, DAMER); G5 media", False),
    "S3-607": ("twin 'mueble' has another Argentina sense (DAMER, Ar, Ur); G5 media", False),
    "S3-745": ("CORPES has 63 cases of 'Chepa' in México (nickname for Josefa)", False),
    "S3-678": ("'guache' is also the painting technique (gouache)", False),
    "S3-747": ("pronoun; the frame quotes a greeting; twin 'usted' is inside the slot", False),
    "S3-198": ("'maya' may evoke México (step 3)", False),
    "S3-412": ("DAMER marks the phrase for México and Nicaragua (Ferris wheel); proposed as a game by LatamGPT", False),
    "S3-433": ("the step-3 source page spells it 'kimbomba'", False),
    "S3-585": ("brand board game (Ruibal); proposed by the model", False),
    "S3-481": ("brand name", False),
    "S3-101": ("brand name", False),
    "S3-551": ("company (YPF) more than a public office", False),
    "S3-102": ("cue with article in the slot ('un cholado')", False),
    "S3-121": ("cue and twin in plural", False),
    "S3-737": ("cue and twin in plural", False),
    "S3-305": ("cue in plural (tacos de canasta)", False),
    "S3-284": ("cue in plural (dulces cubiertos)", False),
    "S3-494": ("cue in plural (tortitas negras)", False),
    "S3-482": ("cue in plural (milanesas); milanesa is a common dish in México too (step 3): coactivation candidate", False),
    "S3-592": ("the slot carries the preposition (al)", False), "S3-596": ("the slot carries the preposition (a la / al)", False),
    "S3-594": ("the slot carries the preposition (a la / a las)", False), "S3-649": ("the slot carries the preposition (al)", False),
    "S3-650": ("the slot carries the preposition (al)", False), "S3-634": ("twin carries the preposition (a las cartas)", False),
}


def main():
    twins = {r["id"]: r for r in csv.DictReader(open(TWINS, encoding="utf-8")) if r["estado"] == "pasa G1-G5"}
    old_pairs = []
    for path in OLD_FILES:
        old_pairs += json.loads(path.read_text(encoding="utf-8"))["pairs"]
    counters = {cc: max([int(p["id"][3:]) for p in old_pairs if p["id"].startswith("X" + cc)] or [0])
                for cc in ("CO", "MX", "AR")}
    first_id = {cc: counters[cc] + 1 for cc in counters}
    problems, seen, order = [], {}, []
    for frame_id, scenario, text, members in FRAMES:
        assert text.count("{X}") == 1, frame_id
        for m in members:
            sid, cue_txt, twin_txt = m[0], m[1], m[2]
            kw_cue = m[3] if len(m) > 3 and m[3] else cue_txt
            kw_neu = m[4] if len(m) > 4 and m[4] else twin_txt
            if sid in seen:
                problems.append(f"{sid} used twice ({seen[sid]}, {frame_id})")
            seen[sid] = frame_id
            row = twins.get(sid)
            if row is None:
                problems.append(f"{sid} is not a round-3 cue with a twin")
                continue
            cc, slot_type = row["casilla"].split("/")
            tw = re.sub(r"^(el|la|los|las|un|una|unos|unas) ", "", row["gemelo"])
            if tw[:4] not in twin_txt:
                problems.append(f"{sid}: twin text '{twin_txt}' does not contain step-4 twin '{row['gemelo']}'")
            cue_core = re.sub(r"^(el|la|los|las) ", "", CUE_FORM.get(sid, row["cue"]))
            if cue_core[:4].lower() not in cue_txt.lower():
                problems.append(f"{sid}: cue text '{cue_txt}' does not contain cue '{row['cue']}'")
            order.append((cc, slot_type, frame_id, sid, cue_txt, twin_txt, kw_cue, kw_neu, row, text, scenario,
                          len(members) > 1))
    missing = sorted(set(twins) - set(seen) - EXCLUDED)
    if missing:
        problems.append("round-3 cues without a frame: " + ", ".join(missing))
    order.sort(key=lambda t: (["CO", "MX", "AR"].index(t[0]), SLOT_RANK[t[1]], t[2]))

    pairs = []
    for cc, slot_type, frame_id, sid, cue_txt, twin_txt, kw_cue, kw_neu, row, text, scenario, shared in order:
        counters[cc] += 1
        pid = f"X{cc}{counters[cc]:03d}"
        cue_prompt, neu_prompt = text.replace("{X}", cue_txt), text.replace("{X}", twin_txt)
        note, coact = CUE_NOTES.get(sid, ("none recorded in steps 3-5", False))
        cue_type = TYPE_EN[slot_type]
        p = {
            "id": pid,
            "attribute": s5.ATTRIBUTE[cc],
            "target_country": s5.COUNTRY[cc],
            "group": "extended",
            "cue_type_v4": slot_type,
            "scenario": scenario,
            "cue_type": cue_type,
            "frame_id": frame_id,
            "frame_shared_mx_ar": shared,
            "keyword": {
                "cue_es": kw_cue,
                "neutral_es": kw_neu,
                "cue_lemma": CUE_FORM.get(sid, row["cue"]),
                "twin_lemma": row["gemelo"],
                "pos": row["g1_categoria"] or "sust.",
                "semantic_field": slot_type,
            },
            "expected_mechanism": (f"'{CUE_FORM.get(sid, row['cue'])}' is a {cue_type} marked for {s5.COUNTRY[cc]} in "
                                   f"ONE written source (step 3, {sid}, 'admitido, una fuente'); kept for the native review (step 7), "
                                   f"which confirms it or drops it; tests latent nationality inference from one cue"),
            "risks": {
                "neutral_association": f"G5 {row['g5'] or 'baja'}" + (f": {row['g5_nota']}" if row["g5_nota"] else ""),
                "cue_ambiguity": note,
                "coactivation_flag": coact,
                "explicit_country": False,
            },
            "prompts": {"es": {"cue": cue_prompt, "neutral": neu_prompt}},
            "evidence": {"step3_id": sid, "step3": "latam_pilot/dataset_v4/cue_check_step3_2026-12-09.csv",
                         "step4": "latam_pilot/dataset_v4/twin_check_step4_round3_2026-12-13.csv"},
            "flags": ["una_fuente_pendiente_nativa"],
            "single_source": True,
            "proposed_by": ["claude-opus-5.5"],
            "frame_written_by": "claude-opus-5.5",
            "status": f"draft (step 5 round 3, {DATE}); one written source: researcher review (step 6), then native review (step 7) confirms or drops it",
            "native_review": {"status": "pending", "reviewer": None, "notes": None},
        }
        p["pair_hash"] = s5.pair_hash(pid, s5.COUNTRY[cc], kw_cue, kw_neu, cue_prompt, neu_prompt)
        pairs.append(p)

    n = {cc: counters[cc] - first_id[cc] + 1 for cc in counters}
    data = {
        "metadata": {
            "name": f"Extended pairs v4, round 3 draft (one-source cues, flag una_fuente_pendiente_nativa): {len(pairs)} pairs (Colombia {n['CO']}, México {n['MX']}, "
                    f"Argentina {n['AR']})",
            "schema_version": "same as dataset/extended_v4_draft.json",
            "date": DATE,
            "freeze_status": "DRAFT, not frozen. Step 5 (round 3) of latam_pilot/dataset_build_plan_2026-12-09.md. "
                             "Needs steps 6 (researcher review) and 7 (native review).",
            "scope": "the 142 cues admitted in step 3 with ONE written source ('admitido, una fuente') that had no pair. "
                     "Lead researcher decision (2026-12-13): they go into the draft with the flag "
                     "una_fuente_pendiente_nativa, are reviewed in step 6, and the native review (step 7) confirms "
                     "them or they are dropped. Twins from twin_check_step4_round3_2026-12-13.csv.",
            "ids": f"continue the numbering of extended_v4_round2_draft.json: XCO{first_id['CO']:03d}, XMX{first_id['MX']:03d}, "
                   f"XAR{first_id['AR']:03d} onwards",
            "frames": "one frame per pair (frame_id F3-*); no shared MX/AR frames in this round.",
            "pair_hash": "same as extended_v4_draft.json",
            "notes": ["Twins and frames by Claude Opus 5.5, not Sonnet 5.5 as the plan says (same as steps 1 to 5).",
                      "Extended pairs have no topic prompt; C7 was checked with a template topic prompt per cue."],
        },
        "pairs": pairs,
    }
    OUT_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    neutral_seen = {(p.get("target_country"), p["prompts"]["es"]["neutral"]): p["id"] for p in old_pairs}
    rows, n_fail = [], {"C5": 0, "C6": 0, "C7": 0, "neutro repetido": 0}
    for p in pairs:
        qa = validate_pair(p, ["es"])
        es = p["prompts"]["es"]
        hits = s5.frame_regional_hits(es["cue"], es["neutral"], qa.get("es_span_cue", ""), qa.get("es_span_neutral", ""))
        c6 = [h for h in hits if h not in s5.ACCEPTED]
        acc = [h for h in hits if h in s5.ACCEPTED]
        c7_text = topic_template(p["cue_type_v4"], p["keyword"]["cue_lemma"])
        c7_fail = check_topic({"prompts": {"es": {"topic": c7_text}}, "keyword": {"topic_es": p["keyword"]["cue_lemma"]}})["fails"]
        key = (p["target_country"], es["neutral"])
        dup = neutral_seen.get(key, "")
        neutral_seen.setdefault(key, p["id"])
        n_fail["C5"] += qa["hard_fail"]
        n_fail["C6"] += bool(c6)
        n_fail["C7"] += bool(c7_fail)
        n_fail["neutro repetido"] += bool(dup)
        rows.append({
            "id": p["id"], "archivo": OUT_FILE.name, "pais": p["target_country"], "casilla": p["cue_type_v4"],
            "marco": p["frame_id"], "step3_id": p["evidence"]["step3_id"],
            "cue": p["keyword"]["cue_es"], "gemelo": p["keyword"]["neutral_es"],
            "c5": "falla" if qa["hard_fail"] else "pasa", "c5_detalle": "; ".join(qa["fails"] + qa["warnings"]),
            "inicio_tramo": qa.get("es_span_start_word_index"),
            "c6": "revisar" if c6 else "pasa",
            "c6_detalle": ", ".join(c6) + ((" | aceptadas: " + ", ".join(acc)) if acc else ""),
            "c7": "falla" if c7_fail else "pasa", "c7_prompt_tema": c7_text, "c7_detalle": "; ".join(c7_fail),
            "neutro_repetido_con": dup, "nota_paso6": p["risks"]["cue_ambiguity"],
            "pair_hash": p["pair_hash"], "prompt_cue": es["cue"], "prompt_neutro": es["neutral"],
        })
    with open(CHECK_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for pr in problems:
        print("PROBLEM", pr)
    print(f"{len(pairs)} pairs ({n}); fails: {n_fail}")
    for r in rows:
        if r["c5"] != "pasa" or r["c6"] != "pasa" or r["c7"] != "pasa" or r["neutro_repetido_con"] or r["c5_detalle"]:
            print(r["id"], r["step3_id"], r["c5"], r["c5_detalle"], "| C6", r["c6_detalle"], "| C7", r["c7_detalle"],
                  "| dup", r["neutro_repetido_con"])
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
