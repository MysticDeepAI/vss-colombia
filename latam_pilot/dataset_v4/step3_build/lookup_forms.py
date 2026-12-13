"""Formas de consulta (DAMER/DLE) para cada candidato de la lista maestra."""
import csv, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ART = {"el", "la", "los", "las", "un", "una"}
STOP = {"de", "del", "a", "al", "la", "las", "el", "los", "y", "o", "con", "en"}

def forms_for(c):
    base = re.sub(r"\s*\(.*?\)", "", c).strip()
    base = base.replace(",", "")
    words = base.split()
    if words and words[0].lower() in ART and len(words) > 1:
        words = words[1:]
    phrase = " ".join(words)
    low = phrase[0].lower() + phrase[1:] if phrase else phrase
    low = low.lower()
    forms = [low]
    def sing(w):
        out = []
        if w.endswith("es") and len(w) > 4: out.append(w[:-2])
        if w.endswith("s") and len(w) > 3: out.append(w[:-1])
        return out
    if len(words) == 1:
        forms += sing(low)
        return dict(forms=forms, phrase=None)
    content = [w.lower() for w in words if w.lower() not in STOP]
    for w in content:
        forms.append(w); forms += sing(w)
    return dict(forms=list(dict.fromkeys(forms)), phrase=low)

def main(types):
    rows = list(csv.DictReader(open(os.path.join(HERE, "master_list.csv"))))
    out = []
    for i, r in enumerate(rows):
        if r["casilla"].split("/")[1] not in types: continue
        f = forms_for(r["candidato"])
        out.append([i, r["casilla"][:2], f["forms"], f["phrase"]])
    print(json.dumps(out, ensure_ascii=False, separators=(",", ":")))

if __name__ == "__main__":
    main(sys.argv[1].split(","))
