"""Tests for diagnostic/tasks.py. Failing is expected until you write each function."""
from __future__ import annotations

from datetime import date

import pytest

from diagnostic.tasks import active_on, avg_salary_by_department, latest_by_employee, reason_share, tenure_years, \
    turnover_rate

RECORDS = [
    {"employee_id": "E3", "start": "2024-03-01", "end": None},
    {"employee_id": "E1", "start": "2024-01-15", "end": "2025-02-28"},
    {"employee_id": "E2", "start": "2025-03-01", "end": None},
    {"employee_id": "E4", "start": "2023-05-01", "end": "2024-01-31"},
]


@pytest.mark.parametrize("day, want", [
    ("2025-02-28", ["E1", "E3"]),
    ("2025-03-01", ["E2", "E3"]),
    ("2024-01-31", ["E1", "E4"]),
    ("2023-01-01", []),
])
def test_d1_active_on(day, want):
    assert active_on(RECORDS, day) == want


@pytest.mark.parametrize("hire, as_of, want", [
    (date(2023, 12, 1), date(2026, 11, 30), 2),
    (date(2023, 12, 1), date(2026, 12, 1), 3),
    (date(2024, 2, 29), date(2025, 2, 28), 0),
    (date(2024, 2, 29), date(2025, 3, 1), 1),
    (date(2026, 11, 30), date(2026, 11, 30), 0),
])
def test_d2_tenure_years(hire, as_of, want):
    assert tenure_years(hire, as_of) == want


def test_d3_latest_by_employee():
    rows = [
        {"employee_id": "E2", "effective_date": "2024-06-01", "row_id": 6, "dept": "Product"},
        {"employee_id": "E1", "effective_date": "2024-07-01", "row_id": 2, "dept": "Engineering"},
        {"employee_id": "E2", "effective_date": "2024-06-01", "row_id": 5, "dept": "Engineering"},
        {"employee_id": "E1", "effective_date": "2024-01-15", "row_id": 1, "dept": "Engineering"},
        {"employee_id": "E2", "effective_date": "2024-02-01", "row_id": 4, "dept": "Engineering"},
    ]
    out = latest_by_employee(rows)
    assert [(r["employee_id"], r["row_id"]) for r in out] == [("E1", 2), ("E2", 6)]


def test_d4_turnover_rate():
    assert turnover_rate(10, 90, 110) == 0.1
    assert turnover_rate(3, 40, 41) == 0.0741
    assert turnover_rate(0, 0, 0) is None


def test_d5_avg_salary_by_department():
    pd = pytest.importorskip("pandas")
    df = pd.DataFrame({"employee_id": ["E1", "E2", "E3", "E4", "E5"],
                       "department": ["Finance", "Engineering", "Finance", "Engineering", "People"],
                       "base_salary": [90000, 150000, 81000, 140001, 70000]})
    out = avg_salary_by_department(df)
    assert list(out.columns) == ["department", "employees", "avg_salary"]
    assert out.values.tolist() == [["Engineering", 2, 145000], ["Finance", 2, 85500], ["People", 1, 70000]]
    assert list(out.index) == [0, 1, 2]


def test_d6_reason_share():
    pd = pytest.importorskip("pandas")
    df = pd.DataFrame({"termination_type": ["Voluntary"] * 4 + ["Involuntary"] * 2,
                       "termination_reason": ["Compensation", "Relocation", "Compensation", "Personal",
                                              "Performance", "Performance"]})
    out = reason_share(df)
    assert list(out.columns) == ["termination_type", "termination_reason", "count", "share"]
    assert out.values.tolist()[:2] == [["Involuntary", "Performance", 2, 1.0], ["Voluntary", "Compensation", 2, 0.5]]
    assert out["share"].tolist()[2:] == [0.25, 0.25]
