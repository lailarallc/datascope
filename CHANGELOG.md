# Changelog

All notable changes to datascope are documented here.

## [2.5.1] — 2027-01-01

### Changed
- **Final release.** datascope is now part of Data Hygiene Auditor; the README and the PyPI page say so. No code changed.

## [2.5.0] — 2026-12-16

### Changed
- **Python 3.10 support dropped; datascope now requires Python 3.11 or newer.** Python 3.10 reached end of life in October 2026 and no longer gets security fixes. The fixed releases of pillow (13.0.0, which datascope installs through reportlab, with 42 advisories including 5 critical) and filelock need Python 3.11, so a 3.10 install could only get the vulnerable versions. Users on Python 3.10 keep datascope 2.4.2.
- **pillow is now pinned to 13.0.0 or newer** so every install gets the fixed version, even though it arrives through reportlab.

### Fixed
- **Clean DD/MM/YYYY date columns no longer report two date formats.** Each value was pinned to the first pattern that fit, and MM/DD is tried first, so 05/01/2026 counted as MM/DD while 15/01/2026 counted as DD/MM. An ambiguous value now follows the format with the most support in its column. Real MM/DD-vs-DD/MM mixes are still found.
- **CSV rows with too many or too few fields are now a critical finding.** The loader cut long rows and padded short ones without saying so, so an unquoted comma could drop a client value silently. Rows still load the same way; a new `MALFORMED_ROWS` finding reports the count and the first lines affected.
- **Annotated Excel from a CSV keeps values as the client wrote them.** It wrote the inferred values, so `Yes` became TRUE, `1.50` became 1.5, `+5` became 5, `1.0` and `1e-05` became numbers, and a 19-digit UPC was rounded. A cell now stays a number only when it reads back exactly as written and fits in 15 digits.
- **Annotated Excel exits with a one-line error on control characters** instead of an openpyxl traceback. The value is not stripped.
- **`--quiet` exits 1 when a check failed to run**, not 0, so a crashed check no longer reads as "no critical findings".
- **A non-UTF-8 CSV exits with a plain message** that names the file and how to re-save it, instead of a raw codec error.
- **Semibold and bold text in HTML reports now renders at its weight.** The embedded font declared one Regular file for weights 400-700; a real SemiBold file is now embedded.

### Other
- The publish workflow runs lint and tests before uploading to PyPI.
- README and package URLs point at github.com/lailarallc/datascope.
- Vendored deploy guard updated from lailara-engagement.
- `samples/output/` regenerated for 2.5.0 (version and date only).

## [2.4.2] — 2026-09-30

### Fixed
- **A check that crashes no longer yields a report that reads as complete.** When an analyzer raised, the CLI printed a warning to stderr and still wrote a report — with zero findings from every analyzer failing, it said the data "appears clean". The failed checks are now recorded and disclosed in every output: a red banner above the summary in HTML, a red line on the PDF title page, a highlighted row on the annotated Excel Findings sheet, `source.failed_checks` in JSON, and a `WARNING:` line in the terminal summary. Reports where every check ran are byte-identical to before.
- **A corrupt `.xlsx` now fails with a one-line error, not a traceback.** An empty, truncated or renamed file (or a zip with no workbook inside) surfaced openpyxl's raw `BadZipFile`/`KeyError`. The Excel loader now reports "`<file>` is not a readable .xlsx file … Re-export it from Excel and try again." and the CLI exits 1.

## [2.4.1] — 2026-09-30

### Security
- **Annotated Excel no longer turns client text into live formulas.** openpyxl writes any string starting with `=` as a formula, so a source cell such as `=HYPERLINK("http://…","click")` became an active formula in the deliverable workbook. String cells starting with `=`, `+`, `-`, `@`, tab or carriage return — in the Data sheet, its headers, and the Findings sheet — are now written as text cells with `quotePrefix` set. The value is kept exactly as supplied: nothing is prepended, so the data datascope reports on is the data it received. Numeric cells (e.g. `-5`) are unaffected.

