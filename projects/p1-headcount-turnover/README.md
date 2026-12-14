# Project 1: Headcount and turnover, done right

An independent learning project on synthetic HR data for a fictional company (Fernwood Health). Nothing here comes from a real employer, employee or candidate.

## Problem

Three teams report three different headcounts, and the attrition number in the board deck doesn't match Finance's. Fernwood needs one definition of headcount and turnover, applied the same way on any date, from its HR system's effective-dated extract, with data problems found and reported instead of patched by hand.

## What it does

- Finds the row in effect for every employee on any date: latest effective date on or before it, same-day ties broken by entry sequence, future-dated rows ignored
- Counts headcount and FTE by a written definition (Regular employees only; contractors and interns reported separately)
- Builds monthly and trailing-12-month turnover on average headcount, with voluntary, involuntary and regretted splits
- Measures hire-cohort retention at 90, 180 and 365 days, leaving out what can't be known yet
- Checks the raw extract for duplicates, legacy codes, future-dated rows and missing managers
- Compares segments with minimum group sizes and 95% intervals
- Does headcount in SQL too, so the two can be checked against each other

## How it fits together

```mermaid
flowchart LR
    G[people_data<br/>synthetic HRIS extract] --> RAW[(data/raw/job_history.csv<br/>data/people.db)]
    RAW --> Q[quality.py<br/>find_issues · clean_job_history]
    Q --> PIT[pit.py<br/>with_end_dates · snapshot · headcount · fte]
    PIT --> T[turnover.py<br/>separations · monthly · TTM · cohorts]
    T --> S[segments.py<br/>turnover_by · suppression · intervals]
    RAW --> SQL[sql/*.sql<br/>headcount in SQL]
    S --> B[BRIEF.md · DEFINITIONS.md]
```

| File | Role | Written by |
|---|---|---|
| `people/io.py`, `pit.fte`, `pit.monthly_headcount`, `turnover.ttm_turnover`, `quality.clean_job_history`, `segments.wilson` | Loading and helpers | Provided |
| `people/pit.py` | Point-in-time logic | `with_end_dates`, `snapshot`, `headcount` written in Tasks 5.1 to 5.3 |
| `people/turnover.py` | Turnover and retention | `separations`, `monthly_turnover`, `cohort_retention` written in Tasks 6.1 to 6.3 |
| `people/quality.py` | Quality checks | `find_issues` written in Task 7.1 |
| `people/segments.py` | Segment comparisons | `turnover_by` written in Task 8.1 |
| `sql/l04_*.sql` | Headcount in SQL | Tasks 4.2 and 4.3 |
| `../../people_data/` | The synthetic data generator | Provided |

## Run it

From the repo folder, virtual environment active:

```powershell
py -m pip install -r projects\p1-headcount-turnover\requirements.txt
py -m people_data                     # builds data\raw\ and data\people.db
cd projects\p1-headcount-turnover
py -m pytest                          # the test suite
py sql/check_sql.py                   # the SQL tasks
```

## Sample input and output

Effective-dated rows for one employee (a few columns):

| row_id | employee_id | effective_date | action | status | department |
|---|---|---|---|---|---|
| 1354 | E11354 | 2017-11-16 | Hire | Active | Engineering |
| 2013 | E11354 | 2023-04-06 | Manager Change | Active | Engineering |
| 2020 | E11354 | 2023-04-17 | Termination | Terminated | Engineering |
| 2429 | E11354 | 2023-08-24 | Rehire | Active | Engineering |

Monthly turnover output for June 2025:

| month | hc_start | hc_end | avg_headcount | separations | voluntary | involuntary | turnover_rate |
|---|---|---|---|---|---|---|---|
| 2025-06 | 1679 | 1670 | 1674.5 | 38 | 13 | 25 | 0.0227 |

## Testing

| Suite | Covers |
|---|---|
| `tests/test_setup.py` | The data builds identically (fingerprint), dates parse; passes before any TODO |
| `tests/test_pit.py` | End dates, same-day tie-breaks, future-dated rows, headcount by hand and on the full data, FTE |
| `tests/test_turnover.py` | Separation dating, who counts, monthly and TTM turnover, the June 2025 spike, cohort retention |
| `tests/test_quality.py` | Every check on a tiny table and on the full extract |
| `tests/test_segments.py` | Suppression, intervals, sort order |
| `exercises/` | Two bug hunts |

Hand-made fixtures (`tests/conftest.py`) make every rule checkable by hand; full-data tests pin exact numbers.

## Your sections (Task 9.2)

*Written in my own words after finishing the project.*

### Test results

*Paste the final `py -m pytest` summary.*

### Definitions

*Link to DEFINITIONS.md and summarize the choices that matter most.*

### Privacy and access

*What's suppressed, what's never shown, who should see what.*

### Limitations

*What's simulated, what a real HRIS would add, what you'd not trust yet.*

### What I'd do next

*Two or three concrete improvements.*
