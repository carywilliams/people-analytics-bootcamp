# Lesson 4: HR data, point-in-time logic and headcount

**Project 1 · Headcount and turnover, done right**

Every people analytics question starts with "how many people did we have?" and the answer is harder than it looks. HR systems keep history, so a person's record changes over time, and the number depends on the date you ask about and who you decide counts. Get this wrong and every rate built on it (turnover, span of control, cost per head) is wrong too.

By the end you can:

- read an effective-dated HR extract and find the row in effect on any date
- state a headcount definition precisely, including who doesn't count
- tell a point-in-time number from a period number, and build a turnover rate from both
- write the SQL for headcount on a date

## Teach

### HR systems don't overwrite; they add rows

A CRM usually stores the current state of a customer. An HR system of record (HRIS) stores **effective-dated rows**: every hire, promotion, transfer, manager change and termination adds a row that takes effect on a date. Nothing is updated in place. Fernwood's `job_history` extract works this way:

| row_id | employee_id | effective_date | action | status | department |
|---|---|---|---|---|---|
| 1354 | E11354 | 2017-11-16 | Hire | Active | Engineering |
| 2013 | E11354 | 2023-04-06 | Manager Change | Active | Engineering |
| 2020 | E11354 | 2023-04-17 | Termination | Terminated | Engineering |
| 2429 | E11354 | 2023-08-24 | Rehire | Active | Engineering |

(Real rows from the course data, a few columns shown.) To know anything about this person on a date, you need **the row in effect on that date**.

### The rules for "in effect"

1. **A row is in effect from its effective date until the next row's effective date** (not including it). The latest row is in effect until further notice.
2. **Same-day rows: the later entry wins.** Two changes can share a date (a transfer and a correction). Fernwood's extract numbers rows as they're entered (`row_id`), so the higher `row_id` wins. Real systems call this a sequence number; it always exists in some form. Ignore it and your answer depends on how the file happened to be sorted.
3. **Future-dated rows aren't in effect yet.** An accepted offer starting next month, or a resignation with a last day in two weeks, is already in the system. As-of reporting has to ignore rows dated after the as-of date.
4. **Termination dates need a convention.** In this course the Termination row is effective the day *after* the last day worked, so someone whose last day is June 30 still counts on June 30. Systems differ; check yours and write it down.

The pattern, in words: *for each employee, take the latest row with effective_date on or before the date, ties broken by row_id; then look at its status.*

If you've counted active customers on a date from subscription start and end dates, this is the same problem with more columns.

### Who counts

**Headcount** is a definition, not a fact in the data. At Fernwood:

