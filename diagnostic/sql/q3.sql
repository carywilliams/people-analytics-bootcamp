-- Q3 (window functions: ROW_NUMBER)
-- Each current employee's latest base salary (compensation rows effective on or before
-- '2026-11-30'; two rows on the same date happen when a merit increase and a promotion
-- land on April 1: the higher row_id was entered later and wins), then the average by job level.
-- Columns: job_level, employees, avg_salary (rounded to a whole number)
-- Only employees in employees_current. Order by job_level.

