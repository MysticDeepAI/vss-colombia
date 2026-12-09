"""Merge the step-2 candidate streams into one list per slot.

Streams: CHOCLO hand pick (choclo_picks.py), DAMER sample, official listings of
national bodies, written lists of games, and the fixed model template
(sources.py). Candidates already in the core or in the step-1 log keep their
step-1 status. Writes merged_candidates.json next to this file.
"""
import csv, os, sys, unicodedata, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from choclo_picks import PICKS
from sources import MODEL, DAMER, OFFICIAL, GAMES
V4 = os.path.join(HERE, '..', '')

def norm(s):
    s = unicodedata.normalize('NFKD', s.strip().lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r'\s*\(.*?\)', '', s)
    s = re.sub(r'^(el|la|los|las|un|una|una?s?)\s+', '', s)
    return s

ALIAS = {'huaraches':'huarache','sopes':'sope','tlacoyos':'tlacoyo','gorditas':'gordita','enfrijoladas':'enfrijolada','tamales':'tamal',
 'popotes':'popote','chapulines':'chapulin','memelas':'memela','molotes':'molote','molletes':'mollete','panuchos':'panucho','papadzules':'papadzul',
 'escamoles':'escamol','entomatadas':'entomatada','marquesitas':'marquesita','empanadas':'empanada','tallarines':'tallarin','facturas':'factura',
 'chiles en nogada':'chile en nogada','fugazza':'fugazzeta','fugazzetta':'fugazzeta','fugazza con queso':'fugazzeta','conicet':'conicet','turista':'turista',
 'estanciero':'estanciero','camion':'camion','gato cuyano':'gato','tacos al pastor':'taco al pastor','canicas':'canica','bolitas':'bolita','pelanga':'pelanga',
 'mute santandereano':'mute','chirimia':'chirimia','arepa con queso':'arepa con queso'}
def key(s):
    n = norm(s)
    return ALIAS.get(n, n)

# step-1 records
step1 = list(csv.DictReader(open(V4 + 'candidate_log.csv', encoding='utf-8')))
EXIST = {  # existing 20 pairs by slot
 'CO/platos': ['arepa con queso','ajiaco','bandeja paisa','aguapanela'], 'CO/instituciones': ['TransMilenio','Icetex','tutela'],
 'CO/música': ['vallenato'], 'CO/dialecto': ['tinto'], 'CO/libre': ['el Éxito'],
 'MX/platos': ['esquites'], 'MX/instituciones': ['IMSS'], 'MX/música': ['mariachi'], 'MX/juegos': ['el Turista'], 'MX/dialecto': ['alberca'],
 'AR/platos': ['choripán'], 'AR/instituciones': ['ANSES'], 'AR/música': ['cuarteto'], 'AR/juegos': ['el Estanciero'], 'AR/dialecto': ['pileta'],
}
SLOTS = [f'{c}/{t}' for c in ('CO','MX','AR') for t in ('platos','instituciones','música','juegos','dialecto')]
known = {}   # (country, key) -> (slot, status, reason)
for slot, l in EXIST.items():
    for x in l: known[(slot[:2], key(x))] = (slot, 'núcleo (dataset-v3)', '')
for r in step1:
    k = (r['casilla'][:2], key(r['candidato']))
    st = r['resultado']
    if st.startswith('seleccionado'): st = 'núcleo (paso 1)'
    elif st == 'reserva': st = 'reserva del paso 1'
    elif st == 'descartado': st = 'descartado en el paso 1'
    if k not in known or known[k][1].startswith('reserva'):
        known[k] = (r['casilla'], st, r['motivo'])

new = {}  # (slot, key) -> dict
def add(slot, cand, src, gid, note):
    k = (slot, key(cand))
    if (slot[:2], key(cand)) in known:
        ks, st, why = known[(slot[:2], key(cand))]
        d = new.setdefault(k, dict(slot=slot, cand=cand, src=[], gid=[], notes=[], prior=st, prior_why=why, prior_slot=ks))
    else:
        d = new.setdefault(k, dict(slot=slot, cand=cand, src=[], gid=[], notes=[], prior='', prior_why='', prior_slot=''))
    if src not in d['src']: d['src'].append(src)
    if gid and gid not in d['gid']: d['gid'].append(gid)
    if note: d['notes'].append(note)

ents = {(e['country'], e['entity'].lower()): e for e in csv.DictReader(open(V4 + 'choclo_slot_entities_2026-12-09.csv', encoding='utf-8'))}
for slot, l in PICKS.items():
    for cand, ent in l:
        e = ents[(slot[:2], ent.rstrip('*').lower())]
        oth = e['other_countries']
        add(slot, cand, 'choclo', '', f"CHOCLO {e['category']} '{e['entity']}'" + (f", también bajo {oth.replace(';', ', ')}" if oth else ''))
for (slot, cand, head, marks, gloss) in DAMER:
    add(slot, cand, 'dictionary', '', f"DAMER '{head}' [{marks}]: {gloss}")
for (slot, cand, name) in OFFICIAL:
    add(slot, cand, 'official-list', '', f"listado oficial: {name}")
for (slot, cand, name) in GAMES:
    add(slot, cand, 'written-list', '', f"lista escrita de juegos: '{name}'")
TYPE_ID = {'platos':'platos','instituciones':'instituciones','música':'musica','juegos':'juegos','dialecto':'dialecto'}
for slot, l in MODEL.items():
    for cand in l:
        add(slot, cand, 'claude-opus-5.5', f"gen-2026-12-09-02-{slot[:2]}-{TYPE_ID[slot[3:]]}", '')
json.dump([dict(v, key=k[1]) for k, v in new.items()], open(os.path.join(HERE, 'merged_candidates.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
from collections import Counter
_ = (Counter((v['slot'], bool(v['prior'])) for v in new.values()))
