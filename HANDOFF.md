# HANDOFF

Session-to-session continuity. Newest entry on top.

## 2026-12-16 22:17

**What changed:** PyPI now serves datascope-dq 2.5.0, not 2.4.2. Released 2026-12-16: tag v2.5.0, PR #14 (merge 6de0cd9).

**Why:** The entries below still say "PyPI still serves 2.4.2". 2.5.0 ships the Python 3.10 drop and the pillow>=13.0.0 floor (#13), the CLI error-path fixes (#10), the /improve branch (#12) and the 2026-10-02 DD/MM and malformed-row fixes.

**State:** main green on 3.11/3.12; publish workflow green (trusted publishing). Installed from PyPI and run on a sample on Python 3.11.15 and 3.12.13: exit 0, pillow 13.0.0. The improve entry's "Needs you" 1 (release) and 2 (merge the review branch) are done; 3 and 4 still open.

**Next:** Raise ruff target-version to py311 and fix UP017 in datascope/reports/html.py:124, as its own PR (NEEDS-YOU #151).

---

## 2026-12-16 — /improve batch pass

**Branch / worktree:** `claude/improve-2026-12-16` at `C:\Users\mssha\projects\datascope-improve-2026-12-16`. Local commits only; not pushed, not merged.

**Did:** Annotated Excel from a CSV now writes the client's text ("Yes", "1.50", "+5", "1.0", "1e-05", 19-digit UPCs) and keeps a number only when a spreadsheet would show it exactly as written. publish.yml runs lint + tests before PyPI upload. README/pyproject URLs point at lailarallc; README tree fixed; missing_values docstring fixed; .gitignore covers *.csv / *.parquet outside samples/. ce-code-review run; its float finding fixed. Tests 388 → 409 passed, ruff clean, gitleaks clean.

**Needs you:**
1. Release 2.5.0 to PyPI (DD/MM dates, malformed rows, the 2026-12-15 CLI fixes and this branch). PyPI still serves 2.4.2.
2. Merge `review/2026-12-15-cli-error-paths` before or with this branch. Without its IllegalCharacterError catch (e9bdc45), a CSV cell with a form feed or other control character at its edge now stops annotated-excel with a traceback; before this branch the loader's strip() silently removed it.
3. Stale remote branches (5 unmerged, 2 merged per the 2026-12-15 PLAN entry): delete or keep — owner call.
4. Merge or drop `readme-footer-2026-12` (README footer line, not on main).

**Next:** the 2026-12-16 arc in `.dev/PLAN.md` lists what was deferred. Next /improve 2027-01-13.

---

## 2026-10-02 12:11

**What changed:** datascope Wave 3 critical fixed: (1) DD/MM/YYYY false mixed-date finding — cd10539; (2) ragged CSV rows now a CRITICAL MALFORMED_ROWS finding — 310ca25. 388 tests pass, ruff clean. Not released; proposed version 2.5.0.

**Why:** 2026-10-01 audit critical (.dev/PLAN.md). Clients were told clean DD/MM columns mixed formats, and an unquoted comma dropped values with no finding.

**State:** Both fixes test-first (new tests failed on old code). Samples unchanged (fidelity test passes). Loader still cuts/pads ragged rows; it now reports them. CHANGELOG not updated (done at release). PyPI still 2.4.2.

**Next:** Release 2.5.0 (new finding type = minor bump): CHANGELOG entry, bump pyproject, regenerate samples, tag.

---

## 2026-09-02 09:40

**Started from:** datascope CI red since before the org migration — recorded as a
known-red baseline in fleet-ops MIGRATION.md. Task: diagnose why, fix correctly,
get CI green, update the baseline note.

**Did:** Found local `main` was 7 commits behind `origin/main`; the real red state
was `origin/main @ 9b0b2cc` (font re-vendor). Fast-forwarded, reproduced the
`test_samples_fidelity` failure. Root cause: `9b0b2cc` swapped the embedded Source
Sans woff2 (mislabeled ExtraLight → correct weight-400) but never regenerated the
committed samples, which base64-embed that font. Proved sample-stale, not a code
regression — normalized diff confined to the single `@font-face src:url(data:...)`
line. Regenerated all font-embedding formats (HTML/PDF/xlsx) via
`scripts/regenerate_samples.sh`. Committed `5b20441`, pushed, CI green on
3.10/3.11/3.12. Updated fleet-ops MIGRATION.md (`164ce50`) to clear the datascope
baseline entry, cross-referenced.

**State:** `main` green on all three Python versions, clean tree, pushed. No open
datascope work. fleet-ops baseline now down to 1 pre-existing red (`lailara-intake`).

**Next:** datascope is clean — nothing pending here. If clearing the last fleet
baseline red: `lailara-intake` deploy fails on npm ERESOLVE (wrangler@3.90.0 wants
`@cloudflare/workers-types@^4`, project pins `^5`) — align versions, redeploy. That
work lives in the lailara-intake repo, not here.

## 2026-12-20 16:43

**What changed:** ruff target-version py311, UP017 fixed (PR #16, 7b26f17)

**Why:** OPEN-ITEMS #33: requires-python is >=3.11.

**State:** 413 tests pass, ruff clean, CI green on 3.11 and 3.12. No release (publish runs on v* tags only).

**Next:** Nothing open from this change.

---

## 2026-12-20 22:18

**What changed:** README footer updated to the current Lailara line (PR #9, 8792186)

**Why:** The PR from 2026-12-12 was still open; main had the old footer.

**State:** Main is current. CI and CodeQL passed on the updated branch. README text only, no release, so PyPI shows the old footer until the next version.

**Next:** Nothing open from this change.

---

## 2026-12-20 22:22

**Started from:** OPEN-ITEMS cleanup list; PR #9 was 22 commits behind main, with a failed dependency audit from 2026-12-12.

**Did:** Merged main into the PR branch, checks passed (the audit failure was pillow 12.3.0, not this change), squash-merged as 8792186. Branch deleted.

**State:** Main is current. No open PRs from this work.

**Next:** Nothing open here. The local checkout is behind origin/main; pull before working in it.

---

## 2026-12-21 12:30

**What changed:** `permissions: contents: read` in every workflow that lacked it.

**Why:** OPEN-ITEMS #75. The code scan asks each workflow to say how little access its token needs.

**State:** Workflow files only; no app code or figure changed.

**Next:** Nothing open from this change.

---
