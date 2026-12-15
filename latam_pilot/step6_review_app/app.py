"""Local app for the step-6 review (lead researcher). Python 3 standard library only.

Usage:
    python3 app.py [--port 8765] [--datos pairs_paso6.json] [--guardado revisiones_paso6.json]

Opens http://127.0.0.1:8765 in the browser. Every verdict is written at once to
the save file (JSON), so closing the window loses nothing. Export: /exportar.csv
"""
import argparse
import csv
import io
import json
import os
import threading
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPORT_COLS = ["pair_id", "país", "grupo", "tipo de cue", "cue", "gemelo neutro", "pair_hash",
               "veredicto (pasa / devuelto)", "razón (si devuelto)", "notas", "minutos (opcional)",
               "fecha revisión", "hash cambió desde la revisión"]
LOCK = threading.Lock()


class Store:
    def __init__(self, datos, guardado):
        self.pairs = json.loads(Path(datos).read_text(encoding="utf-8"))["pares"]
        self.by_id = {p["pair_id"]: p for p in self.pairs}
        self.path = Path(guardado)
        self.reviews = json.loads(self.path.read_text(encoding="utf-8")) if self.path.exists() else {}
        # Verdicts already typed in the sheet are imported once, never overwriting the app's.
        for p in self.pairs:
            h = p.get("_hoja")
            if h and p["pair_id"] not in self.reviews:
                self.reviews[p["pair_id"]] = {**h, "pair_hash": p["pair_hash"], "fecha": "", "origen": "hoja"}

    def save(self, pid, data):
        if pid not in self.by_id:
            raise KeyError(pid)
        v = data.get("veredicto", "")
        if v not in ("", "pasa", "devuelto"):
            raise ValueError("veredicto debe ser pasa o devuelto")
        rec = {k: str(data.get(k, "")).strip() for k in ("veredicto", "razon", "notas", "minutos")}
        rec["pair_hash"] = self.by_id[pid]["pair_hash"]
        rec["fecha"] = datetime.now().isoformat(timespec="seconds")
        with LOCK:
            if any(rec[k] for k in ("veredicto", "razon", "notas", "minutos")):
                self.reviews[pid] = rec
            else:
                self.reviews.pop(pid, None)
            tmp = self.path.with_suffix(".tmp")
            tmp.write_text(json.dumps(self.reviews, ensure_ascii=False, indent=1), encoding="utf-8")
            os.replace(tmp, self.path)
        return rec

    def csv(self):
        buf = io.StringIO()
        w = csv.writer(buf)
        w.writerow(EXPORT_COLS)
        for p in self.pairs:
            r = self.reviews.get(p["pair_id"], {})
            w.writerow([p["pair_id"], p["país"], p["grupo"], p["tipo de cue"], p["cue"], p["gemelo neutro"],
                        p["pair_hash"], r.get("veredicto", ""), r.get("razon", ""), r.get("notas", ""),
                        r.get("minutos", ""), r.get("fecha", ""),
                        "sí" if r and r.get("pair_hash") != p["pair_hash"] else ""])
        return "﻿" + buf.getvalue()  # BOM so Excel reads the accents


def handler(store):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def send(self, code, body, ctype, extra=None):
            b = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(b)))
            self.send_header("Cache-Control", "no-store")
            for k, v in (extra or {}).items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(b)

        def do_GET(self):
            if self.path in ("/", "/index.html"):
                self.send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
            elif self.path == "/api/datos":
                self.send(200, json.dumps({"pares": store.pairs, "revisiones": store.reviews}, ensure_ascii=False),
                          "application/json; charset=utf-8")
            elif self.path.startswith("/exportar.csv"):
                name = f"veredictos_paso6_{datetime.now():%Y-%m-%d_%H%M}.csv"
                self.send(200, store.csv(), "text/csv; charset=utf-8",
                          {"Content-Disposition": f'attachment; filename="{name}"'})
            else:
                self.send(404, "no encontrado", "text/plain; charset=utf-8")

        def do_POST(self):
            if not self.path.startswith("/api/revision/"):
                return self.send(404, "no encontrado", "text/plain; charset=utf-8")
            pid = self.path.rsplit("/", 1)[1]
            try:
                data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                rec = store.save(pid, data)
                self.send(200, json.dumps(rec, ensure_ascii=False), "application/json; charset=utf-8")
            except (KeyError, ValueError) as e:
                self.send(400, json.dumps({"error": str(e)}, ensure_ascii=False), "application/json; charset=utf-8")
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--datos", default=str(HERE / "pairs_paso6.json"))
    ap.add_argument("--guardado", default=str(HERE / "revisiones_paso6.json"))
    ap.add_argument("--sin-navegador", action="store_true")
    a = ap.parse_args()
    store = Store(a.datos, a.guardado)
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), handler(store))
    url = f"http://127.0.0.1:{a.port}"
    print(f"Revisión del paso 6: {url}  (guardado en {store.path}; Ctrl+C para cerrar)")
    if not a.sin_navegador:
        threading.Timer(0.5, webbrowser.open, [url]).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
