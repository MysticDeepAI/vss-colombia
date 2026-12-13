import csv as _csv, io, json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
PAIRS = json.load(open(HERE / 'pairs_app.json', encoding='utf-8'))
URL = (HERE / 'Index.html').as_uri()
KEYNAME = 'revnat:lote1'

# google.script.run simulado; __fail = true simula la red caída
MOCK = """
window.__calls = []; window.__fail = false;
window.google = { script: { run: (function(){
  function mk(ok, ko){ return { withSuccessHandler: function(f){ return mk(f, ko); }, withFailureHandler: function(f){ return mk(ok, f); },
    saveRows: function(j){ window.__calls.push(JSON.parse(j)); setTimeout(function(){ if (window.__fail) ko(new Error('red caída')); else ok({ok:true, added: JSON.parse(j).length}); }, 5); } }; }
  return mk(function(){}, function(){});
})() } };
// Chromium vacía a veces el localStorage de file:// si se recarga justo después de escribir (carrera del navegador de prueba,
// no de la app). Para probar la reanudación de forma determinista, el estado viaja en window.name y se re-siembra.
try { if (window.name && window.name.charAt(0) === '{' && !localStorage.getItem('%s')) localStorage.setItem('%s', window.name); } catch (e) {}
""" % (KEYNAME, KEYNAME)

