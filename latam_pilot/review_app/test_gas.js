// Prueba de la lógica de Code.gs con una hoja simulada (no prueba el despliegue real en Google).
const fs = require('fs'), vm = require('vm'), assert = require('assert');
const code = fs.readFileSync(__dirname + '/Code.gs', 'utf8');

function makeEnv() {
  const grid = [];                       // filas de la hoja
  let fmt = null, frozen = 0, locks = 0, unlocks = 0, created = 0;
  const sheet = {
    getLastRow: () => grid.length, getMaxRows: () => 1000,
    getRange: (r, c, nr, nc) => ({
      getValues: () => grid.slice(r - 1, r - 1 + nr).map(row => row.slice(c - 1, c - 1 + nc)),
      setValues: vals => vals.forEach((v, i) => { grid[r - 1 + i] = v.slice(); }),
      setNumberFormat: f => { fmt = f; }
    }),
    appendRow: row => grid.push(row.slice()), setFrozenRows: n => { frozen = n; }
  };
  const ctx = {
    SpreadsheetApp: { getActiveSpreadsheet: () => ({ getSheetByName: () => (created ? sheet : null), insertSheet: () => { created = 1; return sheet; } }) },
    LockService: { getScriptLock: () => ({ waitLock: () => locks++, releaseLock: () => unlocks++ }) },
    ContentService: { createTextOutput: s => ({ text: s, setMimeType() { return this; } }), MimeType: { JSON: 'json' } },
    HtmlService: { createHtmlOutputFromFile: n => { const o = { file: n, meta: {} }; o.setTitle = t => (o.title = t, o); o.addMetaTag = (k, v) => (o.meta[k] = v, o); o.setXFrameOptionsMode = m => (o.xfo = m, o); return o; }, XFrameOptionsMode: { ALLOWALL: 'ALLOWALL' } },
    JSON, String, Array
  };
  vm.createContext(ctx); vm.runInContext(code + '\n;this.__x={COLS,saveRows,doPost,doGet};', ctx);
  return { ctx, grid, info: () => ({ fmt, frozen, locks, unlocks }) };
}

const { ctx, grid, info } = makeEnv();
const { COLS, saveRows, doPost, doGet } = ctx.__x;
const mk = (id, extra) => Object.assign(Object.fromEntries(COLS.map(c => [c, ''])), { response_id: id, pair_id: 'MX01', comment: '=HYPERLINK("x")' }, extra);

let r = saveRows(JSON.stringify([mk('a'), mk('b')]));
assert.deepStrictEqual(JSON.parse(JSON.stringify(r)), { ok: true, added: 2, duplicates: 0 });
assert.strictEqual(grid.length, 3, 'encabezado + 2 filas');
assert.deepStrictEqual(Array.from(grid[0]), Array.from(COLS), 'encabezado = COLS');
r = saveRows(JSON.stringify([mk('b'), mk('c')]));
assert.deepStrictEqual(JSON.parse(JSON.stringify(r)), { ok: true, added: 1, duplicates: 1 }, 'reintento no duplica');
assert.strictEqual(grid.length, 4);
assert.strictEqual(grid[3][0], 'c');
assert.strictEqual(grid[1][COLS.indexOf('comment')], '=HYPERLINK("x")', 'texto con = se guarda literal (la hoja va en formato texto)');
assert.strictEqual(info().fmt, '@', 'formato texto aplicado');
assert.strictEqual(info().locks, info().unlocks, 'cada candado se libera');
assert.deepStrictEqual(JSON.parse(JSON.stringify(saveRows('[]'))), { ok: true, added: 0, duplicates: 0 });
assert.deepStrictEqual(JSON.parse(JSON.stringify(saveRows(JSON.stringify([{ pair_id: 'x' }])))), { ok: true, added: 0, duplicates: 0 }, 'sin response_id se ignora');
// doPost
const out = doPost({ postData: { contents: JSON.stringify({ rows: [mk('d')] }) } });
assert.strictEqual(JSON.parse(out.text).added, 1);
assert.strictEqual(JSON.parse(doPost({ postData: { contents: 'no es json' } }).text).ok, false, 'doPost devuelve ok:false ante basura');
// doGet
const page = doGet();
assert.strictEqual(page.file, 'Index'); assert.strictEqual(page.meta.viewport, 'width=device-width, initial-scale=1');
console.log('Code.gs: todo OK. Filas finales (con encabezado):', grid.length);
