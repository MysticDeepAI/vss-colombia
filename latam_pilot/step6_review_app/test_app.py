"""Smoke test: start app.py on a temp save file, review two pairs in the browser, check the file and the CSV.
Needs Playwright. Usage: python3 test_app.py"""
import csv
import io
import json
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
PORT = 8799
save = Path(tempfile.mkdtemp()) / "rev.json"
srv = subprocess.Popen([sys.executable, str(HERE / "app.py"), "--port", str(PORT), "--guardado", str(save), "--sin-navegador"])
try:
    time.sleep(1)
    with sync_playwright() as pw:
        import os
        exe = os.environ.get("PW_CHROMIUM")
        b = pw.chromium.launch(executable_path=exe) if exe else pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1400, "height": 900})
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(f"http://127.0.0.1:{PORT}")
        pg.wait_for_selector(".tit h2")
        first = pg.inner_text(".tit h2")
        pg.click("button.pasa")
        pg.wait_for_function("document.querySelector('#estado').textContent.startsWith('Guardado')")
        pg.click("#sig")
        second = pg.inner_text(".tit h2")
        pg.click("button.devuelto")
        pg.click("#chips button:nth-child(2)")
        pg.type("#razon", "falta segunda fuente")
        pg.fill("#notas", "nota de prueba")
        time.sleep(1.2)
        pg.select_option("#fPais", "Argentina")
        pg.select_option("#fBandera", "una fuente")
        assert "Argentina" in pg.inner_text(".tit"), "filtro país"
        pg.reload()
        pg.wait_for_selector(".tit h2")
        assert pg.input_value("#fPais") == "Argentina"
        assert not errors, errors
        b.close()
    rev = json.loads(save.read_text(encoding="utf-8"))
    assert rev[first]["veredicto"] == "pasa", rev
    assert rev[second]["veredicto"] == "devuelto" and rev[second]["razon"].startswith("C2: falta"), rev[second]
    assert rev[second]["notas"] == "nota de prueba"
    text = urllib.request.urlopen(f"http://127.0.0.1:{PORT}/exportar.csv").read().decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(text)))
    assert len(rows) == 399, len(rows)
    r2 = next(r for r in rows if r["pair_id"] == second)
    assert r2["veredicto (pasa / devuelto)"] == "devuelto" and r2["notas"] == "nota de prueba"
    print("OK", first, second)
finally:
    srv.terminate()
