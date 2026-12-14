-- Q4 (LAG and date math)
-- How long do people wait between moves up? Look at job_history rows whose action is
-- 'Hire', 'Rehire' or 'Promotion', per employee in date order (then row_id).
-- For each Promotion effective in 2025 or 2026, take the days since that employee's
-- previous Hire, Rehire or Promotion row.
-- Columns: promotions (how many you measured), avg_days (rounded to a whole number)
-- One row. SQLite date math: julianday(later) - julianday(earlier) = days.

