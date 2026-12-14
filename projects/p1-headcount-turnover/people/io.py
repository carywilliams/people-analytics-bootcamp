"""Load the course's HR extracts. Provided code.

Build the data first, from the repo folder:  py -m people_data
That writes data/raw/*.csv, which these functions read.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "data" / "raw"

DATE_COLUMNS = {
    "job_history": ["effective_date"],
    "workers": ["original_hire_date", "most_recent_hire_date", "termination_date"],
    "compensation": ["effective_date"],
    "performance": ["completed_date"],
    "requisitions": ["opened_date", "closed_date", "start_date"],
    "applications": ["applied_date", "screen_date", "hm_interview_date", "onsite_date", "offer_date", "decision_date"],
}


def load(name: str, raw_dir: str | Path | None = None) -> pd.DataFrame:
    """Read one extract, with its date columns parsed as dates."""
    path = Path(raw_dir or RAW) / f"{name}.csv"
    if not path.exists():
        raise FileNotFoundError(f"{path} not found. Run  py -m people_data  from the repo folder first.")
    return pd.read_csv(path, parse_dates=DATE_COLUMNS.get(name, []))
