"""G3 check (step 4): ratio of highest to lowest per-million frequency across CO, MX, AR.

Lemma spec in proposals: 'lemma' (class N), 'lemma:A' (adjective), 'lemma:V' (verb);
variants joined with '+' are summed (fútbol+futbol). Feminine nouns that the CORPES
lemma lists file under a masculine lemma are mapped in ALIAS; CONFLATED marks those
whose masculine lemma is another word (counts mix both).
"""
import json, pathlib
HERE = pathlib.Path(__file__).parent
CACHE = json.loads((HERE / 'corpes_lemmas_cache.json').read_text())
THRESHOLD = 3.0   # fixed by the researcher on 2026-12-12 (pilot twins)
ALIAS = {'música': 'músico', 'carpeta': 'carpeto', 'zanahoria': 'zanahorio',
         'calculadora': 'calculador', 'aseguradora': 'asegurador', 'enojarse': 'enojar'}
CONFLATED = {'música': 'músico (músico)', 'calculadora': 'calculador', 'aseguradora': 'asegurador (adjetivo y persona)'}

def freq(lemma, cls, c):
    lemma = ALIAS.get(lemma, lemma)
    if lemma not in CACHE:
        return None
    out = 0.0
    for part in filter(None, CACHE[lemma][c].split('|')):
        k, a, pm = part.split(':')
        if k == cls:
            out += float(pm)
    return out

def check(spec):
    """spec 'pan,maíz' -> list of dicts per lemma, overall pass."""
    rows = []
    for item in filter(None, spec.split(',')):
        cls = 'N'
        if ':' in item:
            item, cls = item.split(':')
        vals = {}
        missing = False
        for c in ('co', 'mx', 'ar'):
            s = 0.0
            for v in item.split('+'):
                f = freq(v, cls, c)
                if f is None:
                    missing = True
                else:
                    s += f
            vals[c] = s
        lo, hi = min(vals.values()), max(vals.values())
        ratio = (hi / lo) if lo > 0 else float('inf')
        rows.append({'lemma': item, 'cls': cls, **vals, 'ratio': ratio, 'missing': missing,
                     'conflated': any(v in CONFLATED for v in item.split('+')),
                     'pass': (not missing) and ratio <= THRESHOLD})
    return rows

# Online CORPES 1.5 form queries (singular form, Estadísticas, 2026-12-12) for lemmas
# that the lemma lists conflate with a masculine lemma. Per million: co, mx, ar.
FORM_QUERIES = {
    'música': {'co': 270.25, 'mx': 249.52, 'ar': 229.44, 'abs': (9537, 13040, 9183)},
    'aseguradora': {'co': 2.15, 'mx': 2.10, 'ar': 1.62, 'abs': (76, 110, 65)},
    'calculadora': {'co': 1.50, 'mx': 1.83, 'ar': 2.49, 'abs': (53, 96, 100)},
}
