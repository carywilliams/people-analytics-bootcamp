"""Bug hunt 1 (Task 7.2). This headcount function has THREE bugs.

A teammate wrote it and the monthly number "looks about right". It isn't.
1. Run:  py -m pytest exercises -k bug01
2. Find each bug by reading the code and the failing test. No AI tools for the finding.
3. For each one, write a sentence in your learning log: what it does wrong, and what
   a leader would see in a report because of it.
4. Fix it with as small a change as you can.
"""
import pandas as pd


def headcount_on(jh: pd.DataFrame, as_of) -> int:
    as_of = pd.Timestamp(as_of)
    rows = jh[jh["effective_date"] < as_of]
    latest = rows.sort_values("effective_date", kind="stable").groupby("employee_id").tail(1)
    return int((latest["status"] == "Active").sum())
