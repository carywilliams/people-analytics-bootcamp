"""Tests for find_issues (Lesson 7).   py -m pytest tests/test_quality.py"""
from __future__ import annotations

from people.quality import find_issues


def test_find_issues_tiny(tiny):
    out = find_issues(tiny, "2025-06-30")
    assert list(out.columns) == ["check", "employee_id", "row_id", "detail"]
    assert out[["check", "employee_id", "row_id"]].values.tolist() == [["future_dated", "E4", 10]]


def test_find_issues_empty_still_has_columns(tiny):
    out = find_issues(tiny[tiny["employee_id"] == "E1"], "2026-01-01")
    assert len(out) == 0 and list(out.columns) == ["check", "employee_id", "row_id", "detail"]


def test_find_issues_full_extract(job_history):
    counts = find_issues(job_history, "2026-11-30")["check"].value_counts().to_dict()
    assert counts == {"legacy_department": 50, "future_dated": 28, "missing_manager": 25, "duplicate_row": 19}
