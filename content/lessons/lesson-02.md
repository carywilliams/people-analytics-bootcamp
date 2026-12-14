# Lesson 2: Diagnostic lab

**Project 0 · Foundations**

The [tracker](#/tracker) starts empty: no level is recorded without evidence. This lab is the first evidence for Python and SQL. The role calls for fluency in Python (or R) plus SQL, so this decides how much time goes to fundamentals before the HR-specific work.

Rules, so the result means something:

- **No AI tools and no copying from the internet.** The official Python, pandas and SQLite docs are fine.
- **Time-box each half to 60 minutes.** Unfinished items are information, not failure.
- **Keep notes:** roughly how long each item took and where you got stuck.

### Task 2.1: Python half

*Needs your dev setup.*

Open `diagnostic/tasks.py`. Six functions, each with its spec in the docstring:

| # | Function | What it measures |
|---|---|---|
| D1 | `active_on` | loops, comparisons, None |
| D2 | `tenure_years` | dates and an edge case (Feb 29) |
| D3 | `latest_by_employee` | "latest row wins", the core HR pattern |
| D4 | `turnover_rate` | the formula, and not dividing by zero |
| D5 | `avg_salary_by_department` | pandas groupby and aggregation |
| D6 | `reason_share` | pandas shares within groups |

From the repo folder, venv active:

```powershell
py -m pytest diagnostic -k d1     # one at a time
py -m pytest diagnostic           # all
```

### Task 2.2: SQL half

*Needs your dev setup.*

```powershell
py diagnostic/sql/build_db.py
```

That builds `diagnostic/sql/people_diag.db` with ready-made tables (`employees_current`, `terminations`, `job_history`, `compensation`, `applications`, `requisitions`). Each of `q1.sql` to `q5.sql` holds a question as comments. Write your query under the comments, then:

```powershell
py diagnostic/sql/check_sql.py        # all five
py diagnostic/sql/check_sql.py q3     # one
```

The checker says right or wrong without showing the answer.

| Q | Skill |
|---|---|
| Q1 | GROUP BY, ORDER BY |
| Q2 | CASE, HAVING, NULL-safe division, the integer-division trap |
| Q3 | ROW_NUMBER: latest salary per person |
| Q4 | LAG over events, date arithmetic |
| Q5 | funnel rates, HAVING |

### Task 2.3: Read and explain

*No setup needed. Answer in your review session.*

1. What does this print, and is it the right answer to "average salary of current employees"? Why or why not?

   ```python
   import pandas as pd
   comp = pd.DataFrame({"employee_id": ["E1", "E1", "E2"],
                        "base_salary": [80000, 84000, 100000]})
   print(comp["base_salary"].mean())
   ```

2. This query is meant to show turnover by department for 2025. Name two things wrong with it.

   ```sql
   SELECT department, COUNT(*) * 1.0 / (SELECT COUNT(*) FROM employees_current) AS turnover
   FROM terminations
   GROUP BY department;
   ```

3. Which items took longest, and what was missing: syntax, the concept, or knowing which tool to reach for?

## What happens next

| Result | Plan |
|---|---|
| D1 to D4 done, D5 or D6 stalled | pandas drills are folded into Lesson 5 before its TODOs |
| D1 to D4 stalled on syntax | 2 to 3 hours of Python basics first; the HR code assumes loops, dicts and functions without lookup |
| Q1 to Q3 right, Q4 or Q5 missed | Window-function practice is added to Lesson 4's independent task |
| Everything solid | Straight through Project 1 at the normal pace |

The tracker's "Assessed" column changes only after a review, never from ticking a box.
