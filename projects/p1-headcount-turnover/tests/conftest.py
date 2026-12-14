"""Shared fixtures. Provided code.

`data` builds the full synthetic dataset once per test run (about 2 seconds) into a
temporary folder and loads it with people.io.load, exactly as your code will.
`tiny` is a hand-made job history small enough to check by hand; Lesson 4 uses it.
"""
from __future__ import annotations

import pandas as pd
import pytest

from people.io import load
from people_data import build_dataset
from people_data.__main__ import write_csvs

TINY_ROWS = [
    # row_id, employee_id, effective_date, action, employee_type, status, department, manager_id, fte, termination_type
    (1, "E1", "2024-01-15", "Hire", "Regular", "Active", "Engineering", "M1", 1.0, None),
    (2, "E1", "2024-07-01", "Promotion", "Regular", "Active", "Engineering", "M1", 1.0, None),
    (3, "E1", "2025-03-01", "Termination", "Regular", "Terminated", "Engineering", "M1", 1.0, "Voluntary"),
    (4, "E2", "2024-02-01", "Hire", "Regular", "Active", "Engineering", "M1", 1.0, None),
    (6, "E2", "2024-06-01", "Data Change", "Regular", "Active", "Product", "M1", 1.0, None),
    (5, "E2", "2024-06-01", "Data Change", "Regular", "Active", "Engineering", "M1", 1.0, None),
    (7, "E3", "2024-01-01", "Hire", "Contractor", "Active", "Engineering", "M1", 1.0, None),
    (8, "E3", "2025-01-01", "Termination", "Contractor", "Terminated", "Engineering", "M1", 1.0, "End of contract"),
    (9, "E4", "2025-01-10", "Hire", "Regular", "Active", "Product", "M1", 0.5, None),
    (10, "E4", "2027-01-01", "Termination", "Regular", "Terminated", "Product", "M1", 0.5, "Voluntary"),
    (11, "E5", "2023-05-01", "Hire", "Regular", "Active", "Product", "M1", 1.0, None),
    (12, "E5", "2024-02-01", "Termination", "Regular", "Terminated", "Product", "M1", 1.0, "Involuntary"),
    (13, "E5", "2024-09-01", "Rehire", "Regular", "Active", "Product", "M1", 1.0, None),
    (14, "E6", "2024-06-03", "Hire", "Intern", "Active", "Engineering", "M1", 1.0, None),
    (15, "E6", "2024-08-17", "Termination", "Intern", "Terminated", "Engineering", "M1", 1.0, "End of internship"),
]


@pytest.fixture(scope="session")
def raw_dir(tmp_path_factory):
    out = tmp_path_factory.mktemp("people_data")
    write_csvs(build_dataset(), out)
    return out


@pytest.fixture(scope="session")
def job_history(raw_dir) -> pd.DataFrame:
    return load("job_history", raw_dir)


@pytest.fixture(scope="session")
def clean_jh(job_history) -> pd.DataFrame:
    from people.quality import clean_job_history
    return clean_job_history(job_history)


@pytest.fixture
def tiny() -> pd.DataFrame:
    cols = ["row_id", "employee_id", "effective_date", "action", "employee_type", "status", "department",
            "manager_id", "fte", "termination_type"]
    df = pd.DataFrame(TINY_ROWS, columns=cols)
    df["effective_date"] = pd.to_datetime(df["effective_date"])
    return df
