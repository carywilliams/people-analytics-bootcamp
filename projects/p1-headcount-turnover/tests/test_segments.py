"""Tests for turnover_by (Lesson 8).   py -m pytest tests/test_segments.py"""
from __future__ import annotations

import math

import pytest

from people.segments import turnover_by

COLS = ["department", "hc_start", "hc_end", "avg_headcount", "separations", "suppressed", "rate", "rate_low", "rate_high"]


def test_turnover_by_hand(tiny):
    out = turnover_by(tiny, "2024-01-01", "2024-12-31", min_n=1)
    assert list(out.columns) == COLS
    first, last = out.iloc[0], out.iloc[-1]
    assert first["department"] == "Product" and first["separations"] == 1
    assert first["rate"] == pytest.approx(1 / 1.5)
    assert last["department"] == "Engineering" and bool(last["suppressed"]) and math.isnan(last["rate"])


def test_turnover_by_department_full(clean_jh):
    out = turnover_by(clean_jh, "2025-12-01", "2026-11-30")
    top = out.iloc[0]
    assert top["department"] == "Patient Support" and top["separations"] == 59
    assert top["rate"] == pytest.approx(0.2355, abs=1e-4)
    assert top["rate_low"] < top["rate"] < top["rate_high"]


def test_small_groups_are_suppressed(clean_jh):
    out = turnover_by(clean_jh, "2025-12-01", "2026-11-30", min_n=10)
    last = out.iloc[-1]
    assert last["department"] == "Executive Office" and bool(last["suppressed"]) and math.isnan(last["rate"])
