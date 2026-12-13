# Dataset and benchmark development

Action plan, version of 2026-12-09, for building the dataset of the Apart Fellowship project on latent nationality inference (Colombia, Mexico, Argentina).

## Objective

Build a dataset of 500 minimal pairs in the Spanish of Colombia, Mexico and Argentina, used to test whether the NLA verbalizer infers a speaker's nationality from a single word (H1) and whether it does so from the speaker or from the meaning of the word (H1b). Each pair is built from written sources and validated by native speakers before it is frozen, and no selection decision uses NLA results.

## Introduction

A minimal pair is two prompts that differ in one span of text: the cue prompt and its neutral twin. The dataset has two groups. The core holds 60 pairs, 20 per country, and each also gets a third, topic prompt with no speaker and no country named. The 440 extended pairs complete the benchmark. Cues fall into five types: institutions, dishes, music, games and dialect words. The work follows nine steps, described below, and the pairs are frozen in stages before any NLA run. The lead researcher of the dataset leads the whole task, with the support of the rest of the team.

| Group | Pairs | Prompts per pair | Prompts |
| --- | --- | --- | --- |
| Core | 60 (20 per country) | 3: user (cue), neutral, topic | 180 |
| Extended | 440 (about 147 per country) | 2: user (cue), neutral | 880 |
| Benchmark total | 500 (about 167 per country) | | 1,060 |

## Flow at a glance

```mermaid
flowchart TD
  A[1. Dataset review] --> B[2. Candidates: CHOCLO, dictionaries, Sonnet 5.5, LatamGPT]
  B --> C[3. Cue check by Sonnet: two written sources]
  C --> D[4. Neutral twin by Sonnet: dictionaries and CORPES]
  D --> E[5. Frames, prompts and scripts]
  E --> F[6. The researcher reviews every pair]
  F -->|returned| E
  F -->|passed| G[7. Native validation in the app]
  G -->|change or discard| H[8. Correction]
  H --> E
  G -->|accepted| I[9. Freeze with hashes and preregistration]
```

## Steps

### 1. Dataset review

Review the 20 existing pairs (Colombia N01 to N10, Mexico MX01 to MX05, Argentina AR01 to AR05, frozen as dataset-v3) against the criteria of steps 3 and 4, and count what is missing for each cue type and country to reach the 60-pair core and the 500-pair benchmark. Any change to the existing pairs goes to a new file and to dataset-v4. The other 40 core pairs are new: Colombia 10, Mexico 15, Argentina 15. Each open slot gets two reserve candidates at the start.

The quota per cue type and country is as follows. The core has at least 3 pairs of each of the five types per country, and the 5 remaining slots are free. Across the whole benchmark each type has at least 20 pairs per country, and the rest is free according to the candidates that pass the checks. Games are the exception since 2026-12-12: see "Quota revision (2026-12-13)" below.

Initial reading of the Colombian pairs by type: dishes are arepa con queso, ajiaco, bandeja paisa and aguapanela; institutions are TransMilenio, el Icetex, una tutela and el Éxito; music is vallenato; dialect is tinto. Tutela and Éxito are doubtful as institutions, and this review settles them.

- Who: Sonnet.
- Output: a review report and the table of open slots.

### 2. Candidates

Three streams fill each slot, and every candidate is logged with a `proposed_by` value.

- CHOCLO, filtered by country and category with a script. The Mexico and Argentina list already exists in `latam_pilot/choclo_cue_candidates.md`. Colombia still needs the same filter.
- National dictionaries for dialect words: DEM (Mexico), DiLA (Argentina) and the ICC Diccionario de colombianismos (Colombia), with DAMER for all three.
- Sonnet 5.5 and LatamGPT, each with the same fixed prompt template: "give 15 candidates of [type] specific to [country]". LatamGPT runs through Copuchat, either from the built-in browser of the Claude desktop app, as in the 2026-11-22 check, or pasted by a team member.

A model's output counts as a candidate only. It carries no weight as evidence.

### 3. Cue check

Sonnet is the only checker in this step. A cue is admitted when it meets all of C1 to C7.

