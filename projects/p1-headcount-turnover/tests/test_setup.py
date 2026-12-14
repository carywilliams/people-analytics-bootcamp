"""Task 1.4: these pass before you write any code. If they fail, fix your setup first.

    py -m pytest tests/test_setup.py
"""
from __future__ import annotations

import pandas as pd

from people_data.__main__ import fingerprint

EXPECTED_FINGERPRINT = "bafc44307cf1"


def test_data_builds_identically(raw_dir):
    assert fingerprint(raw_dir) == EXPECTED_FINGERPRINT, "your data differs from the course's; tell your reviewer"


def test_loader_parses_dates(job_history):
    assert pd.api.types.is_datetime64_any_dtype(job_history["effective_date"])
    assert len(job_history) > 6000


def test_pandas_is_recent_enough():
    major = int(pd.__version__.split(".")[0])
    assert major >= 2