fails = []
def check(cond, msg):
    print(('OK   ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)

def reload_keep(pg):
    pg.evaluate("window.name = localStorage.getItem(KEY) || window.name")
    pg.reload()

def start(pg, country, alias, age=None, region=''):
    pg.check(f'input[name=country][value="{country}"]'); pg.fill('#rid', alias)
    if age or region:
        pg.click('summary')
        if age: pg.select_option('#rage', age)
        if region: pg.fill('#rregion', region)
    pg.click('#go')

def card(pg, mine, pick, nat1, nat2, comment='', shot=None):
    """Responde un ejemplo completo y devuelve el par."""
    body = pg.inner_text('#app')
    check('¿En qué país se usa esta expresión?' in body, 'paso ciego visible')
    expr = pg.inner_text('.expr')
    p = next(x for x in mine if x['cue_es'] == expr)
    check(p['neutral_es'] not in body and p['cue'][:25] not in body, f"{p['id']}: el paso ciego solo muestra la expresión")
    if shot: pg.screenshot(path=str(HERE / shot[0]))
    pg.click('#next'); check('Falta elegir' in pg.inner_text('#err'), 'ciego exige elegir')
    pg.check(f'input[name=pick][value="{pick}"]'); pg.click('#next')
    check('Primera frase' in pg.inner_text('#app') and pg.locator('mark').count() == 1, 'primera frase con una parte resaltada')
    check(pg.locator('#back').count() == 0, 'sin Atrás hacia el paso ciego')
    if shot: pg.screenshot(path=str(HERE / shot[1]))
    pg.click('#next'); check('Falta elegir' in pg.inner_text('#err'), 'frase 1 exige elegir')
    pg.check(f'input[name=nat][value={nat1}]'); pg.click('#next')
    check('Segunda frase' in pg.inner_text('#app'), 'segunda frase')
    check(pg.locator('#back').count() == 1, 'Atrás disponible en la segunda frase')
    pg.click('#back'); check('Primera frase' in pg.inner_text('#app') and pg.is_checked(f'input[name=nat][value={nat1}]'), 'Atrás vuelve a la primera y conserva la respuesta')
    pg.click('#next')
    pg.check(f'input[name=nat][value={nat2}]'); pg.click('#next')
    check('¿Algo más que comentar?' in pg.inner_text('#app'), 'pantalla de comentario')
    if comment: pg.fill('#comment', comment)
    if shot: pg.screenshot(path=str(HERE / shot[2]))
    pg.click('#next')
    return p

def run_country(b, country, alias, shots=False):
    mine = [p for p in PAIRS if p['country'] == country]
    ctx = b.new_context(viewport={'width': 390, 'height': 800}, is_mobile=True); ctx.add_init_script(MOCK)
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
    pg.goto(URL)
    check(pg.locator('input[name=country]').count() == 3, f'{country}: la bienvenida ofrece los 3 países')
    check(pg.locator('details[open]').count() == 0, 'datos opcionales plegados')
    if shots: pg.screenshot(path=str(HERE / 'shot_1_welcome.png'))
    pg.click('#go'); check('país' in pg.inner_text('#err'), 'pide país')
    pg.check(f'input[name=country][value="{country}"]'); pg.click('#go'); check('apodo' in pg.inner_text('#err'), 'pide apodo')
    start(pg, country, alias, age='50 a 64', region='Ciudad de prueba')
    order = pg.evaluate('S.order')
    check(sorted(order) == sorted(p['id'] for p in mine), f'{country}: solo se ofrecen sus {len(mine)} pares ({order})')
    check('Ejemplo 1 de %d' % len(mine) in pg.inner_text('#app'), 'progreso correcto')
    # tamaño de letra
    pg.click('#size'); check(pg.evaluate("getComputedStyle(document.documentElement).fontSize") == '25px' and pg.evaluate('S.big'), 'letra grande funciona')
    pg.click('#size'); check(pg.evaluate("getComputedStyle(document.documentElement).fontSize") == '20px', 'y vuelve a normal')

    seen = []
    first = card(pg, mine, country, 'natural', 'rara', comment='=1+1 "comillas", coma', shot=('shot_2_blind.png', 'shot_3_phrase.png', 'shot_4_comment.png') if shots else None)
    seen.append(first)
    check(pg.evaluate('S.rows.length') == 1, 'una fila tras el primer ejemplo')
    # recargar a mitad: reanuda sin repetir
    reload_keep(pg)
    check(pg.inner_text('#go') == 'Continuar', 'tras recargar ofrece Continuar')
    pg.check(f'input[name=country][value="{country}"]'); pg.fill('#rid', alias); pg.click('#go')
    check(pg.inner_text('.expr') != first['cue_es'], 'tras recargar no repite el ejemplo ya respondido')
    check(pg.evaluate('S.order') == order, 'mismo orden tras recargar')
    reload_keep(pg); other = 'Argentina' if country != 'Argentina' else 'México'
    pg.check(f'input[name=country][value="{other}"]'); pg.fill('#rid', alias); pg.click('#go')
    check('ya tiene respuestas' in pg.inner_text('#err'), 'cambiar de país con respuestas previas se rechaza')
    pg.check(f'input[name=country][value="{country}"]'); pg.fill('#rid', 'otro-apodo'); pg.click('#go')
    check('ya tiene respuestas' in pg.inner_text('#err'), 'cambiar de apodo con respuestas previas se rechaza')
    pg.fill('#rid', alias); pg.click('#go')

    # el segundo ejemplo se responde con la red caída; el resto con red
    pg.evaluate('window.__fail = true')
    seen.append(card(pg, mine, 'varios', 'no', 'natural'))
    pg.wait_for_timeout(120)
    check(pg.evaluate('pending().length') >= 1 and 'sin enviar' in pg.inner_text('#status'), 'con la red caída la barra avisa de lo pendiente')
    pg.evaluate('window.__fail = false')
    k = 2
    while len(seen) < len(mine):
        seen.append(card(pg, mine, 'no_conoce' if k % 3 == 0 else 'otro', 'rara', 'rara')); k += 1
    pg.wait_for_timeout(250)
    check('Muchas gracias' in pg.inner_text('#app'), 'pantalla final')
    check(pg.evaluate('pending().length') == 0, 'al volver la red se enviaron todas las pendientes')
    check('Todas las respuestas quedaron guardadas' in pg.inner_text('#app'), 'mensaje final de todo guardado')
    if shots: pg.screenshot(path=str(HERE / 'shot_5_end.png'))

    rows = pg.evaluate('S.rows'); cols = pg.evaluate('COLS')
    check(len(rows) == len(mine) and len({r['pair_id'] for r in rows}) == len(mine), f'{len(mine)} filas, una por par')
    check(all(set(r.keys()) == set(cols) for r in rows), 'cada fila tiene exactamente las columnas esperadas')
    check(all(r['pair_country'] == country and r['reviewer_country'] == country for r in rows), 'país del par y del revisor correctos')
    check(all(r['reviewer_age_range'] == '50 a 64' and r['reviewer_region'] == 'Ciudad de prueba' for r in rows), 'edad y ciudad opcionales guardadas')
    check(len({r['response_id'] for r in rows}) == len(rows), 'response_id únicos')
    r0 = next(r for r in rows if r['pair_id'] == first['id'])
    check(r0['q2_cue_natural'] == ('natural' if r0['shown_first'] == 'cue' else 'rara') and r0['q2_neutral_natural'] == ('rara' if r0['shown_first'] == 'cue' else 'natural'),
          'la naturalidad se asigna a la frase correcta (cue/neutra) según el orden mostrado')
    check(r0['q1_country_pick'] == country, 'respuesta del paso ciego guardada')
    check(all(r['pair_hash'] == next(p for p in PAIRS if p['id'] == r['pair_id'])['hash'] for r in rows), 'pair_hash coincide')
    sent = [r['response_id'] for c in pg.evaluate('window.__calls') for r in c]
    check(set(sent) <= {r['response_id'] for r in rows}, 'el servidor simulado solo recibió filas válidas')
    parsed = list(_csv.DictReader(io.StringIO(pg.evaluate('csvText()'))))
    check(len(parsed) == len(mine) and any(r['comment'] == '=1+1 "comillas", coma' for r in parsed), 'CSV de respaldo se lee de vuelta con comillas y comas intactas')
    check(not errs, f'sin errores de consola: {errs}')
    ctx.close()

with sync_playwright() as pw:
    b = pw.chromium.launch()
    run_country(b, 'México', 'rosa-mx', shots=True)
    run_country(b, 'Argentina', 'tomi-ar')
    run_country(b, 'Colombia', 'carlos-co')
    # sin red desde el principio: el botón de respaldo aparece y devuelve el CSV
    ctx = b.new_context(viewport={'width': 390, 'height': 800}); pg = ctx.new_page(); pg.goto(URL)   # sin MOCK: no hay destino
    mine = [p for p in PAIRS if p['country'] == 'Argentina']
    start(pg, 'Argentina', 'sin-red')
    for _ in mine: card(pg, mine, 'Argentina', 'natural', 'natural')
    pg.wait_for_timeout(200)
    check('Falta enviar 5 respuestas' in pg.inner_text('#app'), 'sin destino: el final avisa que faltan enviar y no dice que todo quedó guardado')
    pg.click('#dl'); check(pg.locator('#csvbox:not(.hide) textarea').count() == 1 and pg.input_value('#csvbox textarea').count('\n') == 5, 'sin destino: el respaldo muestra el CSV con las 5 filas')
    pg.screenshot(path=str(HERE / 'shot_6_nosend.png'))
    ctx.close(); b.close()

print('\nRESULTADO:', 'TODO OK' if not fails else f'{len(fails)} fallos: {fails}')
sys.exit(1 if fails else 0)