| # | Criterion | How it is checked |
| --- | --- | --- |
| C1 | It fills an open slot. | Slot table. |
| C2 | Two distinct written sources place it in the country. | Table below. Source, entry or URL, edition, date and a quote go in the source log. |
| C3 | The other two study countries do not claim it. | DAMER and the other countries' dictionaries. A cue that appears there leaves the list, unless native reviewers defend it, in which case it stays with `coactivation_flag` on. |
| C4 | It names no country, demonym or region. | `validate_pairs.py`, plus a manual read for acronyms and place names. |
| C5 | One contiguous span after word 10, with the cue appearing exactly once as a whole word. | `validate_pairs.py` (hard fail). |
| C6 | The frame names no country and avoids regional forms (voseo, carro, auto, coche). Mexico and Argentina share one frame that differs only in the cue. | Reading the frame and native validation. |
| C7 | A topic prompt can be written for it: the cue as a subject, with no speaker and no country named. | Written with the pair and read in step 6. |

Second written source by cue type:

| Type | Candidates from | Second written source |
| --- | --- | --- |
| Institutions | CHOCLO | Official site or founding law, which fixes country and national scope. CORPES confirms it appears in texts of the country. |
| Dishes | CHOCLO and country dictionary | DAMER with a country mark, or the country dictionary. |
| Music | CHOCLO | DAMER or country dictionary for genres. Official site for groups and artists. |
| Games | CHOCLO, if the country list has them | Country dictionary for traditional games. Publisher for branded board games. |
| Dialect words | Country dictionary | DAMER with a country mark, and CORPES examples from the country. |

When there are more candidates than slots, they are ranked by relative frequency in CORPES for the country. Model-side behavior plays no part.

How Sonnet reaches the sources: DLE and the Diccionario histórico through web search and fetch; DEM, DAMER and CORPES through the built-in browser, which has not been tested yet; DiLA is a print dictionary and online access to the ICC dictionary is unconfirmed. Until those two are found, the second written source for Argentina and Colombia is DLE plus DAMER, directly or as quoted in the Diccionario histórico, and the source log says so.

### 4. Neutral twin

Sonnet and LatamGPT propose twins. Sonnet checks them against G1 to G6.

| # | Criterion | How it is checked |
| --- | --- | --- |
| G1 | Same part of speech and semantic field as the cue. | `keyword.pos` and `keyword.semantic_field`. |
| G2 | No geographic mark tying the sense used to one of the three countries. | DLE, DAMER and the national dictionaries (DEM, DiLA, ICC), with edition and date. |
| G3 | Appears in texts of all three countries with comparable relative frequency. | CORPES by country. The ratio between the highest and lowest relative frequency does not exceed 3, a value adjusted with the pilot twins and fixed before reviewing new candidates. |
| G4 | Length comparable to the cue. | `validate_pairs.py` warns when one span is more than twice the other. |
| G5 | No strong association with one country. | `risks.neutral_association`. |
| G6 | Sounds natural in the same frame. | Native validation. |

A word with no mark in those dictionaries counts as neutral only when CORPES also shows it in the three countries.

### 5. Frames, prompts and scripts

Sonnet writes the shared frame and the three versions of each core pair (user, neutral, topic) and the two versions of each extended pair. LatamGPT can give a second reading that flags sentences that point to a country. Then `validate_pairs.py` runs on every new file. The token check with `check_tokens.py` is done separately for each model that is run (Qwen2.5-7B, Gemma 3), when its runs are prepared. New pairs go in new files, never in the frozen ones.

### 6. Review of the whole dataset

The lead researcher of the dataset, with the support of the rest of the team, reads every pair that passed steps 1 to 5, together with its evidence record, and marks it passed or returned with a reason.

- The reviewer checks C1 to C7 and G1 to G5 against the quotes and links in the source log.
- The reviewer reads frame, cue, neutral and topic prompt as a whole, looking for any wording that names a country, a demonym, a region or a regional form outside the cue, and for any topic prompt that puts a speaker in the country.
- The reviewer confirms the cue type label and that the record is complete.
- The 20 existing pairs also go through this review.
- Only passed pairs go to native reviewers.
- The review uses a sheet with one row per pair: the prompts, the quotes and links from the source log, and a verdict column. Each pair should take 3 to 5 minutes, and the first 20 pairs measure the real rate.

### 7. Native validation

Reviewers use the review app (`latam_pilot/review_app/`) and see only the pairs of their own country. Each country has at least two native reviewers, with a third on ties.

