"""Step 4, round 3 (2026-12-13): apply G1-G5 to twin_proposals_round3.txt (the 142 one-source cues).

Copy of write_step4_round2.py with round-3 inputs and outputs; rounds 1 and 2 are left untouched.
New CORPES/DLE/DAMER readings (13 words, built-in browser, 2026-12-13) are in *_round3.json.
Outputs: ../twin_check_step4_round3_2026-12-13.csv, ../corpes_log_step4_round3_2026-12-13.csv,
         ../twin_source_log_step4_round3_2026-12-13.csv

Round-2 docstring follows.

Step 4, round 2 (2026-12-13): apply G1-G5 to twin_proposals_round3.txt and write new step-4 outputs.

Same rules as write_step4_outputs.py (2026-12-12), which is left untouched. The round-2 cues are the
cues admitted with two sources in batches 8-10 (PR 24) and the 23 two-source game cues that had no twin.
New CORPES/DLE/DAMER readings are in *_round3 (see top).json and are merged over the step-4 ones.
Outputs: ../twin_check_step4_round3 (see top)_2026-12-13.csv, ../corpes_log_step4_round2_2026-12-13.csv,
         ../twin_source_log_step4_round3 (see top)_2026-12-13.csv

Original docstring follows.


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
DATE = '2026-12-13'
CACHE.update(json.loads((HERE / 'corpes_lemmas_cache_round2.json').read_text()))
CACHE.update(json.loads((HERE / 'corpes_lemmas_cache_round3.json').read_text()))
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
DLE.update(json.load(open(HERE / 'dle_twins_raw_round2.json', encoding='utf-8')))
DAMER = json.load(open(HERE / 'damer_twins_raw.json', encoding='utf-8'))
DAMER.update(json.load(open(HERE / 'damer_twins_raw_round2.json', encoding='utf-8')))
DLE.update(json.load(open(HERE / 'dle_twins_raw_round3.json', encoding='utf-8')))
DAMER.update(json.load(open(HERE / 'damer_twins_raw_round3.json', encoding='utf-8')))
ROUND2_WORDS = set(json.load(open(HERE / 'dle_twins_raw_round3.json', encoding='utf-8')))

ADJ = {'bacano', 'cachaco', 'chido', 'padrísimo', 'agüitado', 'chafa', 'pacheco', 'padre', 'fresa',
       'berreta', 'enguayabado', 'güero', 'gomelo',
       'atembado', 'chichipato', 'chanda', 'toche', 'achantado', 'groso', 'cheto', 'chanta', 'mersa',
       'macanudo', 'otario', 'lambón', 'atorrante',
       'berraco', 'berriondo', 'guache', 'gil', 'posta', 'piola', 'jetatore'}
VERB = {'chambear', 'chivarse', 'morfar', 'chiquear', 'bancar', 'garpar', 'chusmear', 'saltar',
        'viaticar', 'emberracarse', 'culebrearse', 'jugar'}
INTERJ = {'híjole', 'órale'}
PRON = {'sumercé'}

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
    # round 2
    'S3-677': 'campo cercano: rasgo de carácter (lambón es adulador)',
    'S3-695': 'campo cercano: sustancia derivada del petróleo (chapopote es alquitrán)',
    'S3-698': 'interjección; CORPES mide bueno como adjetivo',
    'S3-699': 'otra hortaliza, no sinónimo (tomate tiene otro sentido en México)',
    'S3-704': 'otra hortaliza, no sinónimo', 'S3-706': 'otra hortaliza, no sinónimo',
    'S3-749': 'otra hortaliza, no sinónimo', 'S3-731': 'otra fruta, no sinónimo',
    'S3-714': 'otra fruta, no sinónimo (piña es la forma general)',
    'S3-744': 'campo: lugar para dejar el vehículo (estacionamiento es regional y garaje falla G3)',
    'S3-764': 'campo cercano: mirar frente a curiosear o chismear',
    'S3-765': 'útil de oficina, no sinónimo (grapadora, engrapadora y cosedora son regionales)',
    'S3-766': 'prenda, no sinónimo',
    'S3-711': 'lugar o fiesta de música a un evento de música',
    'S3-408': 'deporte ecuestre a deporte ecuestre; la charrería es más tradición que juego (paso 6)',
    'S3-233': 'verbo de actividad de recreo; el cue es una locución verbal',
    'S3-645': 'juguete a juguete',
    'S3-648': 'objeto de juego a objeto de juego',
    # round 3
    'S3-091': 'postre de fruta a postre de fruta', 'S3-102': 'fruta picada a ensalada de fruta',
    'S3-093': 'otro plato de desayuno, no sinónimo', 'S3-096': 'otro plato de desayuno, no sinónimo',
    'S3-097': 'otro acompañamiento, no sinónimo', 'S3-737': 'otra fruta, no sinónimo',
    'S3-738': 'otra raíz u hortaliza, no sinónimo', 'S3-138': 'nombre propio a nombre común',
    'S3-208': 'director y compositor a cantante (músico mezcla lemas en CORPES)',
    'S3-210': 'director y compositor a cantante (músico mezcla lemas en CORPES)',
    'S3-263': 'lugar de carretera para comer y beber a bar', 'S3-681': 'campo cercano: persona burlona a persona que miente',
    'S3-680': 'ponerse furioso a molestarse', 'S3-281': 'otra comida del día, no sinónimo',
    'S3-412': 'atracción de feria a juego de fiesta', 'S3-634': 'juego de niños a juego de mesa',
    'S3-583': 'juego de niños a juego de mesa', 'S3-433': 'juego de pelota y palo a otro juego de pelota',
    'S3-455': 'siesta a descanso (siesta falla G3)', 'S3-621': 'campo cercano: rasgo atribuido a una persona',
    'S3-768': 'campo cercano: lo que se toma en una pausa (cigarrillo falla G3, tabaco tiene marca de Colombia)',
    'S3-693': 'antojito a comida rápida, no sinónimo', 'S3-694': 'carne seca a carne curada',
    'S3-473': 'corte de carne a carne', 'S3-710': 'corte de carne a carne', 'S3-495': 'plato frío de carne a carne',
    'S3-488': 'plato con huevo a huevos', 'S3-005': 'queso a la parrilla a queso', 'S3-751': 'sabor de helado a sabor de helado',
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
    'fútbol': ('baja', 'global; precedente del núcleo'),
    'ajedrez': ('baja', 'global; precedente del núcleo'),
    'carta': ('baja', 'global; precedente del núcleo'),
    'tienda': ('media', 'en Argentina tienda es sobre todo la de ropa o telas (DAMER, Ar) y G3 da 2,86, cerca del tope'),
    'caramba': ('baja', 'interjección general; frecuencia muy baja en los tres países'),
    'mueble': ('media', 'en Argentina mueble es también el albergue transitorio (DAMER, Ar, Ur); revisar con la revisión nativa'),
    'carrito': ('media', 'en Argentina carrito es también el puesto callejero de comida (DAMER); la acepción usada es el carrito de compras'),
    'usted': ('baja', 'pronombre general; en Colombia muy frecuente (CORPES 232 por millón frente a 101-140)'),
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
for line in open(HERE / 'twin_proposals_round3.txt', encoding='utf-8'):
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
    pos_cue = 'adj.' if head in ADJ else 'verbo' if head in VERB else 'interj.' if head in INTERJ else 'pron.' if head in PRON else 'sust.'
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
    # the cue form used in the frame where step 3 lists variants (G4 counts that form)
    nc, nt = nwords({'S3-233': 'saltar lazo', 'S3-238': 'yax'}.get(cid, cue)), nwords(twin)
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

USED_WORDS = {w for r in rows if r.get('lemas_corpes') for w in (x.split(':')[0].split('+')[0] for x in r['lemas_corpes'].split(',') if x)}
cols = ['id', 'casilla', 'cue', 'origen', 'gemelo', 'estado', 'g1', 'g1_categoria', 'g1_nota', 'g2', 'g2_nota',
        'g3', 'g3_detalle', 'g3_baja_frecuencia', 'g4', 'g4_palabras', 'g5', 'g5_nota', 'g6', 'lemas_corpes',
        'nota_propuesta', 'proposed_by', 'verificado_por', 'fecha']
with open(OUT / f'twin_check_step4_round3_{DATE}.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
with open(OUT / f'corpes_log_step4_round3_{DATE}.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(corpes_rows[0])); w.writeheader(); w.writerows(sorted(corpes_rows, key=lambda r: r['lema']))
with open(OUT / f'twin_source_log_step4_round3_{DATE}.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['palabra', 'fuente', 'url', 'edicion', 'fecha', 'resultado', 'acepciones_con_marca_co_mx_ar'])
    # only the words read for the first time in round 3; older readings stay in the round-1/2 logs
    for word in sorted(set(DLE) & USED_WORDS & ROUND2_WORDS):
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
