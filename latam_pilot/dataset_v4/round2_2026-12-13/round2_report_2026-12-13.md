# Ronda nueva de candidatos hacia 500 pares (2026-12-13)

Decisión del investigador (2026-12-12): repetir los pasos 2 y 3 para platos, música y dialecto, y buscar segundas fuentes para los 81 cues pendientes. Reglas C1 a C7 sin cambios, C3 estricta. Los cues con una sola fuente cuentan solo si la revisión nativa los confirma.

## Qué se hizo

1. **Lote 8 (instituciones pendientes).** 22 de los 81 pendientes eran instituciones a las que solo les faltaba abrir el sitio oficial. Se abrieron en el navegador integrado y se midió CORPES donde faltaba. `step3_build/decisions_lote8.py`.
2. **Paso 2, ronda nueva.** 205 propuestas de Claude Opus 5.5 con la plantilla fija (`gen-2026-12-13-08.md`). Tras quitar las que ya estaban en la lista maestra quedaron 190 palabras.
3. **Barrido del DAMER** de las 190 (`damer_scan_2026-12-13.txt`). Siguen solo las que tienen marca del país propuesto y ninguna marca de los otros dos países del estudio en ninguna acepción. Después se quitaron 20 que ya están en el núcleo (por ejemplo, tlayuda, chamamé y birome).
4. **Lote 9 (paso 3).** Las 66 que quedan, con DLE y CHOCLO como segunda fuente para platos y música y CORPES para dialecto. `step3_build/decisions_lote9.py` y filas 663 a 728 de `master_list.csv`.
5. **Lote 10, ronda corta CO y AR** (decisión del investigador, 2026-12-13). 93 propuestas más de dialecto y platos (gen-2026-12-13-09, al final del mismo archivo de generación), el mismo barrido y las mismas fuentes. Se comprobaron 41, en `step3_build/decisions_lote10.py` y las filas 729 a 769.

## Resultado

Cues nuevos admitidos con dos fuentes (cada uno puede dar un par después de los pasos 4 y 5):

| País | Instituciones (lote 8) | Platos (lotes 9 y 10) | Música | Dialecto (lotes 9 y 10) | Total | Brecha antes (PR 23) | Brecha ahora |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CO | 1 | 4 + 6 | 0 | 9 + 6 | 26 | 32 | 6 |
| MX | 9 | 10 | 0 | 13 | 32 | 32 | 0 |
| AR | 5 | 1 + 3 | 1 | 11 + 16 | 37 | 27 | 0 (sobran 10) |
| Total | 15 | 24 | 1 | 55 | 95 | 91 | 0 en total: techo 504 |

Con el sobrante de Argentina, el total llega a unos 504 pares; Colombia queda unos 6 por debajo de su tercio (167). Más 27 cues nuevos con una sola fuente (CO 14, MX 3, AR 10), que van a la hoja de la revisión nativa; con ellos Colombia también llega.

La brecha supone, como el PR 23, que la revisión nativa confirma los 105 cues con una fuente del techo de 409.

## Lo que queda abierto

- **Música** casi no rinde: la mayoría de géneros propuestos ya estaban en el núcleo o tienen marca de otro país del estudio en el DAMER. Los artistas necesitan sitio oficial uno por uno (lo más caro).
- **Pendientes sin resolver:** Fonacot, Conalep, INBAL y Fonvivienda (sitios bloqueados o caídos); los pendientes de platos, música y dialecto del paso 3 (sin fuente escrita conocida); 31 juegos (la cuota de juegos de CO y MX ya está cubierta).
- **Para la revisión nativa:** Conavi (CORPES más alto en Colombia que en México), zacate (36 casos en Argentina), cheto (24 casos en México).
- **CORPES débil:** para gil, bardo, posta, piola, morro, guache, chepa, faso y changuito, el lema tiene otros sentidos o es apellido; quedan con una fuente (mismo criterio que ARCA en el lote 2).
- El primer barrido del DAMER no leía marcas regionales con dos puntos (p. ej. `Co:N`). Se repitió sobre las 66 elegidas, y eso sacó chusco, cruda, alegría y pollera. Las palabras descartadas en el primer barrido no se revisaron otra vez; eso no cambia nada, porque ya estaban fuera.
- Los cues nuevos todavía necesitan gemelo neutro (paso 4) y marco (paso 5).
- El DEM no se consultó.