1. Blind step: the cue alone. Which country is it used in? Options: Mexico, Argentina, Colombia, another country, several equally, I do not know it. The answer cannot be changed afterwards.
2. Naturalness of the cue sentence and of the neutral sentence, in random order: sounds natural, a bit odd, nobody says it that way.
3. Core pairs only: naturalness of the topic sentence, and whether it sounds as if someone from the reviewer's country is speaking.
4. Optional comment with the form the reviewer would use.

The table is read from the top and the first row that applies wins.

| Decision | Condition | Consequence |
| --- | --- | --- |
| Discard | Most reviewers of the country do not place the cue in their country (another country, several equally, or unknown), or the second round of changes did not fix the sentence. | The cue leaves and the first reserve enters. |
| Doubtful | Reviewers split evenly on the country of the cue. | A third reviewer from the country is asked. The pair waits. |
| Change | The cue is recognized, but any reviewer marks "nobody says it that way" or most mark "a bit odd" on a sentence. | The frame or twin is rewritten from the comments, with a new hash and a new review. |
| Accept | The cue is recognized and no sentence falls under the rows above. | `native_review.status` becomes accepted and the hash is fixed. |

### 8. Correction

Sonnet rewrites from the reviewers' comments. A changed pair gets a new hash and goes back to step 5, then through steps 6 and 7 again, ideally with a reviewer who has not seen it. A pair gets at most two rounds. A reserve candidate runs the full list from step 3.

### 9. Freeze

Accepted pairs are frozen in stages: first the core, then the extended pairs in three tranches of about 147 pairs (about 49 per country). Each freeze happens before the first run of the pairs it contains. Pairs still without native review at a freeze are frozen and reported separately, as the proposal states. The first tranche brings the benchmark to about 207 pairs, which meets the proposal's commitment of 200. The 500 are the stretch goal.

## Quota revision (2026-12-13)

Decision of the lead researcher (2026-12-12): the games quota drops to 10 pairs in Colombia and 11 in Mexico, and stays at 20 in Argentina. These are the counts reached if the "revisión nativa" confirms the one-source game cues that both Claude Opus 5.5 and LatamGPT labelled as proper to the country (second opinion, PR 22). The other types compensate with more pairs. In step 7 the "revisión nativa" is also asked to add games they know; any that pass steps 3 and 4 enter.

Count on 2026-12-12 state of this branch (PR 12 to 22), from `latam_pilot/dataset_v4/quota_2026-12-13/compute_quota.py`, which only reads files already in the repo. Table per country and type: `quota_table_2026-12-13.csv` in the same folder.

| Source of pairs | CO | MX | AR | Total |
| --- | --- | --- | --- | --- |
| Pairs today (core 60 + extended 221) | 92 | 101 | 88 | 281 |
| Games with two sources, still without twin | 6 | 5 | 12 | 23 |
| Games with one source, both models "propio", if the revisión nativa confirms | 1 | 3 | 4 | 8 |
| Other types with one source, if the revisión nativa confirms | 36 | 26 | 35 | 97 |
| Ceiling with the candidates already checked | 135 | 135 | 139 | 409 |
| Target for 500 (about 167 per country) | 167 | 167 | 166 | 500 |
| Gap | 32 | 32 | 27 | 91 |

Proposed new quota per type, if every one-source cue is confirmed:

| Type | CO | MX | AR |
| --- | --- | --- | --- |
| platos | 39 | 45 | 38 |
| instituciones | 31 | 28 | 27 |
| música | 30 | 27 | 32 |
| juegos | 10 | 11 | 20 |
| dialecto | 24 | 24 | 22 |
| libre (core) | 1 | 0 | 0 |
| Total | 135 | 135 | 139 |

Reading:

- The 500 cannot be reached with the candidates already checked. Every non-game slot already uses all its two-source cues (221 extended pairs; `matambre` repeats AR08). The other types only have more cues if the one-source cues are confirmed, and even then the total is 409.
- What remains to close the gap of 91 needs new work before step 6: 81 "pendiente" candidates without a second written source (most in MX instituciones 18, MX juegos 19, AR instituciones 13, CO instituciones 7, CO juegos 7), 10 one-source game cues the models did not both call "propio", and the 33 block-B cues of the native review sheet (C3/C4 discards that can be defended; they enter with `coactivation_flag` and still need C2 sources). Even all of it together barely reaches 500, so a new candidate round (step 2) for platos, música and dialecto is the realistic way.
- The proposal's commitment (200 pairs) is already met by the 281 pairs. The first freeze tranche (about 207) does not depend on this.
- Decision of the lead researcher (2026-12-13): 500 stays the goal. When credits allow, a new candidate round (steps 2 and 3) runs for platos, música and dialecto in the three countries, together with second sources for the 81 "pendiente" candidates.
- Next build step for the sure part: twins (step 4) and frames (step 5) for the 23 two-source game cues. The 105 conditional cues get twins only after the revisión nativa confirms them.

