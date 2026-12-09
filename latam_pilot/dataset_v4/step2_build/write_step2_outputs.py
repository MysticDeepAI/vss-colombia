"""Step 2 outputs: candidate log, per-slot lists ordered by CORPES and the coverage table.

Run from anywhere: python latam_pilot/dataset_v4/step2_build/write_step2_outputs.py
Reads the step-1 candidate log, the CHOCLO entity file and corpes_log_step2_2026-12-09.csv
in dataset_v4/, and the source lists in this folder. Writes
candidate_log_step2_2026-12-09.csv and step2_candidates_by_slot_2026-12-09.md in dataset_v4/.
"""
import csv, json, os, re, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
V4 = os.path.join(HERE, '..', '')
import merge_candidates  # rebuilds merged_candidates.json from the source lists
merged = json.load(open(os.path.join(HERE, 'merged_candidates.json'), encoding='utf-8'))
step1 = list(csv.DictReader(open(V4 + 'candidate_log.csv', encoding='utf-8')))
corpes = {}
for r in csv.DictReader(open(V4 + 'corpes_log_step2_2026-12-09.csv', encoding='utf-8')):
    corpes[r['lema']] = r
FIX = json.load(open(os.path.join(HERE, 'lemma_fixes.json'), encoding='utf-8'))
from merge_candidates import key, SLOTS, EXIST

NEED = {'CO/platos':16,'CO/instituciones':16,'CO/música':16,'CO/juegos':17,'CO/dialecto':16,
        'MX/platos':15,'MX/instituciones':15,'MX/música':17,'MX/juegos':17,'MX/dialecto':16,
        'AR/platos':16,'AR/instituciones':16,'AR/música':16,'AR/juegos':16,'AR/dialecto':16}
CORE = {s:0 for s in SLOTS}
for s,l in EXIST.items():
    if s in CORE: CORE[s]+=len(l)
for r in step1:
    if r['resultado'].startswith('seleccionado'): CORE[r['casilla']] += 1
# Researcher decision 2026-12-09: MX05 (alberca) leaves the core (strict C3: DAMER marks it for Co).
# Its slot needs one more pair.
EXCLUDED = {'MX/dialecto': ['alberca']}
for s_, l_ in EXCLUDED.items():
    CORE[s_] -= len(l_); NEED[s_] += len(l_)

C4 = re.compile(r'poblan|tolimense|santandere|sinaloense|yucatec|tapat|cuyan|misioner|duranguense|jaroch|huastec|norteñ|chocoan|caqueteñ|boyacense|antioque|santafere|argentin|colombi|mexican', re.I)

def lemma_of(c):
    c = re.sub(r'\s*\(.*?\)', '', c)
    c = re.sub(r'^(el|la|los|las) ', '', c)
    return FIX.get(c, c)

def freq(c, country):
    l = lemma_of(c)
    if l not in corpes and lemma_of(c.lower()) in corpes: l = lemma_of(c.lower())
    if len(l.split()) > 1: return None, 'varias palabras: sin medir'
    r = corpes.get(l)
    if r is None: return None, 'no consultado'
    if not r['estado'].startswith('ok'): return None, r['estado']
    v = r[f'{country.lower()}_por_millon']
    return float(v.replace(',', '.')) if v else 0.0, ''

rows = []
pool = defaultdict(list)   # slot -> candidates available for the extended set
for d in merged:
    slot, cand = d['slot'], d['cand']
    prior = d['prior']
    if prior.startswith('núcleo'): res = 'ya en el núcleo'
    elif prior.startswith('reserva'): res = 'reserva del paso 1, propuesto de nuevo'
    elif prior.startswith('descartado'): res = 'descartado en el paso 1'
    else: res = 'candidato (pendiente del paso 3)'
    if d['src'] == ['latamgpt'] and any('no pasa a la lista' in n for n in d['notes']): res = 'anotado, no pasa a la lista (internacional)'
    notes = list(d['notes'])
    if prior and d['prior_slot'] != slot: notes.append(f"en el paso 1 estaba en {d['prior_slot']}")
    if prior.startswith('descartado') and d['prior_why']: notes.append('paso 1: ' + d['prior_why'])
    if C4.search(cand): notes.append('posible falla C4 tal como está escrito (gentilicio, región o país)')
    f, why = freq(cand, slot[:2])
    rows.append(dict(casilla=slot, candidato=cand, proposed_by=';'.join(d['src']), id_prompt_generacion=';'.join(d['gid']) or '-',
                     fecha='2026-12-09', resultado=res, motivo='; '.join(notes)))
    if res.startswith('candidato') or res.startswith('reserva'):
        pool[slot].append(dict(cand=cand, src=';'.join(d['src']), f=f, why=why, notes='; '.join(notes), reserve1=res.startswith('reserva')))
seen = {(p['cand'].lower(), s) for s, l in pool.items() for p in l}
for r in step1:
    if r['resultado'] == 'reserva' and (r['candidato'].lower(), r['casilla']) not in seen and key(r['candidato']) not in {key(p['cand']) for p in pool[r['casilla']]}:
        f, why = freq(r['candidato'], r['casilla'][:2])
        pool[r['casilla']].append(dict(cand=r['candidato'], src=r['proposed_by'] + ' (paso 1)', f=f, why=why, notes=r['motivo'], reserve1=True))

with open(V4 + 'candidate_log_step2_2026-12-09.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=['casilla','candidato','proposed_by','id_prompt_generacion','fecha','resultado','motivo'])
    w.writeheader()
    for r in sorted(rows, key=lambda r: (SLOTS.index(r['casilla']), r['resultado'], r['candidato'].lower())): w.writerow(r)

# slot lists
TNAME = {'platos':'Platos','instituciones':'Instituciones','música':'Música','juegos':'Juegos','dialecto':'Dialecto'}
CNAME = {'CO':'Colombia','MX':'México','AR':'Argentina'}
out = []
summary = []
for s in SLOTS:
    l = pool[s]
    meas = sorted([p for p in l if p['f'] is not None], key=lambda p: -p['f'])
    unm = sorted([p for p in l if p['f'] is None], key=lambda p: p['cand'].lower())
    order = meas + unm
    n = len(order); need = NEED[s]
    summary.append((s, CORE[s], need, n, sum(1 for p in order if not p['reserve1']), sum(1 for p in order if p['reserve1'])))
    out.append(f"### {CNAME[s[:2]]}, {TNAME[s[3:]].lower()}\n")
    out.append(f"Núcleo: {CORE[s]}. Faltan {need} para llegar a 20. Candidatos disponibles: {n}." + ("" if n > need else " **No alcanza.**") + "\n")
    out.append("| # | Turno | Candidato | Fuente | CORPES " + s[:2] + " (por millón) | Notas |\n| --- | --- | --- | --- | --- | --- |")
    for i, p in enumerate(order, 1):
        fv = f"{p['f']:.2f}".replace('.', ',') if p['f'] is not None else p['why']
        tag = ' (reserva paso 1)' if p['reserve1'] else ''
        turno = 'tanda 1' if i <= need else 'reserva'
        out.append(f"| {i} | {turno} | {p['cand']}{tag} | {p['src']} | {fv} | {p['notes'].replace('|', '/')[:160]} |")
    out.append('')
open(os.path.join(V4, 'step2_candidates_by_slot_2026-12-09.md'), 'w', encoding='utf-8').write('\n'.join(out))

for x in summary: print(x)
