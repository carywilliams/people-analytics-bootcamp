# Diagnostic

The tracker starts empty. No level is recorded until there's evidence, and the diagnostic lab is the first evidence for Python and SQL, the two skills the role requires. Results decide how much time goes to fundamentals before the HR-specific work.

## How it works

- **Python half** (60 minutes, `diagnostic/tasks.py`): four plain-Python functions and two pandas ones. Tests say pass or fail.
- **SQL half** (60 minutes, `diagnostic/sql/q1.sql` to `q5.sql`): from GROUP BY to window functions over HR events. A checker says right or wrong without revealing the answer.
- **Read and explain** (in a review session): two code-reading questions and a reflection.

No AI tools and no copying. Unfinished items are data, not failure.

## What each item tells us

| Item | If it's solid | If it stalls |
|---|---|---|
| D1, D3 (active on a date, latest row) | Ready for point-in-time logic | Walk through Lesson 4's tiny table by hand first |
| D2 (tenure with Feb 29) | Comfortable with dates | Date drills before Lesson 6 |
| D4 (turnover rate) | The formula and edge cases are in place | Reread Lesson 4's stocks and flows |
| D5, D6 (pandas) | Ready for Lesson 5's TODOs | pandas drills folded into Lesson 5 |
| Q1, Q2 | Core SQL in place | SQL basics added before Lesson 4's tasks |
| Q3 (ROW_NUMBER) | Ready for headcount on a date in SQL | Window-function practice before Task 4.2 |
| Q4, Q5 (LAG, funnel rates) | Ready for Projects 2 and 6 | Worked examples first in those projects |

## Where the results go

The review session records each result in the [tracker](#/tracker) as evidence and adjusts the [roadmap](#/doc/roadmap) hours. Other skills get their first evidence in the projects that teach them.
