"""Comparing groups fairly (Lesson 8): turnover by segment, with suppression and intervals."""
from __future__ import annotations

import math

import pandas as pd

from .pit import headcount
from .turnover import separations


def wilson(k: float, n: float, z: float = 1.96) -> tuple[float, float]:
    """Provided. 95% Wilson interval for a rate of k events out of n. Small n gives a wide interval.
    For turnover, n is average headcount: a rough but useful approximation."""
    if n <= 0:
        return float("nan"), float("nan")
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return max(0.0, centre - half), min(1.0, centre + half)


def turnover_by(jh: pd.DataFrame, start, end, by: str = "department", min_n: int = 5) -> pd.DataFrame:
    """TODO 8.1: turnover for each value of `by` over the window start..end (inclusive).

    Columns, in order: <by>, hc_start, hc_end, avg_headcount, separations, suppressed, rate, rate_low, rate_high
      hc_start       headcount by segment on the day before start
      hc_end         headcount by segment on end
      separations    separations in the window, grouped by the segment on the termination row
      suppressed     avg_headcount < min_n
      rate           separations / avg_headcount, NaN when suppressed
      rate_low/high  wilson(separations, avg_headcount), NaN when suppressed
    Include every segment that appears in any of the three counts (missing counts = 0).
    Sort: unsuppressed first, by rate descending; suppressed rows last. Index 0..n-1.
    """
    raise NotImplementedError("TODO 8.1: turnover_by")