## [2.4.0] — 2026-09-30

### Fixed
- **Mixed date formats are now detected in CSV files.** The CSV loader coerced date-like strings to `datetime` on load, erasing the raw format before the mixed-date analyzer could see it — so a column mixing `2026-01-01` and `01/02/2026` was silently reconciled and never flagged, the exact silent coercion datascope exists to surface. Date-like CSV cells are now kept as strings (a CSV has no type metadata; a date is text), so `analyze_mixed_dates` sees the raw formats and reports the inconsistency. Excel date cells, which arrive already typed from openpyxl, are unaffected.
- HTML report generator timestamp now honors `SOURCE_DATE_EPOCH` (the reproducible-builds standard), so regenerated sample reports are byte-identical run-to-run. A bare `datetime.now()` in the report footer otherwise changed every run and defeated any byte-lock on the output.
- Vendored Source Sans regular faces re-vendored from lailara-frame v1.5.1. The previous files were labeled weight 400 but were weight 200, so report body text rendered too light.

### Changed
- Regenerated `samples/output/` from current source with `SOURCE_DATE_EPOCH` pinned, so the shipped showcase artifacts reflect the 2.4.0 tool and are reproducible. See `scripts/regenerate_samples.sh`. (The annotated `.xlsx` content is reproducible but its openpyxl envelope carries wall-clock member mtimes, so it is not raw-byte identical — the `.html`/`.pdf` are.)

### Docs
- README missing-value row now names both thresholds it depends on — flagged at ≥10% blank (`_DEFAULT_THRESHOLD_PCT`) and Warning at ≥50% / Info below (`findings/severity.py`). Correction: an earlier draft of this entry read "threshold now reads 10%", which put the flag floor into a row labeled *Warning* — the two are different decisions and the row now states both.
- Removed the CSV mixed-date caveat from the README. The loader fix above now surfaces mixed dates in CSVs, so the caveat added in 2.3.4 ("supply as `.xlsx`") no longer holds.

## [2.3.4] — 2026-07-31

### Fixed
- **`__version__` now matches the release.** `datascope/__init__.py` reported `2.3.2` while the 2.3.3 wheel's metadata said `2.3.3`, so `datascope --version` and every HTML/PDF report's generator tag misreported the version for pip users. Both `__init__.py` and `pyproject.toml` are now pinned to the same version.

### Documentation
- **README "Example Output"** replaced with a captured transcript of a real run: the sample is 200 rows × 4 columns and produces 2 Critical findings (both on `revenue_mixed`), not the previously shown 4 findings across 6 columns with a non-existent `status` column.
- **Severity table** now states missing-value findings are Warning at ≥50% blank (below 50% is Info), matching `findings/severity.py`.
- **CSV date caveat** added: date strings in loader-recognized formats are parsed at load, so a CSV column mixing `2026-01-15` and `01/15/2026` is normalized before analysis and does not raise a Mixed-date finding; supply the column as text (e.g. an `.xlsx`) to surface it.

## [2.3.3] — 2026-07-30

### Changed
- **Report health assessment** now names the consequence: warning-level findings state that they typically skew joins and aggregations quietly, instead of a generic "address before production" line.
- **Print styles tokenized** to the Lailara palette: report body ink is London-5 (`#0d0d0d`) and summary-card borders are London-85 (`#d9d9d9`) in print, replacing off-palette `#000`/`#ccc`.

## [2.3.2] — 2026-07-27

