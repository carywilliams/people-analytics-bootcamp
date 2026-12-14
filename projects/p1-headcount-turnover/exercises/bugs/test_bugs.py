"""Tests for the bug hunts. They FAIL until you fix the bugs.

    py -m pytest exercises -k bug01
    py -m pytest exercises -k bug02
"""
from __future__ import annotations

import pandas as pd
import pytest

from exercises.bugs.bug01_headcount import headcount_on
from exercises.bugs.bug02_turnover import annualize, turnover_rate


def test_bug01_counts_changes_effective_on_the_day(tiny):
    assert headcount_on(tiny, "2025-01-10") == 4, "E4 starts on Jan 10 and counts that day"


def test_bug01_same_day_rows(tiny):
    rows = tiny[tiny["employee_id"] == "E2"].copy()
    late = rows[rows["row_id"] == 6].copy()
    late["row_id"], late["status"] = 99, "Terminated"
    late["action"] = "Termination"
    test = pd.concat([late, rows])  # the later entry appears first in the extract
    assert headcount_on(test, "2024-06-01") == 0, "row 99 was entered last, so it's the one in effect"


def test_bug01_counts_only_headcount_types(tiny):
    assert headcount_on(tiny, "2024-07-01") == 2, "interns and contractors aren't headcount"


def test_bug02_uses_average_headcount():
    assert turnover_rate(10, 90, 110) == pytest.approx(0.10)


def test_bug02_annualizes_by_the_months_measured():
    assert annualize(0.06, 6) == pytest.approx(0.12)
    assert annualize(0.015, 1) == pytest.approx(0.18)
