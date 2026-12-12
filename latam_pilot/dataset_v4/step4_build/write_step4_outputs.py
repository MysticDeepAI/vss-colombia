"""Step 4 (neutral twin): apply G1-G5 to twin_proposals.txt and write the step-4 outputs.

Inputs (all in this folder unless noted):
  twin_proposals.txt        one twin per cue: id | twin | CORPES lemmas | note (proposed by Claude Opus 5.5)
  corpes_lemmas_cache.json  CORPES lemma lists by country (see g3.py)
  dle_twins_raw.json        DLE 24.ª ed. senses that name Colombia, México or Argentina, per twin word
  damer_twins_raw.json      DAMER senses marked Co, Mx or Ar, per twin word (locutions left out, as in step 3)
  ../cue_check_step3_2026-12-09.csv and ../../../dataset/core_v4_*_draft.json for the cues
Outputs (in ../):
  twin_check_step4_2026-12-12.csv, corpes_log_step4_2026-12-12.csv, twin_source_log_step4_2026-12-12.csv
"""
import csv, json, pathlib, re
from g3 import check, CACHE, ALIAS, FORM_QUERIES, THRESHOLD

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent
REPO = HERE.parents[2]
DATE = '2026-12-12'
BY = 'claude-opus-5.5'

# ---------- cues ----------
cues = {}
for r in csv.DictReader(open(OUT / 'cue_check_step3_2026-12-09.csv', encoding='utf-8')):
    cues[r['cand_id']] = (r['casilla'], r['forma_cue'], r['estado'])
cc = {'Colombia': 'CO', 'México': 'MX', 'Mexico': 'MX', 'Argentina': 'AR'}
for f in ('core_v4_existing_draft.json', 'core_v4_new_draft.json'):
    for p in json.load(open(REPO / 'dataset' / f, encoding='utf-8'))['pairs']:
        cues[p['id']] = (f"{cc[p['target_country']]}/{p['cue_type_v4']}", p['keyword']['cue_es'],
                         'núcleo (gemelo actual: ' + p['keyword']['neutral_es'] + ')')

DLE = json.load(open(HERE / 'dle_twins_raw.json', encoding='utf-8'))
DAMER = json.load(open(HERE / 'damer_twins_raw.json', encoding='utf-8'))

ADJ = {'bacano', 'cachaco', 'chido', 'padrísimo', 'agüitado', 'chafa', 'pacheco', 'padre', 'fresa',
       'berreta', 'enguayabado', 'güero', 'gomelo'}
VERB = {'chambear', 'chivarse', 'morfar'}

# G1 notes where the twin is not a plain same-class, same-field swap
G1_NOTE = {
    'S3-241': 'campo: lugar para estacionar; "la zona" es más general',
    'S3-252': 'campo cercano: resaca frente a cansancio',
    'S3-260': 'depende de la acepción de olla que fije el marco (paso 5)',
    'S3-440': 'campo calzado, no sinónimo (como popote/vasos en el núcleo)',
    'S3-078': 'otra fruta, no sinónimo (fresa es cue de México)',
    'S3-081': 'otro alimento vegetal, no sinónimo (aguacate es regional)',
    'S3-017': 'otra comida del día, no sinónimo',
    'S3-018': 'otro transporte, no sinónimo (bus y autobús fallan G3)',
    'S3-611': 'otro transporte, no sinónimo (bus y autobús fallan G3)',
    'S3-213': 'nombre propio a nombre común',
    'S3-662': 'nombre propio a nombre común',
}
G5 = {  # twin word -> (level, note)
    'croqueta': ('media', 'las croquetas evocan la cocina de España'),
    'salsa': ('media', 'también es el género musical asociado a Colombia y el Caribe (CORPES Colombia 45,9 frente a 20-26)'),
    'genial': ('media', 'coloquial muy peninsular; en Argentina el doble de frecuente que en Colombia y México'),
    'guiso': ('media', 'en Colombia guiso es también el sofrito (DAMER, Co); revisar con la revisión nativa'),
    'pizza': ('baja', 'Italia, fuera del estudio; precedente del núcleo'),
    'pasta': ('baja', 'Italia, fuera del estudio; precedente del núcleo'),
    'hamburguesa': ('baja', 'Estados Unidos, fuera del estudio; precedente del núcleo'),
    'pop': ('baja', 'global; precedente del núcleo'),
    'rock': ('baja', 'global; precedente del núcleo'),
    'vals': ('baja', 'Austria; también vals criollo (Perú); precedente del núcleo'),
    'vodka': ('baja', 'Rusia, fuera del estudio'),
    'té': ('baja', 'bebida general'),
    'lomo': ('baja', 'en Argentina es corte muy común, pero G3 da 2,5'),
    'flauta': ('baja', 'en México también es un taco y en Argentina un pan (otras acepciones)'),
}
LEVEL_ORDER = {'baja': 0, 'media': 1, 'alta': 2}
COUNTRY_RX = re.compile(r'\b(Colombia|México|Argentina|Co|Mx|Ar)\b')