| Counted in headcount | Not counted |
|---|---|
| Regular employees, full and part time, status Active on the date | Contractors and interns (they're "workforce", reported separately) |
| People on their last day | People whose accepted offer starts after the date |
| | Anyone whose row in effect says Terminated |

**FTE** (full-time equivalent) counts capacity instead of people: two half-time employees are 2 headcount and 1.0 FTE. Finance often budgets in FTE; HR usually reports headcount. Ask which one before you pull a number.

Write the definition next to every number you publish. "Headcount (Regular employees, Active, as of Nov 30, 2026)" ends arguments before they start.

### Stocks and flows

| Kind | Measured | Examples |
|---|---|---|
| **Point in time** (stock) | On a date | Headcount, FTE, open requisitions, span of control |
| **Period** (flow) | Over a span of dates | Hires, separations, promotions, transfers |

Rates mix the two: a flow divided by a stock. Because the stock changes during the period, the usual denominator is **average headcount**:

```text
turnover rate = separations in the period / ((headcount at start + headcount at end) / 2)
```

"Start" in this course means the close of the day before the period begins. A month's turnover is often annualized to compare with yearly numbers, but one month of a small team times 12 is noise, not insight. Lesson 6 covers trailing-12-month turnover, voluntary vs involuntary, and regretted exits.

## Demonstrate

Each employee's row in effect on December 31, 2025, in SQL against `data/people.db`:

```sql
WITH ranked AS (
    SELECT employee_id, TRIM(department) AS department, job_level, status, employee_type,
           ROW_NUMBER() OVER (
               PARTITION BY employee_id                 -- restart the numbering for each person
               ORDER BY effective_date DESC, row_id DESC  -- latest first; later entry wins a tie
           ) AS rn
    FROM job_history
    WHERE effective_date <= '2025-12-31'                -- nothing dated after the as-of date
)
SELECT employee_id, department, job_level, status, employee_type
FROM ranked
WHERE rn = 1                                            -- one row per person: the one in effect
ORDER BY employee_id;
```

The first rows it returns are Fernwood's six executives, all Active Regulars in the Executive Office. Three things in this query come up in every HR analysis you'll write:

- `WHERE effective_date <= as_of` drops future-dated rows before ranking.
- `ROW_NUMBER() ... ORDER BY effective_date DESC, row_id DESC` picks one row per person, deterministically.
- `TRIM(department)` because the extract has `'Engineering '` with a trailing space in some old rows. Lesson 7 is about finding problems like that on purpose.

To turn this into headcount, you add the definition: filter to `status = 'Active'` and `employee_type = 'Regular'`, then count.

### Task 4.1: Work it by hand

*No setup needed. Answer in your review session.*

A tiny extract (E4 is half time, 0.5 FTE):

| row_id | employee | effective_date | action | type | status | department |
|---|---|---|---|---|---|---|
| 1 | E1 | 2024-01-15 | Hire | Regular | Active | Engineering |
| 2 | E1 | 2024-07-01 | Promotion | Regular | Active | Engineering |
| 3 | E1 | 2025-03-01 | Termination | Regular | Terminated | Engineering |
| 4 | E2 | 2024-02-01 | Hire | Regular | Active | Engineering |
| 6 | E2 | 2024-06-01 | Data Change | Regular | Active | Product |
| 5 | E2 | 2024-06-01 | Data Change | Regular | Active | Engineering |
| 7 | E3 | 2024-01-01 | Hire | Contractor | Active | Engineering |
| 8 | E3 | 2025-01-01 | Termination | Contractor | Terminated | Engineering |
| 9 | E4 | 2025-01-10 | Hire | Regular | Active | Product |
| 11 | E5 | 2023-05-01 | Hire | Regular | Active | Product |
| 12 | E5 | 2024-02-01 | Termination | Regular | Terminated | Product |
| 13 | E5 | 2024-09-01 | Rehire | Regular | Active | Product |

1. What's the headcount on March 31, 2024? Name the people.
2. What's the headcount on February 28, 2025, and what's the FTE?
3. On June 1, 2024, which department is E2 in? How do you know?
4. What was E1's last day worked, and in which month does E1's separation count?
5. Work out February 2025's turnover rate. Then annualize it. Why would you never put that annualized number in front of a leader?
6. Why doesn't E3 appear in headcount or turnover at all?
7. E5 left and came back. How many separations does E5 have in 2024? On June 30, 2025, what's E5's tenure, and what would you ask before answering?
8. A vice president messages: "How many people do we have?" Write the two or three clarifying questions you'd send back before pulling anything.

### Task 4.2: Headcount on a date in SQL (guided)

*Needs your dev setup (Lesson 1).*

Open `projects/p1-headcount-turnover/sql/l04_headcount_on_date.sql`, fill in every `____`, and check it from the project folder:

```powershell
py sql/check_sql.py l04_headcount_on_date
```

Predict the number before you run it: is June 30, 2026 headcount higher or lower than the 1,700 at December 31, 2025? Write your guess in your learning log, then compare.

### Task 4.3: Month-end headcount by department (independent)

*Needs your dev setup.*

Write `sql/l04_month_end_headcount.sql` from scratch: headcount at every month end from January to November 2026, by department, with the legacy department names cleaned up. The file's comments are the full spec. Check with `py sql/check_sql.py l04_month_end_headcount`.

Then, in your log: which department grew the most over 2026, and which shrank? Is the difference big enough to mention to a leader?

## Check yourself

<details><summary>1. Why can't you just filter job_history to status = 'Active' and count distinct employees?</summary>

Almost everyone who ever worked here has an Active row in their history. You'd count people who left years ago. You need the one row in effect on the date, then its status.
</details>

<details><summary>2. Someone's resignation is entered today with a last day three weeks out. Do they count in today's headcount?</summary>

Yes. Their Termination row is future-dated, so it isn't in effect yet. They'll stop counting the day after their last day.
</details>

<details><summary>3. What goes wrong if you ignore row_id on same-day rows?</summary>

The result depends on file order. Two runs on the same data can disagree, and nobody can explain why the number changed.
</details>

<details><summary>4. Headcount went from 100 to 120 during a quarter with 15 separations. What's the quarter's turnover rate?</summary>

15 / ((100 + 120) / 2) = 15 / 110 ≈ 13.6% for the quarter.
</details>

<details><summary>5. Finance says 1,709.5 and HR says 1,727 for the same date. Who's wrong?</summary>

Possibly nobody: 1,709.5 looks like FTE and 1,727 like headcount. Ask which definition each used before calling it an error.
</details>

## If you got stuck

- **Lost on "row in effect"?** Take E2 from the tiny table and draw a timeline: one bar per row, starting at its effective date and ending at the next. Then drop a pin on any date and read off the bar.
- **Counted E3 or E4 wrong?** Reread "Who counts". Contractors are excluded by type; E4 isn't hired until January 10, 2025.
- **Turnover math off?** Recompute the denominator first: headcount at the close of January 31 and at February 28.

## How this shows up in the job

Headcount is the number every other people metric divides by. A people analyst who can say exactly how it's defined, reproduce it on any date and explain why two reports differ is trusted with everything else. Most "the dashboard is wrong" messages turn out to be a definition question: contractors in or out, as of which date, headcount or FTE.

## Interview practice

1. **"How would you calculate headcount for a past date from an HR system?"** Strong: effective-dated rows; the latest row on or before the date with a sequence tie-break; ignore future-dated rows; filter by status and employee type per a written definition.
2. **"How do you calculate turnover?"** Strong: separations in the period over average headcount; say who counts as a separation, voluntary vs involuntary, and why monthly rates shouldn't be annualized for small teams.
3. **"Two reports show different headcounts. How do you figure out which is right?"** Strong: compare definitions first (date, employee types, headcount vs FTE, org scope), then reconcile person by person on the difference.

Truthful framing: these answers come from independent projects with synthetic HR data. Say so if asked. The bridge to your own experience is real: point-in-time counts and churn rates over customer records are the same logic. See the [interview guide](#/doc/interview).
