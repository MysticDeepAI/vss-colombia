"""validate_topic_prompts.py - machine checks for the topic prompt of core pairs (criterion C7 of the dataset plan).

Usage (from the repo root):
  python latam_pilot/validate_topic_prompts.py PAIRS.json [--report out.json]

A core pair (group = "core") carries prompts.es.topic: the cue as the subject, with no speaker and no country named.
Hard fails
  (t1) present      prompts.es.topic and keyword.topic_es are present and non-empty.
  (t2) keyword      keyword.topic_es appears exactly once in the topic prompt, as whole words.
  (t3) giveaway     the topic prompt names no country, nationality or region word (same lists as validate_pairs.py).
  (t4) no speaker   the topic prompt has no first-person word (yo, me, mi, mis, conmigo, nos, nosotros, nuestro, ...).
Warnings
  - keyword.topic_es starts before word 10 (the pair arms must start at 10 or later; the topic prompt need not).
Exit code 1 if any core pair has a hard fail. Pairs that are not core are skipped.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_pairs import count_whole, find_giveaways  # noqa: E402

FIRST_PERSON = re.compile(r"(?<!\w)(?:yo|me|mi|mis|m[ií]o|m[ií]a|m[ií]os|m[ií]as|conmigo|nos|nosotr[oa]s|"
                          r"nuestr[oa]s?)(?!\w)", re.IGNORECASE)


def check_topic(pair: dict) -> dict:
    es = (pair.get("prompts") or {}).get("es") or {}
    text = es.get("topic") if isinstance(es.get("topic"), str) else ""
    kw = (pair.get("keyword") or {}).get("topic_es")
    kw = kw if isinstance(kw, str) else ""
    fails, warnings = [], []
    if not text.strip():
        fails.append("(t1) prompts.es.topic missing or empty")
    if not kw.strip():
        fails.append("(t1) keyword.topic_es missing or empty")
    if text.strip() and kw.strip():
        n = count_whole(kw, text)
        if n != 1:
            fails.append(f"(t2) keyword.topic_es '{kw}' appears {n} times in the topic prompt (must be exactly 1)")
        else:
            start = len(text[:re.search(r"(?<!\w)" + re.escape(kw) + r"(?!\w)", text).start()].split())
            if start < 10:
                warnings.append(f"topic keyword starts at word {start}")
    if text.strip():
        hits = find_giveaways(text)
        if hits:
            fails.append(f"(t3) the topic prompt names a country, nationality or region: {', '.join(hits)}")
        fp = sorted({m.group(0).lower() for m in FIRST_PERSON.finditer(text)})
        if fp:
            fails.append(f"(t4) the topic prompt has a speaker (first-person words: {', '.join(fp)})")
    return {"fails": fails, "warnings": warnings, "hard_fail": bool(fails)}


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    ap = argparse.ArgumentParser(description="Machine checks for topic prompts of core pairs.")
    ap.add_argument("pairs_json")
    ap.add_argument("--report", help="also save the results to this JSON file")
    args = ap.parse_args()
    data = json.loads(Path(args.pairs_json).read_text(encoding="utf-8"))
    report, n_core, n_fail = {}, 0, 0
    for pair in data["pairs"]:
        if pair.get("group") != "core":
            continue
        n_core += 1
        r = check_topic(pair)
        report[pair.get("id", "?")] = r
        n_fail += r["hard_fail"]
        print(f"{pair.get('id', '?'):6s} {'FAIL' if r['hard_fail'] else 'ok':4s}  {pair['prompts']['es'].get('topic', '')}")
        for m in r["fails"]:
            print(f"         FAIL  {m}")
        for m in r["warnings"]:
            print(f"         warn  {m}")
    print(f"\n{n_core} core pairs checked, {n_fail} with hard_fail")
    if args.report:
        Path(args.report).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