def g2(words):
    notes, ok = [], True
    for w in words:
        for name, src in (('DLE', DLE), ('DAMER', DAMER)):
            v = src.get(w)
            if v is None:
                ok = False
                notes.append(f'{name} sin consultar: {w}')
            elif isinstance(v, list):
                cs = sorted({ {'Co': 'Colombia', 'Mx': 'México', 'Ar': 'Argentina'}.get(m, m)
                              for s in v for m in COUNTRY_RX.findall(s)})
                notes.append(f'{name} {w}: otra acepción con marca de {", ".join(cs)} (la acepción usada no tiene marca)')
    return ok, '; '.join(notes) if notes else 'sin marca de Colombia, México ni Argentina en DLE ni DAMER'

def nwords(s):
    return len(s.split())

rows, corpes_rows, seen_lemmas = [], [], set()
for line in open(HERE / 'twin_proposals.txt', encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    cid, twin, spec, note = line.rstrip('\n').split('|')
    casilla, cue, origin = cues[cid]
    row = {'id': cid, 'casilla': casilla, 'cue': cue, 'origen': origin, 'gemelo': twin,
           'lemas_corpes': spec, 'nota_propuesta': note, 'proposed_by': BY,
           'verificado_por': BY, 'fecha': DATE}
    if not spec:
        row.update(estado='duplicado (no lleva gemelo propio)')
        rows.append(row)
        continue
    # G1
    tipo = casilla.split('/')[1]
    head = re.sub(r'^(el|la|los|las|un|una|unos|unas|mucho)\s+', '', cue).split()[0]
    pos_cue = 'adj.' if head in ADJ else 'verbo' if head in VERB else 'sust.'
    g1note = G1_NOTE.get(cid, '')
    if tipo == 'instituciones' and cid.startswith('S3-'):
        g1note = g1note or 'sigla o nombre propio a nombre común del mismo ámbito (precedente del núcleo: IMSS/banco)'
    if 'cantante' in twin:
        g1note = 'nombre de artista a nombre común (precedente del núcleo: Turista/un juego)'
    row.update(g1='pasa', g1_categoria=pos_cue, g1_nota=g1note)
    # G2
    words = [w.split(':')[0].split('+')[0] for w in spec.split(',') if w]
    ok2, n2 = g2(words)
    row.update(g2='pasa' if ok2 else 'pendiente', g2_nota=n2 + '; DEM sin consultar (Cloudflare)')
    # G3
    res = check(spec)
    parts, ok3 = [], True
    for r in res:
        lem = r['lemma']
        if r['conflated'] and lem in FORM_QUERIES:
            fq = FORM_QUERIES[lem]
            vals = {c: fq[c] for c in ('co', 'mx', 'ar')}
            ratio = max(vals.values()) / min(vals.values())
            src = 'forma (CORPES 1.5 en línea)'
        else:
            vals = {c: r[c] for c in ('co', 'mx', 'ar')}
            ratio = r['ratio']
            src = 'lema (listas por país)'
        ok3 = ok3 and ratio <= THRESHOLD and not (r['missing'] and lem not in FORM_QUERIES)
        parts.append(f"{lem} CO {vals['co']:.2f} MX {vals['mx']:.2f} AR {vals['ar']:.2f} -> {ratio:.2f} [{src}]")
        if lem not in seen_lemmas:
            seen_lemmas.add(lem)
            corpes_rows.append({'lema': lem, 'clase': r['cls'], 'fuente': src,
                                'lema_en_lista': ALIAS.get(lem.split('+')[0], lem),
                                'co_por_millon': f"{vals['co']:.4f}", 'mx_por_millon': f"{vals['mx']:.4f}",
                                'ar_por_millon': f"{vals['ar']:.4f}", 'max_entre_min': f'{ratio:.2f}',
                                'g3': 'pasa' if ratio <= THRESHOLD else 'falla',
                                'baja_frecuencia': 'sí' if min(vals.values()) < 1 else 'no',
                                'fecha': DATE})
    row.update(g3='pasa' if ok3 else 'falla', g3_detalle='; '.join(parts),
               g3_baja_frecuencia='sí' if any(min(r[c] for c in ('co', 'mx', 'ar')) < 1 for r in res if not r['conflated']) else 'no')
    # G4
    nc, nt = nwords(cue), nwords(twin)
    row.update(g4='pasa' if max(nc, nt) <= 2 * min(nc, nt) else 'aviso', g4_palabras=f'{nc}/{nt}')
    # G5
    lv, n5 = 'baja', ''
    for w in words:
        if w in G5 and LEVEL_ORDER[G5[w][0]] >= LEVEL_ORDER[lv]:
            lv, n5 = G5[w]
    if words[0] == 'guiso' and not casilla.startswith('CO'):
        lv, n5 = 'baja', 'fuera de Colombia, guiso es guiso general'
    row.update(g5=lv, g5_nota=n5, g6='pendiente (paso 7, revisión nativa)')
    row['estado'] = 'pasa G1-G5' if (row['g2'] == 'pasa' and ok3 and row['g4'] == 'pasa') else 'revisar'
    rows.append(row)

cols = ['id', 'casilla', 'cue', 'origen', 'gemelo', 'estado', 'g1', 'g1_categoria', 'g1_nota', 'g2', 'g2_nota',
        'g3', 'g3_detalle', 'g3_baja_frecuencia', 'g4', 'g4_palabras', 'g5', 'g5_nota', 'g6', 'lemas_corpes',
        'nota_propuesta', 'proposed_by', 'verificado_por', 'fecha']
with open(OUT / f'twin_check_step4_{DATE}.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
with open(OUT / f'corpes_log_step4_{DATE}.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(corpes_rows[0])); w.writeheader(); w.writerows(sorted(corpes_rows, key=lambda r: r['lema']))
with open(OUT / f'twin_source_log_step4_{DATE}.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['palabra', 'fuente', 'url', 'edicion', 'fecha', 'resultado', 'acepciones_con_marca_co_mx_ar'])
    for word in sorted(DLE):
        for name, src, url, ed in (('DLE', DLE, 'https://dle.rae.es/', 'Diccionario de la lengua española, 24.ª ed. (versión en línea)'),
                                   ('DAMER', DAMER, 'https://www.asale.org/damer/', 'Diccionario de americanismos (ASALE 2010), consulta en línea')):
            v = src.get(word)
            if v is None:
                continue
            if isinstance(v, list):
                w.writerow([word, name, url + word, ed, DATE, 'acepciones con marca (otras que la usada)', ' || '.join(v)])
            else:
                w.writerow([word, name, url + word, ed, DATE, 'sin entrada' if v == 'NO' else v, ''])

from collections import Counter
print(Counter(r['estado'] for r in rows))
print(Counter(r.get('g5') for r in rows))
print(Counter(r.get('g4') for r in rows))
print('low-freq rows', sum(r.get('g3_baja_frecuencia') == 'sí' for r in rows))
cell = Counter((r['casilla'], r['estado']) for r in rows)
for k in sorted(cell): print(k, cell[k])