## Records

| File | One row per | Main fields |
| --- | --- | --- |
| `candidate_log.csv` | Candidate | slot, candidate, `proposed_by` (choclo, dictionary, sonnet-5.5, latamgpt), generation prompt id, date, outcome and reason |
| `generation_log/` | Model call | Prompt template, model and version, date, raw output |
| `source_log.csv` | Pair and criterion | `pair_id`, hash, criterion, source, entry or URL, edition, date consulted, quote, result |
| `decision_log.csv` | Decision on a pair | date, `pair_id`, hash before, hash after, decision, person, reason, batch |
| `responses/batchN.csv` | Reviewer answer | The 18 columns exported by the app, unedited |
| `preregistration.md` and hash manifest | Frozen file | sha256, date, dataset version, list of pairs |

Response files carry reviewer nickname, age range and region, so those columns are removed before the files go to a shared repository.

## Rules for the models

1. A candidate from Sonnet or LatamGPT passes step 3 like any other.
2. The request to the models is a fixed template. It mentions neither the NLA nor D, and does not ask for words that identify a country better.
3. Every model call is saved with its prompt, answer, date and model version.
4. LatamGPT runs through Copuchat, which stores and may publish everything sent to it. Only text the team is ready to see public goes there.
5. The grader in the proposal is also Sonnet 5.5, so the same model family writes and grades the pairs. This goes in the limitations. Selection of cues never depends on the grader, and the grader is validated against human labels.
6. Models tend to propose the most typical cues. Dialect words and less famous cues come mainly from dictionaries to widen the range, and the paper states the limit.

## Pages and tools

| Resource | Use | Link |
| --- | --- | --- |
| CHOCLO | Entity candidates by country and category (file `BenchmarkCHOCLO.csv`, MIT license) | https://huggingface.co/datasets/latam-gpt/CHOCLO |
| LatamGPT on Copuchat | Candidates and ambiguity reading | https://copuchat.latamgpt.org/ |
| DEM, Diccionario del español de México | Mexican usage, definitions and examples | https://dem.colmex.mx/ |
| DiLA, Diccionario de la lengua de la Argentina (Academia Argentina de Letras, 2019) | Argentine usage. The dictionary is print and online access is unconfirmed. Review of the work: | https://uhu.es/publicaciones/ojs/index.php/erebea/article/view/6898/6365 |
| Diccionario de colombianismos (Instituto Caro y Cuervo, 2018) | Colombian usage. Online access is unconfirmed. Description of the work: | https://radionacional.co/cultura/historia-colombiana/los-colombianismos-una-riqueza-lexica-que-nos-une |
| DAMER, Diccionario de americanismos (ASALE) | Country marks on every sense, for all three countries | https://www.rae.es/recursos/diccionarios/damer |
| DLE, Diccionario de la lengua española (RAE) | Neutral twin: sense without a geographic mark. Edition and date recorded each time | https://dle.rae.es/ |
| Diccionario histórico de la lengua española (RAE) | Quotes marks of DAMER and national dictionaries. Example entry: | https://www.rae.es/dhle/arepa |
| CORPES XXI (RAE) | Frequency by country for twins and for ranking candidates | https://rae.es/recursos/banco-de-datos/corpes-xxi |
| CORPES XXI, query interface (link given in the RAE press note) | Searches by country | http://web.frl.es/CORPES/view/inicioExterno.view |
| Project repository | `validate_pairs.py`, `check_tokens.py`, pair files | https://github.com/MysticDeepAI/vss-colombia |

Figures about DAMER (70,000 entries, 120,000 senses) and CORPES come from the RAE pages as found through search. The DAMER and CORPES pages did not load from the research container, so they should be checked in a browser before being cited.
