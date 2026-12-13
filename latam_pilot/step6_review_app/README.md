# App de revisión del paso 6

App local para que el investigador líder revise los 399 pares del borrador v4 (paso 6 del plan). Muestra un par por
pantalla con marco, cue, gemelo, prompts (y el prompt de tema en el núcleo), citas y enlaces de fuentes, banderas y
dudas anotadas. Tiene filtros por país, grupo, tipo de cue, bandera y estado, un contador de avance y exportación a CSV
con las columnas de veredicto de la hoja (`veredicto (pasa / devuelto)`, `razón (si devuelto)`, `notas`,
`minutos (opcional)`).

Solo usa Python 3 (biblioteca estándar) y el navegador.

```
python3 app.py
```

Se abre `http://127.0.0.1:8765`. Cada cambio se guarda al momento en `revisiones_paso6.json` (junto a `app.py`), así que
se puede cerrar y seguir otro día. Para terminar, Ctrl+C en la terminal. El botón "Exportar CSV" descarga todos los pares
con su veredicto; la columna `hash cambió desde la revisión` avisa si un par se editó después de revisarlo.

| Archivo | Uso |
| --- | --- |
| `app.py` | Servidor local y guardado. |
| `index.html` | La pantalla de revisión. |
| `pairs_paso6.json` | Los 399 pares con su evidencia, generados de la hoja del paso 6. |
| `build_data.py` | Regenera `pairs_paso6.json` desde la hoja .xlsx (necesita openpyxl). Los veredictos ya escritos en la hoja se traen a la app. |
| `test_app.py` | Prueba en navegador (necesita Playwright). |

La hoja de origen es `hoja_revision_paso6_2026-12-13.xlsx`, generada por
`latam_pilot/dataset_v4/step6_build/build_review_sheet.py`.
