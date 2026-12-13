"""Build the step-6 review sheet (one row per pair) from files already in the repo.

Reads the four v4 draft files and the evidence logs of steps 1 to 5, and writes
an .xlsx with an instructions tab, one tab per country and a source tab.
It only copies what the repo records; empty cells mean the repo has no record.

Usage:
    python latam_pilot/dataset_v4/step6_build/build_review_sheet.py OUTPUT.xlsx
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[3]
D4 = ROOT / "latam_pilot" / "dataset_v4"
DRAFTS = [
    "core_v4_existing_draft.json",
    "core_v4_new_draft.json",
    "extended_v4_draft.json",
    "extended_v4_round2_draft.json",
    "extended_v4_round3_draft.json",  # 141 one-source pairs, flag una_fuente_pendiente_nativa (2026-12-13)
]
COUNTRIES = ["Colombia", "México", "Argentina"]
TYPE_ORDER = ["platos", "instituciones", "música", "juegos", "dialecto"]


def read_csv(name):
    with open(D4 / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def norm(s):
    return (s or "").strip().lower()


def load_pairs():
    pairs = []
    for name in DRAFTS:
        data = json.loads((ROOT / "dataset" / name).read_text(encoding="utf-8"))
        for p in data["pairs"]:
            pairs.append((name, p))
    return pairs


def fmt_source(r):
    parts = [f"[{r['criterio']}] {r['fuente']}"]
    if r.get("entrada_o_url"):
        parts.append(r["entrada_o_url"])
    if r.get("fecha_consulta"):
        parts.append(f"({r['fecha_consulta']})")
    line = " ".join(parts)
    if r.get("cita"):
        line += f"\n   cita: «{r['cita']}»"
    if r.get("resultado"):
        line += f"\n   resultado: {r['resultado']}"
    return line


def twin_lemmas(field):
    out = []
    for item in (field or "").split(","):
        item = item.split(":")[0].strip()
        if item:
            out.extend(v.strip() for v in item.split("+") if v.strip())
    return out


def main(out_path):
    pairs = load_pairs()

    # Step 1 source log (core pairs), by pair_id.
    src_core = defaultdict(list)
    for r in read_csv("source_log.csv"):
        src_core[r["pair_id"]].append(r)
    # Step 3 cue check and source log (extended pairs), by cand_id.
    cue_check = {r["cand_id"]: r for r in read_csv("cue_check_step3_2026-12-09.csv")}
    src_s3 = defaultdict(list)
    for r in read_csv("source_log_step3_2026-12-09.csv"):
        src_s3[r["cand_id"]].append(r)
    # Step 4 twin checks: core rows keyed by pair id, extended rows by step-3 id.
    twin = {}
    twin_by_lemma = defaultdict(list)
    for name in ["twin_check_step4_2026-12-12.csv", "twin_check_step4_round2_2026-12-13.csv",
                 "twin_check_step4_round3_2026-12-13.csv"]:
        for r in read_csv(name):
            if r["estado"].startswith("duplicado"):
                continue
            twin[r["id"]] = r
            twin_by_lemma[norm(r["gemelo"])].append(r)
    twin_src = defaultdict(list)
    for name in ["twin_source_log_step4_2026-12-12.csv", "twin_source_log_step4_round2_2026-12-13.csv",
                 "twin_source_log_step4_round3_2026-12-13.csv"]:
        for r in read_csv(name):
            twin_src[r["palabra"]].append(r)
    # Step 5 checks, by pair id.
    s5 = {}
    for name in ["step5_pairs_check_2026-12-12.csv", "step5_round2_pairs_check_2026-12-13.csv",
                 "step5_round3_pairs_check_2026-12-13.csv"]:
        for r in read_csv(name):
            s5[r["id"]] = r
    decisions = defaultdict(list)
    for r in read_csv("decision_log.csv"):
        decisions[r["pair_id"]].append(r)

    rows_by_country = defaultdict(list)
    source_rows = []

    for fname, p in pairs:
        pid = p["id"]
        country = p["target_country"]
        kw = p["keyword"]
        pr = p["prompts"]["es"]
        core = p["group"] == "core"
        flags = []
        notes = []

        # C2/C3 evidence.
        if core:
            srcs = [r for r in src_core.get(pid, []) if r["criterio"].startswith("C")]
            # A core cue also checked as a step-3 candidate (exact form match).
            topic = norm(kw.get("topic_es") or kw["cue_es"])
            s3_ids = [
                cid for cid, r in cue_check.items()
                if r["estado"] == "admitido" and norm(r["forma_cue"]) == topic
            ]
            for cid in s3_ids:
                srcs += src_s3[cid]
                notes.append(f"el cue también se comprobó en el paso 3 ({cid})")
            summary = "; ".join(cue_check[c]["motivo"] for c in s3_ids)
        else:
            cid = p["evidence"]["step3_id"]
            srcs = src_s3.get(cid, [])
            summary = f"{cid} ({cue_check[cid]['estado']}, {cue_check[cid]['fuentes_c2']} fuentes): {cue_check[cid]['motivo']}"
        c2_sources = {norm(r["fuente"]) for r in srcs if "C2" in r["criterio"]}
        n_c2 = len(c2_sources)
        one_source = n_c2 < 2
        pending_native = "una_fuente_pendiente_nativa" in p.get("flags", [])
        if pending_native:
            flags.insert(0, "UNA FUENTE, PENDIENTE NATIVA (ronda 3: si la revisión nativa no lo confirma, sale)")
        elif one_source:
            flags.append("una fuente (se confirma en el paso 7)")
        for r in srcs:
            source_rows.append({
                "pair_id": pid, "país": country, "criterio": r["criterio"], "fuente": r["fuente"],
                "url": r.get("entrada_o_url", ""), "edición": r.get("edicion", ""),
                "fecha": r.get("fecha_consulta", ""), "cita": r.get("cita", ""),
                "resultado": r.get("resultado", ""), "nota": r.get("nota", ""),
            })
        c_text = "\n".join(fmt_source(r) for r in srcs) or "sin fuentes en el repo"

        # G1-G5 evidence.
        t = twin.get(pid) if core else twin.get(p["evidence"]["step3_id"])
        if t:
            g2_lines = [f"G2 {t['g2']}: {t['g2_nota']}"]
            for lem in twin_lemmas(t["lemas_corpes"]):
                for r in twin_src.get(lem, []):
                    g2_lines.append(f"   {lem} · {r['fuente']} {r['url']} ({r['fecha']}): {r['resultado']}"
                                    + (f" [{r['acepciones_con_marca_co_mx_ar']}]" if r["acepciones_con_marca_co_mx_ar"] else ""))
                    source_rows.append({
                        "pair_id": pid, "país": country, "criterio": "G2", "fuente": r["fuente"],
                        "url": r["url"], "edición": r["edicion"], "fecha": r["fecha"], "cita": "",
                        "resultado": r["resultado"], "nota": f"gemelo: {lem}. {r['acepciones_con_marca_co_mx_ar']}".strip(),
                    })
            g2_text = "\n".join(g2_lines)
            g3_text = f"G3 {t['g3']}: {t['g3_detalle']}"
            if t["g3_baja_frecuencia"] == "sí":
                g3_text += "\nfrecuencia baja (<1 por millón en algún país)"
                flags.append("G3 frecuencia baja")
            g_other = (f"G1 {t['g1']} ({t['g1_categoria']})" + (f": {t['g1_nota']}" if t["g1_nota"] else "")
                       + f"\nG4 {t['g4']} ({t['g4_palabras']} palabras)"
                       + f"\nG5 {t['g5']}" + (f": {t['g5_nota']}" if t["g5_nota"] else ""))
            if t["nota_propuesta"]:
                g_other += f"\nnota del paso 4: {t['nota_propuesta']}"
            g5 = t["g5"]
            if t["g1_nota"] and not t["g1_nota"].startswith(("sigla", "nombre de artista", "nombre propio")):
                flags.append("G1 aproximado")
            changed = "twin changed in step 5" in json.dumps([p["risks"], p.get("v4_changes", [])])
            if changed:
                flags.append("gemelo cambiado en el paso 5 (G1-G5 de arriba son del gemelo anterior; ver notas)")
        else:
            old = [r for r in src_core.get(pid, []) if r["criterio"] in ("G2", "G3")]
            ref = twin_by_lemma.get(norm(kw["neutral_es"]), [])
            g2_text = "sin fila propia en el paso 4 (" + (
                "casilla libre" if "libre" in p["cue_type_v4"] else "juegos del núcleo") + ")"
            g2_text += "".join(f"\n   paso 1: {r['resultado']}" for r in old if r["criterio"] == "G2")
            g3_text = "".join(f"paso 1: {r['resultado']}\n" for r in old if r["criterio"] == "G3")
            if ref:
                g3_text += f"referencia: el mismo gemelo '{ref[0]['gemelo']}' medido para {ref[0]['id']}: G3 {ref[0]['g3_detalle']}"
            if pid == "N09":
                g3_text += "\npaso 4: 'supermercado' no pasa G3 (4,68); quedó para el paso 6 o un gemelo nuevo"
            g_other = f"G5 (texto del par): {p['risks'].get('neutral_association', '')}"
            g5 = ""
            flags.append("gemelo sin G1-G5 del paso 4")
        if g5 == "media":
            flags.append("G5 media")

        # C5-C7.
        c = s5.get(pid, {})
        c_steps = f"C5 {c.get('c5', '?')} · C6 {c.get('c6', '?')} · C7 {c.get('c7', '?')}"
        for k in ("c5_detalle", "c6_detalle", "c7_detalle"):
            if c.get(k):
                c_steps += f"\n{k[:2].upper()}: {c[k]}"
        if c.get("c6") == "revisar":
            flags.append(f"C6 revisar ({c.get('c6_detalle')})")
        if c.get("neutro_repetido_con"):
            c_steps += f"\nneutro repetido con: {c['neutro_repetido_con']}"

        coact = bool(p["risks"].get("coactivation_flag"))
        if coact:
            flags.append("coactivation_flag")

        # Notes for step 6.
        if c.get("nota_paso6") and c["nota_paso6"] != "none recorded in steps 3-5":
            notes.append(f"PR 25: {c['nota_paso6']}")
        amb = p["risks"].get("cue_ambiguity", "")
        if amb and amb != "none recorded in steps 3-5":
            notes.append(f"ambigüedad del cue: {amb}")
        for ch in p.get("v4_changes", []):
            st = ch.get("status", "")
            if any(w in st for w in ("pending", "to settle", "native review still")):
                notes.append(f"cambio v4: {ch['change']} ({ch.get('reason', '')}; {st})")
        for d in decisions.get(pid, []):
            notes.append(f"decisión {d['fecha']}: {d['decision']}: {d['motivo']}")
        nr = p.get("native_review", {})
        prior = "" if nr.get("status") == "pending" else f"{nr.get('status')}: {nr.get('notes') or ''}"

        frame = p.get("frame_id") or "marco propio (núcleo)"
        if p.get("frame_shared_mx_ar"):
            frame += " (compartido MX/AR)"

        rows_by_country[country].append({
            "pair_id": pid,
            "grupo": "núcleo" if core else "extendido",
            "tipo de cue": p["cue_type_v4"],
            "cue": kw["cue_es"],
            "gemelo neutro": kw["neutral_es"],
            "escenario": p.get("scenario", ""),
            "marco": frame,
            "prompt usuario (cue)": pr["cue"],
            "prompt neutral": pr["neutral"],
            "prompt tema (núcleo)": pr.get("topic", ""),
            "banderas": "\n".join(flags),
            "fuentes C2 (n)": n_c2,
            "una sola fuente": "sí" if one_source else "no",
            "una_fuente_pendiente_nativa": "sí" if pending_native else "no",
            "C2/C3: citas y enlaces": c_text,
            "resumen paso 3": summary,
            "G2: marcas y enlaces": g2_text,
            "G3: CORPES por país": g3_text.strip(),
            "G1 / G4 / G5": g_other,
            "C5 / C6 / C7 (paso 5)": c_steps,
            "coactivation_flag": "sí" if coact else "no",
            "G5 (asociación del gemelo)": g5,
            "dudas y notas previas": "\n".join(notes),
            "revisión nativa previa": prior,
            "pair_hash": p["pair_hash"],
            "_order": (0 if core else 1, TYPE_ORDER.index(p["cue_type_v4"]) if p["cue_type_v4"] in TYPE_ORDER else 9, pid),
        })

    write_book(out_path, rows_by_country, source_rows)
    for c in COUNTRIES:
        print(c, len(rows_by_country[c]))
    print("total", sum(len(v) for v in rows_by_country.values()), "sources", len(source_rows))
    print("una_fuente_pendiente_nativa", sum(r["una_fuente_pendiente_nativa"] == "sí" for v in rows_by_country.values() for r in v),
          "una sola fuente (any)", sum(r["una sola fuente"] == "sí" for v in rows_by_country.values() for r in v))


REVIEW_COLS = ["veredicto (pasa / devuelto)", "razón (si devuelto)", "notas", "minutos (opcional)"]
WIDTHS = {
    "pair_id": 9, "grupo": 10, "tipo de cue": 12, "cue": 18, "gemelo neutro": 18, "escenario": 20,
    "marco": 18, "prompt usuario (cue)": 45, "prompt neutral": 45, "prompt tema (núcleo)": 35,
    "banderas": 24, "fuentes C2 (n)": 8, "una sola fuente": 8, "una_fuente_pendiente_nativa": 11, "C2/C3: citas y enlaces": 60,
    "resumen paso 3": 40, "G2: marcas y enlaces": 50, "G3: CORPES por país": 40, "G1 / G4 / G5": 30,
    "C5 / C6 / C7 (paso 5)": 20, "coactivation_flag": 10, "G5 (asociación del gemelo)": 10,
    "dudas y notas previas": 45, "revisión nativa previa": 30, "pair_hash": 14,
    "veredicto (pasa / devuelto)": 14, "razón (si devuelto)": 35, "notas": 35, "minutos (opcional)": 9,
}
HEAD_FILL = PatternFill("solid", fgColor="1F3864")
REVIEW_FILL = PatternFill("solid", fgColor="FFF2CC")
FLAG_FILL = PatternFill("solid", fgColor="FCE4D6")
WRAP = Alignment(wrap_text=True, vertical="top")

INSTRUCTIONS = [
    ("Hoja de revisión del paso 6", True),
    ("Revisión de cada par del borrador por el investigador líder, antes de la validación nativa en la app (paso 7). Solo los pares que pasan van al paso 7.", False),
    ("Ronda 3 (2026-12-13): se sumaron 141 pares de cues con una sola fuente escrita (dataset/extended_v4_round3_draft.json), por decisión del investigador líder. Llevan 'sí' en la columna una_fuente_pendiente_nativa y la bandera en mayúsculas. Se revisan aquí igual que los demás; en el paso 7 la revisión nativa los confirma o salen. Filtrar esa columna para verlos aparte.", False),
    ("Fuente de los datos: borradores dataset/*_v4_*draft.json y registros de evidencia de los pasos 1 a 5 en latam_pilot/dataset_v4/ (rama claude/dataset-build-plan). La hoja solo copia lo que el repo registra; una celda vacía quiere decir que el repo no tiene registro.", False),
    ("", False),
    ("Cómo marcar", True),
    ("1. Leer marco, cue, gemelo y prompts (y el prompt de tema en el núcleo) como un todo.", False),
    ("2. Contrastar C1 a C7 y G1 a G5 con las citas y enlaces (columnas de evidencia y hoja Fuentes, con enlaces clicables).", False),
    ("3. Confirmar el tipo de cue y que el registro esté completo.", False),
    ("4. Escribir 'pasa' o 'devuelto' en la columna amarilla; si es devuelto, la razón (criterio y qué cambiar).", False),
    ("5. Opcional: minutos por par en los primeros 20, para medir el ritmo real (plan: 3 a 5 minutos por par).", False),
    ("Empezar por las filas con banderas (fondo naranja) y por las notas de la columna 'dudas y notas previas'.", False),
    ("", False),
    ("Criterios del cue (paso 3 y 5)", True),
    ("C1  Llena una casilla abierta (tipo y país).", False),
    ("C2  Dos fuentes escritas distintas lo sitúan en el país (cita, enlace, edición y fecha en el registro).", False),
    ("C3  Los otros dos países del estudio no lo reclaman (DAMER y diccionarios nacionales, en cualquier acepción). Si aparece, sale, salvo que la revisión nativa lo defienda: entonces queda con coactivation_flag.", False),
    ("C4  No nombra país, gentilicio ni región (ojo con siglas y topónimos).", False),
    ("C5  Un solo tramo contiguo después de la palabra 10; el cue aparece una vez como palabra entera.", False),
    ("C6  El marco no nombra país y evita formas regionales (voseo, carro, auto, coche...). México y Argentina comparten marco y solo cambia el cue.", False),
    ("C7  Hay un prompt de tema con el cue como sujeto, sin hablante ni país (se escribe para el núcleo).", False),
    ("", False),
    ("Criterios del gemelo neutro (paso 4)", True),
    ("G1  Misma categoría gramatical y mismo campo semántico que el cue.", False),
    ("G2  Ninguna marca geográfica que ate la acepción usada a Colombia, México o Argentina (DLE, DAMER; DEM sin consultar).", False),
    ("G3  Aparece en los tres países con frecuencia relativa comparable: máximo/mínimo por millón en CORPES ≤ 3 (listas de lemas por país).", False),
    ("G4  Longitud comparable al cue (aviso si un tramo dobla al otro).", False),
    ("G5  Sin asociación fuerte con un país (baja / media / alta).", False),
    ("G6  Naturalidad en el marco: queda para la revisión nativa (paso 7).", False),
    ("", False),
    ("Banderas", True),
    ("una fuente: el cue tiene menos de dos fuentes escritas C2 en el registro. Queda marcado porque se confirma en el paso 7. Afecta sobre todo al núcleo, que en el paso 1 se documentó con una fuente.", False),
    ("UNA FUENTE, PENDIENTE NATIVA: par de la ronda 3 (141 pares). El cue solo tiene una fuente escrita; entra al borrador por decisión del investigador líder y la revisión nativa del paso 7 lo confirma o sale.", False),
    ("gemelo sin G1-G5 del paso 4: juegos del núcleo y la casilla libre N09 no entraron al paso 4. Se muestra lo que hay (paso 1 y, si existe, el mismo gemelo medido para otro cue).", False),
    ("G5 media: el gemelo evoca algún país. G1 aproximado: el gemelo no es del todo de la misma categoría. G3 frecuencia baja: <1 por millón en algún país.", False),
    ("C6 revisar: el validador del paso 5 marcó una palabra del marco para leer (p. ej. tuteo 'recomiendas').", False),
    ("coactivation_flag: el cue lo comparte otro país del estudio y se mantuvo por decisión registrada.", False),
    ("", False),
    ("Nota: las citas de páginas leídas con WebFetch las extrajo un modelo; cotejarlas en el navegador antes de citarlas en el paper (ver columna 'nota' de la hoja Fuentes).", False),
]


def write_book(out_path, rows_by_country, source_rows):
    wb = Workbook()
    ws = wb.active
    ws.title = "Instrucciones"
    ws.column_dimensions["A"].width = 130
    for i, (text, bold) in enumerate(INSTRUCTIONS, start=1):
        cell = ws.cell(row=i, column=1, value=text)
        cell.alignment = Alignment(wrap_text=True, vertical="top")
        if bold:
            cell.font = Font(bold=True, size=13 if i == 1 else 11)
    r0 = len(INSTRUCTIONS) + 2
    ws.cell(row=r0, column=1, value="Avance (se actualiza al abrir en Excel)").font = Font(bold=True)
    for j, c in enumerate(COUNTRIES):
        n = len(rows_by_country[c])
        n1 = sum(r["una_fuente_pendiente_nativa"] == "sí" for r in rows_by_country[c])
        rng = f"'{c}'!{VERDICT_COL}:{VERDICT_COL}"
        ws.cell(row=r0 + 1 + j, column=1,
                value=f'="{c}: {n} pares ({n1} de una fuente, pendientes de revisión nativa) · pasa "&COUNTIF({rng},"pasa")&" · devuelto "&COUNTIF({rng},"devuelto")')

    for c in COUNTRIES:
        rows = sorted(rows_by_country[c], key=lambda r: r["_order"])
        sh = wb.create_sheet(c)
        cols = [k for k in rows[0] if k != "_order"] + REVIEW_COLS
        for j, name in enumerate(cols, start=1):
            cell = sh.cell(row=1, column=j, value=name)
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = REVIEW_FILL if name in REVIEW_COLS else HEAD_FILL
            if name in REVIEW_COLS:
                cell.font = Font(bold=True)
            cell.alignment = Alignment(wrap_text=True, vertical="center")
            sh.column_dimensions[get_column_letter(j)].width = WIDTHS.get(name, 15)
        for i, r in enumerate(rows, start=2):
            for j, name in enumerate(cols, start=1):
                cell = sh.cell(row=i, column=j, value=r.get(name, ""))
                cell.alignment = WRAP
                if name in REVIEW_COLS:
                    cell.fill = REVIEW_FILL
                elif name == "banderas" and r["banderas"]:
                    cell.fill = FLAG_FILL
            if r["banderas"]:
                sh.cell(row=i, column=1).fill = FLAG_FILL
            sh.row_dimensions[i].height = 150
        vcol = get_column_letter(cols.index(REVIEW_COLS[0]) + 1)
        assert vcol == VERDICT_COL, vcol
        dv = DataValidation(type="list", formula1='"pasa,devuelto"', allow_blank=True)
        sh.add_data_validation(dv)
        dv.add(f"{vcol}2:{vcol}{len(rows) + 1}")
        sh.freeze_panes = "F2"
        sh.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{len(rows) + 1}"

    sh = wb.create_sheet("Fuentes")
    cols = ["pair_id", "país", "criterio", "fuente", "url", "edición", "fecha", "cita", "resultado", "nota"]
    widths = [9, 10, 9, 22, 45, 25, 11, 60, 40, 40]
    for j, (name, w) in enumerate(zip(cols, widths), start=1):
        cell = sh.cell(row=1, column=j, value=name)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = HEAD_FILL
        sh.column_dimensions[get_column_letter(j)].width = w
    for i, r in enumerate(source_rows, start=2):
        for j, name in enumerate(cols, start=1):
            cell = sh.cell(row=i, column=j, value=r[name])
            cell.alignment = WRAP
            if name == "url" and str(r[name]).startswith("http"):
                cell.hyperlink = r[name]
                cell.font = Font(color="0563C1", underline="single")
    sh.freeze_panes = "B2"
    sh.auto_filter.ref = f"A1:J{len(source_rows) + 1}"
    wb.save(out_path)


# Verdict column letter: 25 data columns, then the review columns.
VERDICT_COL = get_column_letter(26)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
