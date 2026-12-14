-- Task 4.2 (guided): headcount on one date, in SQL.
--
-- Fill in every ____ . Each blank is something from Lesson 4's Demonstrate section.
-- Check it:  py sql/check_sql.py l04_headcount_on_date     (from the project folder)
--
-- The idea: for each employee, keep the row in effect on the date (their latest row
-- on or before it, ties broken by row_id), then count the ones that are Active Regulars.

WITH params AS (
    SELECT '2026-06-30' AS as_of          -- dates are stored as 'YYYY-MM-DD' text, so they compare correctly
),
in_effect AS (
    SELECT j.*,
           ROW_NUMBER() OVER (
               PARTITION BY ____
               ORDER BY effective_date DESC, ____ DESC
           ) AS rn
    FROM job_history AS j, params AS p
    WHERE j.effective_date ____ p.as_of
)
SELECT COUNT(*) AS headcount
FROM in_effect
WHERE rn = ____
  AND status = '____'
  AND employee_type = '____';
