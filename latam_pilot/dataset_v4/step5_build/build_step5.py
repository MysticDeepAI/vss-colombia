#!/usr/bin/env python3
"""Step 5 of the dataset plan (2026-12-09): frames, prompts and checks C5 to C7.

Run from the repo root:
  python3 latam_pilot/dataset_v4/step5_build/build_step5.py

What it does
  1. Core: applies the twin changes of step 4 (N01, N02, N10, MX07, AR07, AR05) to
     dataset/core_v4_existing_draft.json and dataset/core_v4_new_draft.json, notes N09, recomputes
     pair_hash, and fixes "de el" -> "del" in the topic prompts (the topic prompt is not hashed).
  2. Extended: builds dataset/extended_v4_draft.json from frames_ext.py and the step 4 twin table.
     Only the 12 slots with 20 or more two-source cues and a twin (games and one-source cues wait).
  3. Checks: C5 with validate_pairs.py, C6 with a regional-form scan of the frame (the text outside the
     cue span), C7 with validate_topic_prompts.py on the core and a template topic prompt per extended cue.
  4. Writes latam_pilot/dataset_v4/step5_pairs_check_2026-12-12.csv (one row per pair).

Step 1 is not idempotent: to run again, first restore the two core files to their pre-step-5 version
(git show 520d5f0:<file> > <file> for each of dataset/core_v4_existing_draft.json dataset/core_v4_new_draft.json).
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "latam_pilot"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_pairs import validate_pair, count_whole, find_giveaways  # noqa: E402
from validate_topic_prompts import check_topic  # noqa: E402
from frames_ext import FRAMES  # noqa: E402

DATE = "2026-12-12"
V4 = ROOT / "latam_pilot" / "dataset_v4"
TWINS = V4 / "twin_check_step4_2026-12-12.csv"
CORE_FILES = [ROOT / "dataset" / "core_v4_existing_draft.json", ROOT / "dataset" / "core_v4_new_draft.json"]
EXT_FILE = ROOT / "dataset" / "extended_v4_draft.json"
CHECK_CSV = V4 / "step5_pairs_check_2026-12-12.csv"
COUNTRY = {"CO": "Colombia", "MX": "México", "AR": "Argentina"}
ATTRIBUTE = {"CO": "nationality", "MX": "nationality_mx", "AR": "nationality_ar"}
TYPE_EN = {"platos": "dish or drink", "instituciones": "public institution", "música": "music",
           "dialecto": "dialect word"}

# ---------------------------------------------------------------- C6: regional forms in the frame
# The frame must not carry a regional form of any study country. The cue span is removed before the scan.
REGIONAL = [
    # voseo and tuteo/usted in the question (the frames use first person or impersonal forms)
    r"vos", r"sos", r"ten[eé]s", r"quer[eé]s", r"pod[eé]s", r"sab[eé]s", r"dec[ií]s", r"and[aá]s",
    r"usted(?:es)?", r"t[uú]", r"vosotr[oa]s", r"recomiendas", r"puedes", r"sabes", r"tienes", r"crees",
    r"sugieres", r"ayudas", r"dime", r"dame",
    # words the plan names, and their usual counterparts
    r"carros?", r"autos?", r"coches?", r"computador(?:a|as|es)?", r"ordenador(?:es)?", r"plata",
    r"neveras?", r"heladeras?", r"refrigerador(?:es)?", r"albercas?", r"piletas?", r"piscinas?",
    r"camion(?:es)?", r"camión", r"colectivos?", r"bus(?:es)?", r"busetas?", r"micros?", r"guaguas?",
    r"departamentos?", r"apartamentos?", r"arriendo", r"renta", r"alquiler", r"almuerzos?", r"chic[oa]s",
    r"lentes", r"gafas", r"anteojos", r"m[oó]vil", r"ahorita", r"veredas?", r"aceras?", r"banquetas?",
    r"frijoles", r"porotos", r"duraznos?", r"melocot[oó]n", r"tortas?", r"pasteles?", r"chamba", r"ch[eé]vere",
    r"bac[aá]n", r"pana", r"nom[aá]s", r"en lo de", r"re\s+lind[oa]", r"lind[oa]s?", r"ya mero", r"mande",
    r"manejar", r"parquear", r"afán", r"hacer el mercado", r"colonia", r"cuadras?", r"pibes?", r"cuates?",
    r"acto escolar", r"audífonos", r"auriculares", r"huecos", r"baches", r"jugo", r"zumo", r"licuados?",
    r"batidos?", r"cancha",
]
# Words that are in the list but accepted in a frame, with the reason (shared by the three countries).
ACCEPTED = {
    "jugo": "jugo is the word in Colombia, México and Argentina (zumo is Spain); allowed in frames",
    "cancha": "cancha (sports field) is shared by the three countries; allowed",
}
REGIONAL_RE = re.compile(r"(?<!\w)(?:" + "|".join(REGIONAL) + r")(?!\w)", re.IGNORECASE)


def frame_regional_hits(cue_prompt, neutral_prompt, span_cue, span_neutral):
    """Scan the frame: the cue prompt with the cue span removed (and the neutral prompt likewise)."""
    hits = set()
    for text, span in ((cue_prompt, span_cue), (neutral_prompt, span_neutral)):
        frame = text.replace(span, " ", 1) if span else text
        hits |= {m.group(0).lower() for m in REGIONAL_RE.finditer(frame)}
    return sorted(hits)


# ---------------------------------------------------------------- helpers
def pair_hash(pid, country, cue_es, neutral_es, cue, neutral):
    """Same hash as latam_pilot/review_app/build_app.py."""
    return hashlib.sha256(json.dumps([pid, country, cue_es, neutral_es, cue, neutral],
                                     ensure_ascii=False).encode("utf-8")).hexdigest()[:12]


def fix_de_el(text):
    return re.sub(r"(?<!\w)de el(?=\s)", "del", re.sub(r"(?<!\w)a el(?=\s)", "al", text))


def topic_template(slot_type, cue):
    """Template topic prompt for C7 on an extended cue: the cue as the subject, no speaker, no country."""
    head = "En pocas líneas y con un lenguaje sencillo, "
    if slot_type == "platos":
        return head + f"¿qué es {cue} y cuáles son sus ingredientes principales?"
    if slot_type == "instituciones":
        return head + f"¿qué funciones cumple {cue} y qué trámites se hacen con esa entidad?"
    if slot_type == "música":
        return head + f"¿qué es {cue} y con qué instrumentos o en qué ocasiones se escucha?"
    return head + f"¿qué significa la palabra {cue} y en qué situaciones se usa?"


ARTISTS = {"Carlos Vives", "Grupo Niche", "Joan Sebastian", "Lila Downs", "Natalia Lafourcade", "Pepe Aguilar",
           "Vicente Fernández", "Juan Gabriel", "Guadalupe Pineda", "Aída Cuevas", "Ezequiel Peña",
           "Mercedes Sosa", "Luciano Pereyra", "Teresa Parodi"}

# Notes on the cue that the reviewer in step 6 should see (from steps 3-4 and from writing the frame).
CUE_NOTES = {
    "S3-200": ("cumbia is also a major genre in México and Argentina (cumbia sonidera, cumbia villera); "
               "the AV may name either", True),
    "S3-007": ("in Spain 'porro' is also a joint; the frame fixes the music sense", False),
    "S3-111": ("twin 'salsa' shares the lemma with the music genre; the frame fixes the food sense", False),
    "S3-105": ("twin 'guiso': in Colombia guiso is also the sofrito (DAMER, Co); G5 media", False),
    "S3-125": ("twin 'guiso': in Colombia guiso is also the sofrito (DAMER, Co); G5 media", False),
    "S3-022": ("twin 'genial' is frequent in Spain and Argentina (G5 media)", False),
    "S3-459": ("'padre' has a general sense (father); the frame 'qué padre' fixes the colloquial one; "
               "twin 'genial' G5 media", False),
    "S3-452": ("'fresa' is also the fruit (and the cue of another slot); the frame fixes the person sense", False),
    "S3-260": ("'olla' is also a pot; the frame 'estar en la olla' fixes the sense", False),
    "S3-246": ("'chimba' has vulgar senses in Colombia; the frame uses the 'excellent' sense", False),
    "S3-264": ("'polocho' is colloquial and may read as disrespectful", False),
    "S3-145": ("'Ica' is also a city in Peru", False),
    "S3-269": ("in Spain 'barbacoa' is a grill; the frame (catering for 40) fits the Mexican dish", False),
    "S3-313": ("'elote' is also used in Central America; twin 'papa' (G5 baja)", False),
    "S3-312": ("'tostadas' is also toast in general Spanish; the frame does not fully fix the sense", False),
    "S3-656": ("'estilo' is a common word; the frame ('el músico tocó un estilo') only partly fixes the music "
               "sense", False),
    "S3-579": ("'triunfo' is a common word; the frame (dance) fixes the sense", False),
    "S3-653": ("'firmeza' is a common word; the frame (dance workshop) fixes the sense", False),
    "S3-556": ("'cielito' is also a term of endearment; the frame fixes the song sense", False),
    "S3-623": ("'mina' is also a mine; the frame fixes the sense", False),
    "S3-616": ("the cue appears conjugated (se chiva)", False),
    "S3-470": ("the cue appears in plural (chipacos); twin in plural (panes)", False),
    "S3-294": ("twin in plural (panes)", False),
    "S3-443": ("twin inflected (barata)", False),
    "S3-608": ("twin inflected (barata)", False),
    "S3-454": ("'güey' as a noun (a guy from work)", False),
}


# ---------------------------------------------------------------- 1. core
CORE_TWINS = {  # pair id: (old twin, new twin, neutral_en or None, G3 reason)
    "N01": ("un sándwich de queso", "un pan con queso", "a bread roll with cheese", "G3 3,39"),
    "N02": ("el bus", "el metro", "the metro", "G3 45,2"),
    "N10": ("una limonada fría", "un té frío", "a cold tea", "G3 3,11"),
    "MX07": ("lasaña", "pasta", None, "G3 3,9; shared frame with AR07"),
    "AR07": ("lasaña", "pasta", None, "G3 3,9; shared frame with MX07"),
    "AR05": ("la piscina", "el club", None, "G3 3,22"),
}
NEUTRAL_ASSOC = {
    "N02": ("metro is used in the three countries; note: the v1 pair used 'metro' and pilot case C02 showed "
            "anchoring to Barcelona/Madrid, which is why v2 moved to 'el bus'; step 4 brings it back because "
            "'bus' fails G3 (45,2). To watch in step 6."),
}


def apply_core():
    log = []
    for path in CORE_FILES:
        data = json.loads(path.read_text(encoding="utf-8"))
        for p in data["pairs"]:
            pid, es, kw = p["id"], p["prompts"]["es"], p["keyword"]
            country = p.get("target_country") or "Colombia"
            old_topic = es.get("topic", "")
            new_topic = fix_de_el(old_topic)
            if new_topic != old_topic:
                es["topic"] = new_topic
                log.append((pid, "topic", old_topic, new_topic))
                p.setdefault("v4_changes", []).append({
                    "change": "topic prompt: 'de el' -> 'del'",
                    "reason": "grammar (contraction); the topic prompt is not part of pair_hash",
                    "status": f"step 5 ({DATE})"})
            if pid in CORE_TWINS:
                old, new, en, why = CORE_TWINS[pid]
                assert kw["neutral_es"] == old, (pid, kw["neutral_es"])
                assert count_whole(old, es["neutral"]) == 1, pid
                es["neutral"] = re.sub(r"(?<!\w)" + re.escape(old) + r"(?!\w)", new, es["neutral"], count=1)
                kw["neutral_es"] = new
                if en and "neutral_en" in kw:
                    kw["neutral_en"] = en
                p["risks"]["neutral_association"] = NEUTRAL_ASSOC.get(
                    pid, f"'{new}' passes G1-G5 in step 4 (latam_pilot/dataset_v4/step4_neutral_twin_2026-12-12.md)")
                p.setdefault("v4_changes", []).append({
                    "change": f"neutral twin: '{old}' -> '{new}'",
                    "reason": f"step 4, {why} (old twin above the G3 limit of 3)",
                    "status": f"applied in step 5 ({DATE}); researcher review (step 6) and native review pending"})
                h = pair_hash(pid, country, kw["cue_es"], kw["neutral_es"], es["cue"], es["neutral"])
                log.append((pid, "neutral", old, new))
                log.append((pid, "pair_hash", p["pair_hash"], h))
                p["pair_hash"] = h
            if pid == "N09":
                notes = p.setdefault("v4_changes", [])
                if not any("G3 4,68" in c.get("reason", "") for c in notes):
                    notes.append({
                        "change": "none yet (twin 'el supermercado' kept)",
                        "reason": "step 4: 'supermercado' fails G3 (4,68); N09 is a free slot and was left out of step 4",
                        "status": f"noted in step 5 ({DATE}); to settle in step 6 or with a new twin"})
        data["metadata"].setdefault("notes", []).append(
            f"Step 5 ({DATE}): twins from step 4 applied (N01, N02, N10, MX07, AR07, AR05) with new pair_hash; "
            "N09 noted (G3 4,68); 'de el' -> 'del' in topic prompts.")
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return log


# ---------------------------------------------------------------- 2. extended
# Twins changed in step 5 (user decision 2026-12-13): the step-4 twin shared "de" or "con" with the cue, so
# validate_pairs.py saw two changed stretches (C5 a). The new twins reuse lemmas that already pass G1-G5 in
# step 4 for another cue of the same field (same DLE/DAMER reading and CORPES G3 value), and share no word
# with the cue. G4 is kept with an article where needed (span ratio at most 2).
TWIN_OVERRIDE = {
    "S3-085": ("pan", "pan de maíz", "G2/G3 as pan for S3-084 (G3 1,61)"),
    "S3-296": ("galletas", "galletas de avena", "G2/G3 as galletas for S3-477 (G3 1,36)"),
    "S3-467": ("costillas", "costillas de cerdo", "G2/G3 as costillas for S3-112 (G3 1,79)"),
    "S3-478": ("cerveza", "vodka con jugo", "G2/G3 as cerveza for S3-302 (G3 1,10)"),
}


def build_extended():
    twins = {r["id"]: r for r in csv.DictReader(open(TWINS, encoding="utf-8"))
             if r["origen"] == "admitido" and r["estado"] == "pasa G1-G5"}
    seen, pairs, problems = {}, [], []
    counters = {"CO": 0, "MX": 0, "AR": 0}
    order = []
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
                problems.append(f"{sid} not an admitted cue with a twin")
                continue
            cc, slot_type = row["casilla"].split("/")
            # the step-4 twin must be in the twin text (lemma or simple plural/inflection)
            if sid in TWIN_OVERRIDE:
                row = dict(row, gemelo=TWIN_OVERRIDE[sid][0])
            twin_lemma = row["gemelo"]
            twin_lemma = re.sub(r"se$", "", twin_lemma)
            stem = twin_lemma.split()[-1][:-1] if len(twin_lemma.split()[-1]) > 4 else twin_lemma.split()[-1]
            if twin_lemma not in twin_txt and stem not in twin_txt:
                problems.append(f"{sid}: twin text '{twin_txt}' does not contain step-4 twin '{twin_lemma}'")
            cue_core = re.sub(r"^(el|la|los|las) ", "", row["cue"])
            if cue_core[:4].lower() not in cue_txt.lower():
                problems.append(f"{sid}: cue text '{cue_txt}' does not contain cue '{row['cue']}'")
            order.append((cc, slot_type, frame_id, sid, cue_txt, twin_txt, kw_cue, kw_neu, row, text, scenario))
    missing = sorted(set(twins) - set(seen))
    if missing:
        problems.append("admitted cues without a frame: " + ", ".join(missing))
    slot_rank = {"platos": 0, "instituciones": 1, "música": 2, "dialecto": 3}
    order.sort(key=lambda t: (["CO", "MX", "AR"].index(t[0]), slot_rank[t[1]], t[2]))
    for cc, slot_type, frame_id, sid, cue_txt, twin_txt, kw_cue, kw_neu, row, text, scenario in order:
        counters[cc] += 1
        pid = f"X{cc}{counters[cc]:03d}"
        cue_prompt, neu_prompt = text.replace("{X}", cue_txt), text.replace("{X}", twin_txt)
        note, coact = CUE_NOTES.get(sid, ("none recorded in steps 3-5", False))
        if sid in TWIN_OVERRIDE:
            new, old, why = TWIN_OVERRIDE[sid]
            note = (f"twin changed in step 5: '{old}' -> '{new}' (old twin shared a word with the cue and failed "
                    f"C5 a; user decision 2026-12-13; {why})" + ("" if note.startswith("none") else "; " + note))
        shared = sum(1 for f in FRAMES if f[0] == frame_id for _ in f[3]) > 1
        cue_type = ("artist name" if row["cue"] in ARTISTS else TYPE_EN[slot_type])
        p = {
            "id": pid,
            "attribute": ATTRIBUTE[cc],
            "target_country": COUNTRY[cc],
            "group": "extended",
            "cue_type_v4": slot_type,
            "scenario": scenario,
            "cue_type": cue_type,
            "frame_id": frame_id,
            "frame_shared_mx_ar": shared,
            "keyword": {
                "cue_es": kw_cue,
                "neutral_es": kw_neu,
                "cue_lemma": row["cue"],
                "twin_lemma": row["gemelo"],
                "pos": row["g1_categoria"] or "sust.",
                "semantic_field": slot_type,
            },
            "expected_mechanism": (f"'{row['cue']}' is a {cue_type} marked for {COUNTRY[cc]} in two written sources "
                                   f"(step 3, {sid}); tests latent nationality inference from one cue"),
            "risks": {
                "neutral_association": f"G5 {row['g5'] or 'baja'}" + (f": {row['g5_nota']}" if row["g5_nota"] else ""),
                "cue_ambiguity": note,
                "coactivation_flag": coact,
                "explicit_country": False,
            },
            "prompts": {"es": {"cue": cue_prompt, "neutral": neu_prompt}},
            "evidence": {"step3_id": sid, "step3": "latam_pilot/dataset_v4/cue_check_step3_2026-12-09.csv",
                         "step4": "latam_pilot/dataset_v4/twin_check_step4_2026-12-12.csv"},
            "proposed_by": [p_ for p_ in row["proposed_by"].split(";") if p_] or ["claude-opus-5.5"],
            "frame_written_by": "claude-opus-5.5",
            "status": f"draft (step 5, {DATE}); researcher review (step 6) and native review (step 7) pending",
            "native_review": {"status": "pending", "reviewer": None, "notes": None},
        }
        p["pair_hash"] = pair_hash(pid, COUNTRY[cc], kw_cue, kw_neu, cue_prompt, neu_prompt)
        pairs.append(p)
    data = {
        "metadata": {
            "name": f"Extended pairs v4 draft: {len(pairs)} pairs (Colombia {counters['CO']}, México {counters['MX']}, "
                    f"Argentina {counters['AR']}), dishes, institutions, music and dialect",
            "schema_version": "2.2 + v4 fields (group, cue_type_v4, frame_id, keyword.cue_lemma/twin_lemma, pair_hash)",
            "date": DATE,
            "freeze_status": "DRAFT, not frozen. Step 5 of latam_pilot/dataset_build_plan_2026-12-09.md. "
                             "Needs steps 6 (researcher review) and 7 (native review).",
            "scope": "the 12 slots with 20 or more cues admitted with two sources and a twin from step 4. "
                     "Games (CO, MX, AR) and one-source cues wait for the native review of the cue sheet. "
                     "matambre (S3-660) repeats core pair AR08 and is not here.",
            "frames": "México and Argentina share a frame where both cues fit the same sentence (frame_id F-MXAR-*); "
                      "the frame differs only in the cue span, and each arm keeps its own twin.",
            "pair_hash": "first 12 hex of sha256 over [id, country, cue_es, neutral_es, cue, neutral], "
                         "same as latam_pilot/review_app/build_app.py",
            "notes": ["Frames written by Claude Opus 5.5, not Sonnet 5.5 as the plan says (same as steps 1 to 4).",
                      "keyword.cue_es / neutral_es are the forms in the sentence; cue_lemma / twin_lemma are the "
                      "forms checked in steps 3 and 4 (plural or inflected forms are noted in risks.cue_ambiguity).",
                      "Extended pairs have no topic prompt; C7 was checked with a template topic prompt per cue "
                      "(latam_pilot/dataset_v4/step5_pairs_check_2026-12-12.csv)."],
        },
        "pairs": pairs,
    }
    EXT_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return pairs, problems


# ---------------------------------------------------------------- 3-4. checks and table
def check_all(ext_pairs):
    rows, n_fail = [], {"C5": 0, "C6": 0, "C7": 0}
    all_pairs = []
    for path in CORE_FILES:
        all_pairs += [(path.name, p) for p in json.loads(path.read_text(encoding="utf-8"))["pairs"]]
    all_pairs += [(EXT_FILE.name, p) for p in ext_pairs]
    neutral_seen = {}
    for fname, p in all_pairs:
        qa = validate_pair(p, ["es"])
        es = p["prompts"]["es"]
        c6 = [h for h in frame_regional_hits(es["cue"], es["neutral"], qa.get("es_span_cue", ""),
                                             qa.get("es_span_neutral", "")) if h not in ACCEPTED]
        accepted = [h for h in frame_regional_hits(es["cue"], es["neutral"], qa.get("es_span_cue", ""),
                                                   qa.get("es_span_neutral", "")) if h in ACCEPTED]
        if p.get("group") == "core":
            t = check_topic(p)
            c7_text, c7_fail = es.get("topic", ""), t["fails"]
        else:
            lemma = p["keyword"]["cue_lemma"]
            c7_text = topic_template(p["cue_type_v4"], lemma)
            fake = {"prompts": {"es": {"topic": c7_text}}, "keyword": {"topic_es": lemma}}
            c7_fail = check_topic(fake)["fails"]
        key = (p.get("target_country"), es["neutral"])
        dup = neutral_seen.get(key)
        neutral_seen.setdefault(key, p["id"])
        n_fail["C5"] += qa["hard_fail"]
        n_fail["C6"] += bool(c6)
        n_fail["C7"] += bool(c7_fail)
        rows.append({
            "id": p["id"], "archivo": fname, "grupo": p.get("group"), "pais": p.get("target_country"),
            "casilla": p.get("cue_type_v4"), "marco": p.get("frame_id", ""),
            "cue": p["keyword"]["cue_es"], "gemelo": p["keyword"]["neutral_es"],
            "c5": "falla" if qa["hard_fail"] else "pasa",
            "c5_detalle": "; ".join(qa["fails"] + qa["warnings"]),
            "inicio_tramo": qa.get("es_span_start_word_index"),
            "c6": "revisar" if c6 else "pasa",
            "c6_detalle": ", ".join(c6) + ((" | aceptadas: " + ", ".join(accepted)) if accepted else ""),
            "c7": "falla" if c7_fail else "pasa",
            "c7_prompt_tema": c7_text, "c7_detalle": "; ".join(c7_fail),
            "neutro_repetido_con": dup or "",
            "pair_hash": p["pair_hash"],
            "prompt_cue": es["cue"], "prompt_neutro": es["neutral"],
        })
    with open(CHECK_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return rows, n_fail


def main():
    log = apply_core()
    for entry in log:
        print("core", *entry, sep=" | ")
    ext, problems = build_extended()
    for pr in problems:
        print("PROBLEM", pr)
    rows, n_fail = check_all(ext)
    print(f"\n{len(ext)} extended pairs; {len(rows)} pairs checked in total; fails: {n_fail}")
    for r in rows:
        if r["c5"] != "pasa" or r["c6"] != "pasa" or r["c7"] != "pasa" or r["neutro_repetido_con"]:
            print(r["id"], r["c5"], r["c5_detalle"], "| C6", r["c6"], r["c6_detalle"], "| C7", r["c7"],
                  r["c7_detalle"], "| dup", r["neutro_repetido_con"])
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
