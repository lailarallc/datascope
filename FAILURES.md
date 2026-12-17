# FAILURES

What didn't work and why, so we don't repeat it. Newest on top.

## 2026-12-16 — "Reads back exactly" checked with Python's repr, not the spreadsheet

**Tags:** #output #excel #csv

**What:** The first version of `output_cell` kept a CSV float as a number when `repr(value) == raw`. "1.0", "100.0", "-0.0", "1e-05" and "1e+16" passed, and Excel shows them as 1, 100, 0, 1.00E-05, 1E+16.

**Why:** Python's round-trip is not the spreadsheet's display. Three code-review personas caught it independently.

**Fix used:** Floats must also match a plain-decimal pattern (no exponent, no trailing fraction zero). Parametrized test `test_output_cell_keeps_client_text` pins the boundary.

## 2026-09-02 — Git-Bash `/c/...` path passed to Windows Python produced no output

**Tags:** #windows #paths #tooling

**What:** Regenerated a sample by passing an output dir as a Git-Bash-style
`/c/Users/.../scratchpad/regen` path to the datascope CLI under Windows Python.
The command exited without error but wrote no file; the follow-up read then
`FileNotFoundError`'d.

**Why:** Windows CPython does not resolve MSYS/Git-Bash `/c/...` mount paths. The
CLI treated it as a nonexistent relative dir and (with stderr suppressed) produced
nothing visible.

**Fix used:** Drove the CLI entry point directly in-process
(`from datascope.cli import main; main([...])`) with `tempfile.mkdtemp()`, which
yields a native Windows path. For shell invocations, use native `C:\...` paths or
`$(cygpath -w ...)`, and don't suppress stderr while debugging.
