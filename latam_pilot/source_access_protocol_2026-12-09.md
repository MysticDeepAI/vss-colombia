# Source access protocol (2026-12-09)

Tested live on 2026-12-09 with the built-in browser of the Claude desktop app, on the lead researcher's Mac. The cloud container cannot reach Hugging Face, CORPES or the DEM, and reaches the DLE only for some words, so every lookup below goes through that browser. This note records what worked, what the researcher has to do by hand, and what is still blocked. It complements the source table in `dataset_build_plan_2026-12-09.md`.

| Source | Status | Done by hand | Cost per lookup |
|---|---|---|---|
| CHOCLO | Works | One download of the CSV | One time, then free |
| CORPES XXI | Works | Nothing | About 15 s per lemma |
| DLE | Works | Nothing | A few seconds per word |
| DEM | Blocked | Cloudflare check failed; manual lookup when needed | Manual |
| DAMER | Works from the container (step 1) | Nothing | One fetch per word, rate-limited |

## CHOCLO

- The dataset page and the Hugging Face API open in the browser. Version read: commit `adf4dd55ec7a74ecb6d5b686c796c7ef23b7830a`, file `BenchmarkCHOCLO.csv`, 18,313,353 bytes, sha256 `d19660868a14a8eebfe3acc313171b2c307dee3f9b142cc6802fe648352e6579`, 104,847 rows (Entity, Country, Category, Difficulty, Question, Answer).
- Claude is not allowed to start a file download from the browser, so the researcher downloads the CSV once from the Files tab and saves it in the shared project folder on the Mac. Claude copies it from there. The hash above matched both the in-browser read and the downloaded copy.
- `filter_choclo_colombia.py` writes `dataset_v4/choclo_colombia_entities_2026-12-09.csv`: one row per Colombian entity and category, with the number of questions and the other countries CHOCLO gives for the same name. It warns if the input hash changes.
- Colombia has 9,301 rows and 3,088 entities. By category (entities, of which listed only under Colombia): dish 164 (106), tradition 456 (438), geography 768 (660), fauna 1,397 (712), flora 111 (94), object 48 (32), public_figure 144 (144).
- The `Country` column mixes capitalised and lower-case names ("Colombia" 3,548 rows, "colombia" 5,753), so matching ignores case. Labels are noisy, as already noted for Mexico and Argentina: a Brazilian plant appears under Guatemala and a Peruvian TV show under dish. "Only Colombia" in CHOCLO does not make a cue unambiguous. `arepa`, for instance, is listed only under Colombia but is also Venezuelan. Many entity names contain "Colombia" or a regional adjective and fail C4 as they stand.

## CORPES XXI

- The query interface moved. The link in the plan (`web.frl.es/CORPES/...`) now redirects to https://www.rae.es/corpes/, version 1.5. No login or captcha.
- Procedure: type the lemma in "Lema", keep "Tipo de resultado = Estadísticas", press Buscar. The query is encoded in the URL (`/corpes/form/{"entry":{"searchType":1,"lemma":"..."}, ...}/estadisticas`), so a lookup can be repeated by opening that URL. The results page gives totals, a table by zone and a table by country with absolute frequency and frequency per million, then time and topic breakdowns.
- Test lemma `afán`: 5,922 documents, 8,792 cases, 19.4 per million overall. Colombia 1,086 (30.77), México 1,066 (20.39), Argentina 495 (12.36), España 2,947 (18.08). Ratio between highest and lowest of the three countries: 2.49, under the G3 limit of 3.
- Record for each query: lemma, date, CORPES version (1.5) and the three country rows. Lemma search counts every sense, so the G3 check does not separate the sense used in the pair.

## DLE

- Entries open by URL (`https://dle.rae.es/<word>`). The DLE is now the 24th edition (2026). Citation form given by the RAE: "REAL ACADEMIA ESPAÑOLA: Diccionario de la lengua española, 24.ª ed., [versión 24 en línea]. <https://dle.rae.es> [Fecha de la consulta]."
- Geographic marks are now written out in full. `tinto` shows "Colombia y Ecuador: Infusión de café negro", not "Col., Ec.". A G2 check that searches for abbreviations will miss them.
- Test entries: `afán` (no geographic mark; the sense "prisa" is marked only as disused) and `tinto` (sense marked for Colombia and Ecuador). The `afán` entry is relevant to the open proposal on N01 "con afán".

## DEM

- dem.colmex.mx answers with a Cloudflare "Verify you are human" page (HTTP 403). The researcher tried the check in the browser and it did not pass. Claude does not solve these checks.
- Decision (2026-12-09): leave the DEM for later. When a Mexican dialect word needs it, the researcher looks it up by hand and records the entry, edition and date in the source log. Until then the Mexican dictionary source is DAMER plus the DLE, and the log says so.

## Not tested here

DiLA (print only) and the ICC dictionary of colombianisms (online access unconfirmed) are unchanged from the plan.
