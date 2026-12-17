"""Missing-value pattern detector.

Scans each column for significant null/blank concentrations and flags
columns where missingness exceeds a configurable threshold.  Rows that are
entirely null are not detected separately: they count toward each column's
null total like any other blank cell.

Produces :class:`~datascope.models.Finding` instances with
:attr:`~datascope.models.FindingType.MISSING_VALUE_PATTERN`.
"""

from __future__ import annotations

import pandas as pd

from datascope.models import Finding, FindingType, LoaderResult

_DEFAULT_THRESHOLD_PCT = 10.0


def analyze_missing_values(
    result: LoaderResult,
    threshold_pct: float = _DEFAULT_THRESHOLD_PCT,
) -> list[Finding]:
    """Detect columns with significant missing-value patterns.

    Parameters
    ----------
    result:
        A :class:`~datascope.models.LoaderResult` with a populated DataFrame.
    threshold_pct:
        Minimum percentage of nulls in a column to produce a finding.
        Default: 10%.

    Returns
    -------
    list[Finding]
        One finding per column that exceeds the null threshold.
    """
    df = result.dataframe
    if df.empty:
        return []

    findings: list[Finding] = []
    total_rows = len(df)

    for col in df.columns:
        null_count = int(df[col].isna().sum())
        if null_count == 0:
            continue

        null_pct = round(null_count / total_rows * 100, 2)
        if null_pct < threshold_pct:
            continue

        non_null_count = total_rows - null_count
        # Report row *positions*, not index labels. A loader can hand us a
        # non-default index (parquet restores whatever index was persisted,
        # including a datetime index), which would otherwise make the
        # helpers report wrong positions -- or crash the distribution
        # comparison when labels aren't integers. Resetting guarantees a
        # 0-based RangeIndex.
        col_by_position = df[col].reset_index(drop=True)
        null_positions = _sample_null_positions(col_by_position)
        distribution = _null_distribution(col_by_position, total_rows)

        evidence = {
            "null_count": null_count,
            "total_rows": total_rows,
            "null_pct": null_pct,
            "non_null_count": non_null_count,
            "sample_null_positions": null_positions,
            "distribution": distribution,
        }

        findings.append(Finding(
            field_name=str(col),
            finding_type=FindingType.MISSING_VALUE_PATTERN,
            evidence=evidence,
        ))

    return findings


def _sample_null_positions(series: pd.Series, limit: int = 5) -> list[int]:
    """Return up to *limit* 0-based row positions where the series is null.

    Assumes *series* carries a 0-based ``RangeIndex`` (the caller resets the
    index) so index labels equal row positions.
    """
    nulls = series[series.isna()]
    return [int(i) for i in nulls.index[:limit]]


def _null_distribution(series: pd.Series, total_rows: int) -> str:
    """Characterize where nulls appear: beginning, end, scattered, or contiguous."""
    null_mask = series.isna()
    null_indices = null_mask[null_mask].index.tolist()
    if not null_indices:
        return "none"

    n = len(null_indices)
    midpoint = total_rows // 2

    early = sum(1 for i in null_indices if i < midpoint)
    late = n - early

    if early > n * 0.7:
        return "concentrated at start"
    if late > n * 0.7:
        return "concentrated at end"

    if n > 1:
        diffs = [null_indices[i + 1] - null_indices[i] for i in range(n - 1)]
        if all(d == 1 for d in diffs):
            return "contiguous block"

    return "scattered"
