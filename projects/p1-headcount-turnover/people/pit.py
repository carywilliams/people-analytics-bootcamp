"""Point-in-time logic for effective-dated HR data (Lesson 5).

HR systems don't overwrite a person's record when something changes. They add a
row with an effective date. To answer "who worked here on June 30?" you find,
for each employee, the row that was in effect on June 30.

Conventions in this course (write them down in your own definitions doc too):
- A row is in effect from its effective_date up to, not including, the next row's.
- Two rows on the same date: the higher row_id was entered later and wins.
- Headcount = employees whose row in effect is status Active and employee_type in
  HEADCOUNT_TYPES. Interns and contractors are workforce, not headcount.
- A termination row is effective the day AFTER the last day worked, so someone whose
  last day is June 30 is still counted on June 30.

    py -m pytest tests/test_pit.py
"""
from __future__ import annotations

import pandas as pd

HEADCOUNT_TYPES = ("Regular",)


def with_end_dates(jh: pd.DataFrame) -> pd.DataFrame:
    """TODO 5.1: return a copy sorted by employee_id, effective_date, row_id, with a new column
    end_date = the next row's effective_date for the same employee (exclusive end).
    The employee's latest row gets NaT. Don't modify jh. Index 0..n-1."""
    raise NotImplementedError("TODO 5.1: with_end_dates")


def snapshot(jh: pd.DataFrame, as_of) -> pd.DataFrame:
    """TODO 5.2: one row per employee: the row in effect on as_of.

    That's each employee's latest row with effective_date <= as_of (ties: highest row_id).
    Employees whose first row is after as_of don't appear. Index 0..n-1.
    """
    raise NotImplementedError("TODO 5.2: snapshot")


def headcount(jh: pd.DataFrame, as_of, by: str | None = None):
    """TODO 5.3: count headcount on as_of (see the module docstring for the definition).

    by=None returns an int. by="department" (or any column) returns a pandas Series:
    index = the column's values, values = counts, sorted by index.
    """
    raise NotImplementedError("TODO 5.3: headcount")


def fte(jh: pd.DataFrame, as_of) -> float:
    """Provided. Full-time equivalents on as_of: the sum of fte over the same people headcount counts."""
    snap = snapshot(jh, as_of)
    counted = snap[(snap["status"] == "Active") & snap["employee_type"].isin(HEADCOUNT_TYPES)]
    return float(counted["fte"].sum())


def monthly_headcount(jh: pd.DataFrame, start_month: str, end_month: str) -> pd.DataFrame:
    """Provided. Month-end headcount for each month from start_month to end_month ("YYYY-MM")."""
    rows = []
    for m in pd.period_range(start_month, end_month, freq="M"):
        rows.append({"month": str(m), "headcount": headcount(jh, m.end_time.normalize())})
    return pd.DataFrame(rows)
