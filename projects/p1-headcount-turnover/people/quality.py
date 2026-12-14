"""Data quality for HRIS extracts (Lesson 7).

clean_job_history is provided: Lessons 5 and 6 use it before you write your own checks.
find_issues is yours (Task 7.1).
"""
from __future__ import annotations

import pandas as pd

# Department names from the old HR system, still in rows effective before 2024.
LEGACY_DEPARTMENTS = {"Pt Support": "Patient Support", "Data and Analytics": "Data & Analytics", "Ad sales": "Ad Sales"}
TOP_OF_HOUSE = {"E10001"}  # the CEO has no manager, by design


def clean_job_history(jh: pd.DataFrame) -> pd.DataFrame:
    """Provided. Trim and map department names, drop rows that repeat an earlier row exactly
    (everything but row_id), and sort by employee, effective date, row_id."""
    out = jh.copy()
    out["department"] = out["department"].str.strip().replace(LEGACY_DEPARTMENTS)
    content = [c for c in out.columns if c != "row_id"]
    out = out.drop_duplicates(subset=content, keep="first")
    return out.sort_values(["employee_id", "effective_date", "row_id"]).reset_index(drop=True)


def find_issues(jh: pd.DataFrame, as_of) -> pd.DataFrame:
    """TODO 7.1: report data problems in the RAW job history (before cleaning).

    Return a DataFrame with columns  check, employee_id, row_id, detail  and one row per problem:
      duplicate_row      a row identical to an EARLIER row in every column except row_id
                         (report the later copy, not the first one)
      legacy_department  department has leading/trailing spaces, or is a key of LEGACY_DEPARTMENTS
      future_dated       effective_date is after as_of
      missing_manager    manager_id is missing on a row with status Active and employee_type Regular,
                         except for employees in TOP_OF_HOUSE
    detail is free text that helps a person fix it (for example the action and date).
    An empty result still has the four columns.
    """
    raise NotImplementedError("TODO 7.1: find_issues")
