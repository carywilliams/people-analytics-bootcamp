# Coverage matrix

Every skill the role calls for, where it's taught (**T**) and where you apply it again (**A**).

| Skill | P0 | P1 | P2 | P3 | P4 | P5 | P6 | P7 | Cap |
|---|---|---|---|---|---|---|---|---|---|
| HR metrics and definitions | | **T** | A | A | A | A | A | A | A |
| Point-in-time (effective-dated) logic | | **T** | A | A | A | A | A | A | A |
| SQL for HR analytics | A | **T** | A | A | A | A | A | A | A |
| Python (pandas) for analysis | A | **T** | A | A | A | A | A | A | A |
| Attrition and retention analysis | | **T** | **T** | | | A | A | A | A |
| Workforce planning and headcount vs budget | | | | **T** | | | | A | A |
| Compensation analytics | | | A | | **T** | | | | A |
| Pay equity analysis | | | | | **T** | | | | A |
| Performance analytics | | | A | | A | **T** | | | A |
| Engagement survey analytics | | | | | | **T** | | A | A |
| Recruiting analytics | | | A | A | | | **T** | A | A |
| Dashboards and self-service BI | | | | | | | | **T** | A |
| Reporting automation | | | | | | | | **T** | A |
| Confidentiality, access and small-group suppression | **T** | **T** | A | | A | A | | A | A |
| Data quality and joining HR sources | | **T** | A | A | A | A | **T** | A | A |
| Statistics for people data | | **T** | **T** | | A | A | | | A |
| Storytelling for leadership | | **T** | A | A | A | A | A | A | A |
| Stakeholder intake and metric definitions | | **T** | | A | | | | A | A |

## Practices: essential or optional

"Essential" means you'll use it here and should be able to explain it in an interview. "Optional" means know what it is.

| Practice | Level | Where |
|---|---|---|
| Written metric definitions, next to every number | Essential | Lesson 4 onward, [definitions](#/doc/definitions) |
| Point-in-time joins with a sequence tie-break | Essential | Lessons 4, 5 |
| Data quality checks before analysis, reported to system owners | Essential | Lesson 7 |
| Minimum group size and differencing checks | Essential | Lesson 8, P5, P7 |
| Role-based access (row-level security) | Essential | P7 |
| Never real people data in AI tools or personal projects | Essential | Lesson 3 |
| Automated tests for metric logic | Essential | Project 1 onward |
| Git and small commits | Essential | All |
| Virtual environments and pinned dependencies | Essential | Lesson 1 |
| Reproducible builds (seeded data, one command) | Essential | Lesson 1, P7 |
| Restatement tracking for published numbers | Essential to explain | Lesson 7, P7 |
| Spreadsheet models Finance can audit | Essential | P3 |
| Regression and survival analysis | Essential to explain, light hands-on | P2, P4 |
| Scheduling (Task Scheduler, cron, Power BI refresh) | Essential to explain | P7 |
| R (tidyverse) instead of Python | Optional | The role accepts either; a pandas-to-dplyr table is in the [stack doc](#/doc/stack) |
| Orchestration (Airflow, dbt) | Optional | Mentioned in P7 |
| Cloud warehouses (Redshift, BigQuery, Snowflake) | Optional | SQL here transfers; differences noted in the stack doc |
