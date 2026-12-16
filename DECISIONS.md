# DECISIONS

Durable choices with rationale. Newest on top.

## 2026-12-16 — A CSV value goes to a spreadsheet as a number only if it shows exactly as written

- **Why:** Applies 2026-09-30 to the annotated Excel's CSV path. The DataFrame holds inferred values ("Yes" → True, "1.50" → 1.5); writing those changed the deliverable. A spreadsheet also re-displays some exact numbers ("1.0" → 1, "1e-05" → 1.00E-05) and rounds past 15 digits.
- **Scope:** `csv_loader.output_cell` / `read_raw_rows`, used by `cli.py` for `--format annotated-excel` on .csv input. Ints: number when `str(value) == raw` and ≤15 digits. Floats: number when raw is a plain decimal (no exponent, no trailing fraction zero), `repr(value) == raw` and ≤15 digits. Everything else, including booleans and whitespace, is written as the raw text. Analysis still uses the inferred DataFrame.
- **Do not:** write a CSV cell from `result.dataframe` in any spreadsheet output; do not relax the float rule to a repr round-trip alone.

## 2026-12-16 — Batch-run calls (for owner review)

- publish.yml gets its own copy of ci.yml's test job (not a reusable workflow) so the release gate is one readable file; both files carry a "change together" comment. Reversible.
- Control characters at a CSV cell's edge are not stripped for the annotated Excel (2026-09-30 rule); the one-line error from `review/2026-12-15-cli-error-paths` is the intended outcome.
- Blank CSV lines still count as rows: dropping them changes reported row counts and needs a disclosure in every report, so left for a deliberate pass.
- PLAN.md stays in `.dev/`; this pass wrote HANDOFF/DECISIONS/FAILURES at the root, where the latest entries were. Merging the two sets is deferred.
- Next review set to 2027-01-13 (active project), replacing 2027-03-15 from the 2026-12-15 entry.

## 2026-09-30 — Output never alters client values, even to neutralize them

- **Why:** datascope reports on the data it received. Prepending `'` or a space to
  defuse a formula changes the value, so the deliverable no longer matches the source.
- **Scope:** Every output format (annotated Excel, HTML, PDF, JSON). Formula-like text
  is made safe through cell type or escaping (`data_type="s"` + `quotePrefix`, `_e`,
  `_safe`), never by editing the string.
- **Do not:** prepend, strip or rewrite client text in any output. Do not "fix"
  `_write_cell` to the OWASP apostrophe pattern.

## 2026-09-02 — A font/asset change is not done until all sample formats are regenerated

- **Why:** Vendored fonts (`datascope/reports/fonts/*.woff2`) are base64-embedded
  directly into every generated report — HTML, PDF, and annotated-Excel alike.
  Replacing a font file therefore changes the *bytes* of every committed sample in
  `samples/output/`, even though report text/structure/colors are untouched. In
  2026-08 a font re-vendor (`9b0b2cc`) shipped the font but not the regenerated
  samples, leaving CI red on `test_samples_fidelity`.
- **Scope:** Any change to files under `datascope/reports/fonts/` or anything else
  embedded into report output. After such a change, run
  `scripts/regenerate_samples.sh` (pins `SOURCE_DATE_EPOCH` for byte-reproducibility)
  and commit the refreshed `samples/output/` in the **same** change.
- **Do not:** Do not assume "fonts can't change report text" means the samples are
  unaffected — the font lives *inside* the report bytes. Do not rely on
  `test_samples_fidelity` to catch a stale PDF or xlsx: it only guards the two HTML
  samples. Regenerate all three formats, not just HTML.
