"""Count the pairs that can still be built toward 500, per country and cue type.

Reads only files already in the repo (no new searches):
  dataset/core_v4_*_draft.json, dataset/extended_v4_draft.json,
  latam_pilot/dataset_v4/cue_check_step3_2026-12-09.csv,
  latam_pilot/dataset_v4/step3_second_opinion/agreement_juegos_2026-12-13.csv
Writes quota_table_2026-12-13.csv next to this script.
Run from the repo root: python latam_pilot/dataset_v4/quota_2026-12-13/compute_quota.py
"""
import csv, json, collections as C, pathlib

ROOT = pathlib.Path('.')
V4 = ROOT / 'latam_pilot/dataset_v4'
OUT = pathlib.Path(__file__).with_name('quota_table_2026-12-13.csv')
CODE = {'Colombia': 'CO', 'México': 'MX', 'Argentina': 'AR'}
TYPES = ['platos', 'instituciones', 'música', 'juegos', 'dialecto']
GAMES_QUOTA = {'CO': 10, 'MX': 11, 'AR': 20}  # decision 2026-12-12

def pairs(path):
    d = json.load(open(path, encoding='utf-8'))
    return d['pairs'] if isinstance(d, dict) else d

core, ext = C.Counter(), C.Counter()
for f in ['dataset/core_v4_existing_draft.json', 'dataset/core_v4_new_draft.json']:
    for p in pairs(ROOT / f):
        t = p['cue_type_v4'] if p['cue_type_v4'] in TYPES else 'libre'
        core[(CODE[p['target_country']], t)] += 1
for p in pairs(ROOT / 'dataset/extended_v4_draft.json'):
    ext[(CODE[p['target_country']], p['cue_type_v4'])] += 1

cc = list(csv.DictReader(open(V4 / 'cue_check_step3_2026-12-09.csv', encoding='utf-8')))
paired = {p['evidence']['step3_id'] for p in pairs(ROOT / 'dataset/extended_v4_draft.json')}
adm_unpaired, one, pend = C.Counter(), C.Counter(), C.Counter()
for r in cc:
    k = tuple(r['casilla'].split('/'))
    if r['estado'] == 'admitido' and r['cand_id'] not in paired and k[1] == 'juegos':
        adm_unpaired[k] += 1
    elif r['estado'] == 'admitido, una fuente':
        one[k] += 1
    elif r['estado'] == 'pendiente':
        pend[k] += 1

both = C.Counter()
for r in csv.DictReader(open(V4 / 'step3_second_opinion/agreement_juegos_2026-12-13.csv', encoding='utf-8')):
    if r['bloque'] == 'A' and r['etiqueta_opus'] == 'propio' and r['etiqueta_latamgpt'] == 'propio':
        both[(CODE[r['pais']], 'juegos')] += 1

rows = []
for c in ['CO', 'MX', 'AR']:
    for t in TYPES + ['libre']:
        k = (c, t)
        today = core[k] + ext[k]
        if t == 'juegos':
            new_sure = adm_unpaired[k]
            need = max(0, GAMES_QUOTA[c] - today - new_sure)
            new_cond = min(need, both[k])
            one_rest = one[k] - new_cond
        else:
            new_sure, new_cond, one_rest = 0, one[k], 0
        rows.append(dict(pais=c, tipo=t, nucleo=core[k], extendidos_hoy=ext[k], pares_hoy=today,
                         nuevos_dos_fuentes=new_sure, nuevos_si_revision_nativa=new_cond,
                         total_propuesto=today + new_sure + new_cond,
                         una_fuente_en_reserva=one_rest, pendientes_sin_segunda_fuente=pend[k]))

keys = list(rows[0])
with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(rows)
tot = C.Counter()
for r in rows:
    for k in keys[2:]:
        tot[k] += r[k]
for r in rows:
    print(r)
print('TOTAL', dict(tot))
