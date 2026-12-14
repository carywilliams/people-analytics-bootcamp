# Lesson 5: Point-in-time logic in pandas

**Project 1 · Headcount and turnover, done right**

The role asks for working fluency in Python or R, and pandas is where that fluency shows: load, clean, join, group, export without looking up every method. This lesson builds the pandas you need for effective-dated data and has you write the three functions everything else in Project 1 depends on.

## Teach

### The handful of pandas moves that do most HR work

| Move | Code | Use |
|---|---|---|
| Filter rows | `df[df["status"] == "Active"]`, combine with `&` and `\|`, wrap each condition in parentheses | Who counts |
| Membership | `df["employee_type"].isin(["Regular"])` | Definitions with lists |
| Sort with tie-breaks | `df.sort_values(["employee_id", "effective_date", "row_id"])` | Make "latest" deterministic |
| Last row per group | `df.groupby("employee_id").tail(1)` (after sorting) | Row in effect |
| Next row's value | `df.groupby("employee_id")["effective_date"].shift(-1)` | End dates |
| Count by group | `df.groupby("department").size()` | Headcount by segment, returns a Series |
| Reset the index | `.reset_index(drop=True)` | Clean 0..n-1 index after filtering |
| Dates | `pd.Timestamp("2026-06-30")`, `df["d"] <= ts`, `ts - pd.Timedelta(days=1)` | Comparisons and offsets |

Two habits prevent most bugs:

- **Never modify the input.** Start functions with `out = df.copy()` if you add columns.
- **Sort explicitly before anything order-dependent.** pandas keeps file order unless told otherwise, and file order is not a business rule.

### Why `shift(-1)` gives end dates

Sorted by employee, date and row_id, each row's end date is the next row's effective date for the same person. `groupby("employee_id")["effective_date"].shift(-1)` does exactly that, and gives `NaT` (pandas' missing date) on each person's last row, meaning "still in effect".

With end dates you can ask "in effect on D?" as `effective_date <= D < end_date` (or `end_date` missing). That's how you'd join many dates at once, for example month ends.

## Demonstrate

Compensation is effective-dated too. Salary in effect on June 30, 2026 for every employee:

```python
import pandas as pd
from people.io import load

comp = load("compensation")
as_of = pd.Timestamp("2026-06-30")

in_effect = (
    comp[comp["effective_date"] <= as_of]                         # nothing dated after the as-of date
    .sort_values(["employee_id", "effective_date", "row_id"])     # oldest to newest; later entry last
    .groupby("employee_id")
    .tail(1)                                                      # each person's latest row on or before as_of
    .reset_index(drop=True)
)
print(len(in_effect), in_effect["base_salary"].median())
```

This returns salaries for everyone who has ever been paid, including people who left. To get **current employees'** salaries you'd join to the people who count on that date, which is what `snapshot` and `headcount` give you.

The `row_id` matters here too: 292 people got a merit increase and a promotion on the same April 1. The promotion was entered second, so its row has the higher `row_id` and the right salary. Sort without it and some of them come back with their pre-promotion pay.

For many dates at once, `pd.merge_asof` matches each row of one table to the latest row of another on or before its date. You won't need it for the TODOs, but it's the efficient tool for monthly series over large data.

## Practice

All three are in `projects/p1-headcount-turnover/people/pit.py`. The docstring is the spec; the tests check it. Run them from the project folder.

### Task 5.1: Implement with_end_dates

*Needs your dev setup. Write it yourself.*

```powershell
py -m pytest tests/test_pit.py -k end_dates
```

Four tests: next-row end dates, same-day ordering by row_id, not touching the input, and exactly one open row per employee in the full data.

### Task 5.2: Implement snapshot

*Needs your dev setup. Write it yourself.*

```powershell
py -m pytest tests/test_pit.py -k snapshot
```

Three tests, including the tie-break (rows 5 and 6 on the same date) and ignoring a future-dated termination.

### Task 5.3: Implement headcount

*Needs your dev setup. Write it yourself.*

```powershell
py -m pytest tests/test_pit.py
```

The hand-worked dates from Task 4.1 are tests now, plus exact full-data numbers. When everything passes, compare `headcount(clean_jh, "2026-06-30")` with your Task 4.2 SQL. They must match; if they don't, one of them has a bug.

## Check yourself

<details><summary>Why sort by row_id after effective_date, not before?</summary>

Date decides first; row_id only breaks ties between rows on the same date. Sorting by row_id first would let a late-entered correction for an old date beat a genuinely newer row.
</details>

<details><summary>headcount(jh, as_of, by="department") on the raw extract shows a department called "Pt Support". What happened?</summary>

An employee's row in effect is an old row with a legacy department name. Clean first (`clean_job_history`), and Lesson 7 has you report these instead of silently fixing them.
</details>

<details><summary>Why does fte() reuse snapshot instead of its own logic?</summary>

So headcount and FTE can never disagree about who counts. One definition, used everywhere.
</details>

## Interview practice

1. **"Walk me through how you'd compute monthly headcount in Python."** Strong: load with dates parsed, sort with a tie-break, take each person's row in effect at each month end, filter by the written definition, count; mention testing against hand-worked cases.
2. **"What pandas operations do you use most?"** Strong: specific ones with a reason (groupby with size/agg, sort_values with tie-breaks, merge with validate, shift for sequences), not a list of library names.
3. **"How do you make sure two analyses use the same definition?"** Strong: one function used by both, plus tests.
