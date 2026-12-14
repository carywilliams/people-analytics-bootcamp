"""Turnover and retention (Lesson 6).

Definitions used in this course:
- A separation is a Regular employee's Termination row. Its last day worked is
  effective_date minus one day, and that's the date it counts in.
- Monthly turnover rate = separations in the month / average headcount, where average
  headcount = (headcount at the close of the previous month + headcount at month end) / 2.
- Trailing-12-month (TTM) turnover = the sum of the last 12 monthly rates.

    py -m pytest tests/test_turnover.py
"""
from __future__ import annotations

import pandas as pd

from .pit import headcount


def separations(jh: pd.DataFrame, start, end) -> pd.DataFrame:
    """TODO 6.1: the Termination rows of employee_type Regular whose last day worked falls
    between start and end, inclusive. Add a column last_day (effective_date - 1 day).
    Index 0..n-1."""
    raise NotImplementedError("TODO 6.1: separations")


def monthly_turnover(jh: pd.DataFrame, start_month: str, end_month: str) -> pd.DataFrame:
    """TODO 6.2: one row per month from start_month to end_month ("YYYY-MM"), with columns:

      month            "YYYY-MM"
      hc_start         headcount on the last day of the previous month
      hc_end           headcount on the last day of this month
      avg_headcount    (hc_start + hc_end) / 2
      separations      count in the month
      voluntary        separations with termination_type Voluntary
      involuntary      the rest
      turnover_rate    separations / avg_headcount
      voluntary_rate   voluntary / avg_headcount
    """
    raise NotImplementedError("TODO 6.2: monthly_turnover")


def ttm_turnover(jh: pd.DataFrame, end_month: str) -> dict:
    """Provided. Trailing-12-month turnover ending with end_month."""
    end = pd.Period(end_month, freq="M")
    mt = monthly_turnover(jh, str(end - 11), str(end))
    return {"turnover_rate": round(float(mt["turnover_rate"].sum()), 4),
            "voluntary_rate": round(float(mt["voluntary_rate"].sum()), 4),
            "separations": int(mt["separations"].sum())}


def cohort_retention(jh: pd.DataFrame, as_of, days=(90, 180, 365)) -> pd.DataFrame:
    """TODO 6.3: retention of hire cohorts.

    A hire is a Regular Hire or Rehire row effective from 2023-01-01 up to as_of.
    For each hire, find that employee's next Termination row after the hire; its last day
    worked is effective_date - 1 day (none = still employed).
    For each N in days: retained if last day worked >= hire date + N days.
    If hire date + N days is after as_of, it can't be known yet: leave it out of that average.

    Return one row per cohort (the hire's calendar quarter, like "2024Q1"), sorted, with
    columns cohort, hires, retention_90, retention_180, retention_365 (shares 0..1, NaN if
    nobody in the cohort can be measured yet).
    """
    raise NotImplementedError("TODO 6.3: cohort_retention")
