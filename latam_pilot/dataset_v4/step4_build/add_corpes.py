"""Merge a CORPES lookup batch (JSON string from the browser) into corpes_lemmas_cache.json.

Values are "Clase:abs:per_million" joined by "|", per country, from the
CORPES lemma lists by country (rae.es, CORPES 1.0 frequency dictionary, CC BY-SA 4.0).
"""
import json, sys, pathlib
p = pathlib.Path(__file__).with_name('corpes_lemmas_cache.json')
cache = json.loads(p.read_text()) if p.exists() else {}
new = json.loads(sys.stdin.read())
cache.update(new)
p.write_text(json.dumps(cache, ensure_ascii=False, indent=0, sort_keys=True))
print(len(new), 'added;', len(cache), 'in cache')
