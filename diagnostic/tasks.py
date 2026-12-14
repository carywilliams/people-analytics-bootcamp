"""Diagnostic lab, Python half (Task 2.1).

This measures where you are now, not what you can look up. Rules:
- No AI tools, no copying from the internet. The Python and pandas docs are fine.
- 60 minutes total. Stop when time's up; unfinished is useful information.
- Note how long each item took and where you got stuck (Task 2.3 asks).

Run from the repo folder:   py -m pytest diagnostic
One at a time:              py -m pytest diagnostic -k d1
"""
from __future__ import annotations

from datetime import date


def active_on(records: list[dict], day: str) -> list[str]:
    """D1. Each record is {"employee_id": "E1", "start": "2024-01-15", "end": "2025-02-28" or None}.
    start is the first day worked and end the last day worked (None = still employed).
    Return the sorted employee_ids employed on `day` (a "YYYY-MM-DD" string), both ends inclusive."""
    raise NotImplementedError


def tenure_years(hire: date, as_of: date) -> int:
    """D2. Completed years of service on as_of. Hired 2023-12-01: on 2026-11-30 that's 2, on
    2026-12-01 it's 3. Someone hired on Feb 29 completes a year on Mar 1 in non-leap years."""
    raise NotImplementedError


def latest_by_employee(rows: list[dict]) -> list[dict]:
    """D3. rows have employee_id, effective_date ("YYYY-MM-DD") and row_id (int).
    Keep each employee's latest row: highest effective_date, then highest row_id.
    Return them ordered by employee_id."""
    raise NotImplementedError


def turnover_rate(separations: int, hc_start: int, hc_end: int) -> float | None:
    """D4. separations / average of hc_start and hc_end, rounded to 4 places.
    Return None when the average headcount is 0."""
    raise NotImplementedError


def avg_salary_by_department(df):
    """D5 (pandas). df has columns employee_id, department, base_salary.
    Return a DataFrame with columns department, employees, avg_salary (rounded to a whole
    number, as int), sorted by avg_salary from highest to lowest, index 0..n-1."""
    raise NotImplementedError


def reason_share(df):
    """D6 (pandas). df has termination_type and termination_reason, one row per separation.
    Return a DataFrame with columns termination_type, termination_reason, count, share
    where share = count / all separations of that termination_type, rounded to 3 places.
    Sort by termination_type, then count from highest to lowest; index 0..n-1."""
    raise NotImplementedError