### Fixed
- **Suspected-duplicate-ID detection** no longer misses duplicates in large ID columns. The uniqueness ratio was rounded to 4 decimals before the `< 1.0` comparison, so a column ≥ ~99.995% unique (e.g. 19,999 distinct out of 20,000) rounded to exactly 1.0 and was silently passed as clean. The gate is now the exact integer test `unique_count < total_count`.
- **Duplicate column headers** are now disambiguated at load time (`amount`, `amount.1`), matching pandas. Previously two columns sharing a header collapsed to one `cell_types` entry while the DataFrame kept both, causing per-column analyzers to crash on a same-named DataFrame — a crash the CLI silently swallowed, so the file was never fully analyzed.
- **Missing-value positions** are now reported by 0-based row position rather than index label. A non-default index (which Parquet can restore, including a datetime index) previously produced wrong positions, and a non-integer index crashed the distribution report. Counts and percentages were always correct; only positional evidence was affected.
- **CSV cell inference** now keeps `inf`, `-inf`, `infinity`, `nan`, and underscore-grouped tokens like `1_000` as strings. `int()`/`float()` accept these Python-specific spellings, so a genuine text or sentinel cell was silently coerced to a number — and `nan` even vanished as a null.

## [2.3.1] — 2026-07-15

### Added
- PDF reports embed the Lailara brand typefaces — Playfair Display (serif) and Source Sans 3 (sans) — instead of falling back to base-14 Helvetica/Times.

### Fixed
- Brand-font TTFs and their OFL licenses are now packaged into the wheel and sdist (`tool.setuptools.package-data`). Previously only `brand_fonts/__init__.py` shipped, so a pip-installed copy could not embed the fonts and fell back to Helvetica; embedding worked only from a source checkout.

## [2.3.0] — 2026-07-07

### Fixed
- **Near-constant detection** now fires on *mode dominance* — when a single value covers ≥95% of non-null rows — instead of low overall uniqueness. This stops legitimate low-cardinality categoricals (e.g. `order_status`, `is_renewal`) from being wrongly flagged. Evidence gains a `dominant_pct` field.
- **Suspected-duplicate-ID detection** now only fires on identifier-like columns: those whose name tokenizes (splitting on non-alphanumerics and camelCase) to an ID word, or whose values are all integer-like. Continuous decimal measures like `revenue` and free-text columns are no longer flagged as ID columns with duplicates.

## [2.2.1] — 2026-06-10

### Fixed
- README image and file links converted to absolute URLs for correct PyPI rendering

## [2.2.0] — 2026-05-15

### Added
- Parquet input support (`pip install datascope-dq[parquet]`)
- HTML report output (`--format html`)
- Annotated Excel output (`--format annotated-excel`) — highlights problem cells in the source file
- Missing-value pattern analyzer (detects high null rates and distribution)
- `--max-rows` safety guard for large datasets
- `pip-audit` step in CI workflow
- Regex pre-filter for CSV datetime inference (10x speedup on text-heavy files)

### Changed
- Report branding: PDF title page, versioned footers, HTML favicon and meta tags
- JSON output includes `generator` field for provenance

## [2.1.0] — 2026-05-15

### Added
- JSON output format (`--format json`) for pipeline integration
- `--verbose` and `--quiet` CLI flags
- GitHub Actions CI (pytest + ruff + pip-audit)
- PyPI publishing as `datascope-dq`
- `--format both` for PDF + JSON together

### Changed
- Promoted FindingType sub-types to first-class enum values
- Complete `pyproject.toml` metadata for PyPI

## [2.0.0] — 2026-05-14

### Added
- Complete v2 rewrite: cell-level type detection architecture
- 5 analyzers: type consistency, sentinels, leading zeros, mixed dates, cardinality
- Severity classification by downstream impact (Critical / Warning / Info)
- Plain-English narrative templates ("assumption vs. reality" framing)
- Professional PDF report via reportlab
- CSV loader with raw-string type inference
- Excel loader via openpyxl with per-cell type preservation

### Removed
- v1 scoring system (numeric scores replaced by severity + narrative)
- `scorer.py` monolith
- `--strict-types` flag (cell-level detection is always on)

## [1.0.0] — 2026-03-13

Initial release as "field-story-scorer." Single-file tool that scored data quality on a numeric scale. Excel-only input, landscape PDF output.
