# Native review app

A single web page plus a Google Apps Script back end for the native-speaker review of minimal pairs (step 7 of
`../dataset_build_plan_2026-12-09.md`). One link serves reviewers from Mexico, Argentina and Colombia, and each
reviewer sees only the pairs of their own country. It is built to be simple for reviewers of any age: one question per
screen, large buttons and a large-text toggle.

Per pair, the reviewer answers:

1. Blind step: the cue alone. In which country is it used? (Mexico, Argentina, Colombia, another country, several
   equally, I do not know it.) The answer cannot be changed afterwards.
2. Naturalness of the sentence with the cue and of the neutral sentence, in a random order per reviewer.
3. An optional comment.

The page carries no cue type, expected mechanism or design notes. Each pair carries a 12-character hash of its text, so a
changed pair appears as a new version in the response sheet.

## Files

| File | Use |
| --- | --- |
| `build_app.py` | Builds `Index.html` and `Code.gs` from one or more pair files. |
| `template.html`, `Code.gs.tmpl` | Page and Apps Script templates. |
| `resumen_respuestas.py` | Summarizes the exported response CSV by country and pair. |
| `test_app.py`, `test_gas.js` | Browser test (needs Playwright) and a test of the Apps Script logic against a simulated sheet. |
| `LEEME.md` | Setup guide in Spanish: deploy in about 10 minutes, new batches, reading results, what was and was not tested. |

## Build and test

From this folder:

```
python3 build_app.py ../../dataset/minimal_pairs.json ../../dataset/minimal_pairs_mx_ar.json --batch lote1
python3 test_app.py
node test_gas.js
```

`Index.html`, `Code.gs` and `pairs_app.json` are generated and ignored by git.

## Status (2026-12-09)

- Tested in Chromium at phone size and against a simulated sheet. Not yet tested on a deployed Apps Script or with
  reviewers.
- The topic-prompt screen for core pairs (plan step 7, item 3) is not built yet. It needs pair files that carry topic
  prompts, which do not exist yet.
