"""Tests for people/turnover.py (Lesson 6).   py -m pytest tests/test_turnover.py"""
from __future__ import annotations

import math

import pandas as pd
import pytest

from people.turnover import cohort_retention, monthly_turnover, separations, ttm_turnover

# ---------------- Task 6.1: separations ----------------


def test_separation_counts_on_the_last_day_worked(tiny):
    jan = separations(tiny, "2024-01-01", "2024-01-31")
    assert list(jan["employee_id"]) == ["E5"]
    assert jan["last_day"].iloc[0] == pd.Timestamp("2024-01-31")


def test_separation_only_regular_employees(tiny):
    assert len(separations(tiny, "2024-12-01", "2024-12-31")) == 0, "a contract ending isn't turnover"
    assert len(separations(tiny, "2024-08-01", "2024-08-31")) == 0, "an internship ending isn't turnover"


def test_separations_full_year(clean_jh):
    assert len(separations(clean_jh, "2025-01-01", "2025-12-31")) == 316


# ---------------- Task 6.2: monthly_turnover ----------------


def test_monthly_turnover_by_hand(tiny):
    row = monthly_turnover(tiny, "2025-02", "2025-02").iloc[0]
    assert (row["hc_start"], row["hc_end"], row["separations"]) == (4, 4, 1)
    assert row["avg_headcount"] == 4
    assert row["turnover_rate"] == 0.25
    assert (row["voluntary"], row["involuntary"]) == (1, 0)


def test_monthly_turnover_columns(tiny):
    cols = ["month", "hc_start", "hc_end", "avg_headcount", "separations", "voluntary", "involuntary",
            "turnover_rate", "voluntary_rate"]
    out = monthly_turnover(tiny, "2024-01", "2024-03")
    assert list(out.columns) == cols
    assert list(out["month"]) == ["2024-01", "2024-02", "2024-03"]


def test_restructuring_month(clean_jh):
    row = monthly_turnover(clean_jh, "2025-06", "2025-06").iloc[0]
    assert (row["hc_start"], row["hc_end"]) == (1679, 1670)
    assert (row["separations"], row["voluntary"], row["involuntary"]) == (38, 13, 25)


def test_trailing_twelve_months(clean_jh):
    got = ttm_turnover(clean_jh, "2026-11")
    assert got["separations"] == 265
    assert got["turnover_rate"] == pytest.approx(0.1555, abs=1e-4)


# ---------------- Task 6.3: cohort_retention ----------------


def test_cohort_retention_by_hand(tiny):
    out = cohort_retention(tiny, "2025-06-30").set_index("cohort")
    assert list(out.index) == ["2023Q2", "2024Q1", "2024Q3", "2025Q1"]
    assert out.loc["2024Q1", "hires"] == 2 and out.loc["2024Q1", "retention_365"] == 1.0
    assert out.loc["2023Q2", "retention_365"] == 0.0, "E5 left before their first anniversary"
    assert math.isnan(out.loc["2024Q3", "retention_365"]), "can't know yet"
    assert out.loc["2025Q1", "retention_90"] == 1.0 and math.isnan(out.loc["2025Q1", "retention_180"])


def test_cohort_retention_full_data(clean_jh):
    out = cohort_retention(clean_jh, "2026-11-30").set_index("cohort")
    assert out.loc["2024Q1", "hires"] == 94
    assert out.loc["2024Q1", "retention_365"] == pytest.approx(0.8191, abs=1e-4)
    assert math.isnan(out.loc["2026Q4", "retention_90"])
