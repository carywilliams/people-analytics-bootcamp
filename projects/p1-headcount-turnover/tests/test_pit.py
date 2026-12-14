"""Tests for people/pit.py (Lesson 5).   py -m pytest tests/test_pit.py"""
from __future__ import annotations

import pandas as pd
import pytest

from people.pit import fte, headcount, monthly_headcount, snapshot, with_end_dates

# ---------------- Task 5.1: with_end_dates ----------------


def test_end_dates_follow_the_next_row(tiny):
    out = with_end_dates(tiny)
    e1 = out[out["employee_id"] == "E1"]
    assert list(e1["end_date"].iloc[:2]) == [pd.Timestamp("2024-07-01"), pd.Timestamp("2025-03-01")]
    assert pd.isna(e1["end_date"].iloc[-1]), "the latest row has no end"


def test_end_dates_use_row_id_for_same_day_rows(tiny):
    e2 = with_end_dates(tiny).query("employee_id == 'E2'")
    assert list(e2["row_id"]) == [4, 5, 6], "sort by employee, date, then row_id"
    assert e2["end_date"].iloc[1] == pd.Timestamp("2024-06-01")


def test_end_dates_do_not_touch_the_input(tiny):
    before = tiny.copy()
    out = with_end_dates(tiny)
    pd.testing.assert_frame_equal(tiny, before)
    assert list(out.index) == list(range(len(out)))


def test_end_dates_one_open_row_per_employee(clean_jh):
    out = with_end_dates(clean_jh)
    assert out["end_date"].isna().sum() == clean_jh["employee_id"].nunique()


# ---------------- Task 5.2: snapshot ----------------


def test_snapshot_picks_the_row_in_effect(tiny):
    snap = snapshot(tiny, "2024-06-01").set_index("employee_id")
    assert snap.loc["E2", "row_id"] == 6, "same date: the higher row_id wins"
    assert snap.loc["E1", "action"] == "Hire"
    assert "E4" not in snap.index, "E4 wasn't hired yet"


def test_snapshot_ignores_future_rows(tiny):
    snap = snapshot(tiny, "2025-06-30").set_index("employee_id")
    assert snap.loc["E4", "status"] == "Active", "the 2027 termination isn't in effect yet"


def test_snapshot_has_one_row_per_employee(clean_jh):
    snap = snapshot(clean_jh, "2026-11-30")
    assert snap["employee_id"].is_unique
    assert len(snap) == 3213


# ---------------- Task 5.3: headcount ----------------


@pytest.mark.parametrize("day, want", [
    ("2024-03-31", 2),   # E5 left on Jan 31
    ("2024-09-30", 3),   # E5 rehired Sep 1; the intern and the contractor don't count
    ("2025-02-28", 4),   # E1's last day: still counted
    ("2025-03-01", 3),   # E1 gone
])
def test_headcount_by_hand(tiny, day, want):
    assert headcount(tiny, day) == want


def test_headcount_by_department(tiny):
    got = headcount(tiny, "2024-06-01", by="department")
    assert isinstance(got, pd.Series)
    assert got.to_dict() == {"Engineering": 1, "Product": 1}


def test_fte_counts_part_time_as_half(tiny):
    assert fte(tiny, "2025-02-28") == 3.5


def test_headcount_full_data(clean_jh):
    assert headcount(clean_jh, "2026-11-30") == 1727
    assert headcount(clean_jh, "2025-06-30") == 1670
    assert headcount(clean_jh, "2026-11-30", by="department")["Patient Support"] == 256
    assert fte(clean_jh, "2026-11-30") == 1709.5


def test_monthly_headcount_2026(clean_jh):
    got = monthly_headcount(clean_jh, "2026-01", "2026-11")["headcount"].tolist()
    assert got == [1688, 1684, 1703, 1692, 1696, 1701, 1716, 1724, 1721, 1719, 1727]
