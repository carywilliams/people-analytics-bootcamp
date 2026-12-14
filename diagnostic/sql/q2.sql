-- Q2 (CASE, HAVING, NULL-safe division)
-- Separations with last_day in 2025, by department, from terminations.
-- Columns: department, separations, voluntary, regretted, regretted_share
--   voluntary        = termination_type 'Voluntary'
--   regretted        = regretted = 'Y'
--   regretted_share  = regretted / voluntary, rounded to 3 places (NULL if voluntary is 0)
--   Careful: in SQLite 3 / 4 is 0. Why, and how do you avoid it?
-- Only departments with at least 10 separations. Order by separations, highest first,
-- then department A to Z.

