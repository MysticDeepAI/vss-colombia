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
from sources import MODEL, DAMER, OFFICIAL, GAMES, GAMES2, BRAND, DAMER2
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
 'mute santandereano':'mute','kimbomba':'timbomba','buraco':'burako','arepas':'arepa','juego de las escondidas':'escondida','juego de las canicas':'canica','juego de la rana':'rana','escondidas':'escondida','yo-yo':'yoyo','chirimia':'chirimia','arepa con queso':'arepa con queso'}
def key(s):
    n = norm(s)
    return ALIAS.get(n, n)

# step-1 records
step1 = list(csv.DictReader(open(V4 + 'candidate_log.csv', encoding='utf-8')))
EXIST = {  # existing 20 pairs by slot
 'CO/platos': ['arepa con queso','ajiaco','bandeja paisa','aguapanela'], 'CO/instituciones': ['TransMilenio','Icetex','tutela'],
 'CO/música': ['vallenato'], 'CO/dialecto': ['tinto'], 'CO/libre': ['el Éxito'],
 'MX/platos': ['esquites'], 'MX/instituciones': ['IMSS'], 'MX/música': ['mariachi'], 'MX/juegos': ['el Turista'], 'MX/dialecto': [],  # MX05 alberca left the core in step 1 (replaced by MX21 cuate)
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
    if note and note not in d['notes']: d['notes'].append(note)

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
for (slot, cand, sid, name) in GAMES2:
    add(slot, cand, 'written-list', '', f"lista escrita ({sid}): '{name}'")
for slot, l in BRAND.items():
    for cand in l:
        add(slot, cand, 'claude-opus-5.5', f"gen-2026-12-09-04-{slot[:2]}-juegos-marca", 'juego de mesa de marca: falta la página del editor (paso 3)')
# DAMER, second sample (session-chosen seeds, see the step-2 report): games marked for one study country.
for (slot, cand, head, marks, gloss) in DAMER2:
    add(slot, cand, 'dictionary', '', f"DAMER '{head}' [{marks}]: {gloss}")
# LatamGPT stream: gen-2026-12-09-03 (Copuchat). Every item is logged. International genres and
# brand games with no tie to one country are logged but kept out of the slot lists.
LG_INTL = {'merengue','salsa','reggaeton','rock','pop','hip-hop','ludo','damas','ajedrez','domino','jenga','monopoly','scrabble',
           'parchis','uno','canasta','clue','pictionary','bolero','flan','churros','ceviche','juego de la oca','el juego de la oca'}
LG_TYPE = {'platos':'platos','instituciones':'instituciones','musica':'música','juegos':'juegos','dialecto':'dialecto'}
lg = json.load(open(os.path.join(V4, 'generation_log', 'gen-2026-12-09-03_raw.json'), encoding='utf-8'))
lg5 = json.load(open(os.path.join(V4, 'generation_log', 'gen-2026-12-09-05_raw.json'), encoding='utf-8'))
LG_SKIP = {'Cartas (Truco, Brisca, etc.)': 'no es un candidato único'}
for pid, v in lg.items():
    c, t = pid.split('-')
    slot = f'{c}/{LG_TYPE[t]}'
    for item in dict.fromkeys(v['lines']):
        if item in LG_SKIP: continue
        cand = item
        note = ''
        if norm(cand) in LG_INTL: note = 'LatamGPT: internacional o compartido, sin vínculo con un solo país (anotado, no pasa a la lista)'
        add(slot, cand, 'latamgpt', f'gen-2026-12-09-03-{pid}', note)
# Repeated run with a clean session per prompt (gen-2026-12-09-05). The 12 template answers are
# identical to gen-03; institutions use the approved variant "(no universidades)".
for pid, v in lg5.items():
    c, t = pid.split('-')
    slot = f'{c}/{LG_TYPE[t]}'
    for item in dict.fromkeys(v['lines']):
        if item in LG_SKIP: continue
        m = re.search(r'\(([^()]+)\)$', item)
        if m and ((slot, key(m.group(1))) in new or (slot[:2], key(m.group(1))) in known):
            item = m.group(1)   # same body as an existing candidate written by its acronym
        note = ''
        if norm(item) in LG_INTL: note = 'LatamGPT: internacional o compartido, sin vínculo con un solo país (anotado, no pasa a la lista)'
        add(slot, item, 'latamgpt', f'gen-2026-12-09-05-{pid}', note)
TYPE_ID = {'platos':'platos','instituciones':'instituciones','música':'musica','juegos':'juegos','dialecto':'dialecto'}
for slot, l in MODEL.items():
    for cand in l:
        add(slot, cand, 'claude-opus-5.5', f"gen-2026-12-09-02-{slot[:2]}-{TYPE_ID[slot[3:]]}", '')
json.dump([dict(v, key=k[1]) for k, v in new.items()], open(os.path.join(HERE, 'merged_candidates.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
from collections import Counter
_ = (Counter((v['slot'], bool(v['prior'])) for v in new.values()))
