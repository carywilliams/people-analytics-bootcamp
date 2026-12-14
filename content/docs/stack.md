# Tech stack and setup

Free or low-cost tools only. Limits, prices and features change: check the official page before you rely on any of them.

## The stack

| Area | Tool | Cost | Used in | Notes |
|---|---|---|---|---|
| Language | Python 3.11+ with pandas | Free | All | `pytest` for tests; `statsmodels` from P2 for regression and survival |
| Database | SQLite | Free, built into Python | All | `data/people.db`; SQL here transfers to Redshift, BigQuery, Snowflake and SQL Server with small date-function changes |
| Spreadsheets | Excel or Google Sheets | Free (Sheets) | P3 | Finance lives in spreadsheets; the planning model is built where they can audit it |
| Dashboards | Power BI Desktop | Free, Windows | P7 | Row-level security roles are defined and tested in Desktop ("View as"); publishing to the Power BI service needs a work account and license |
| Data | `people_data/` | Free, in this repo | All | Synthetic HRIS, compensation, ratings, ATS and survey extracts; `py -m people_data` |
| Code | Git, GitHub, VS Code | Free | All | VS Code "SQLite Viewer" extension to browse the database |
| Study | NotebookLM | Free tier | All | Upload the `notebooklm/` files |

### Tools named in the role you won't install here

| Tool | What it is | How this course covers it |
|---|---|---|
| Tableau, QuickSight, QlikView, Looker | Other BI tools on the posting | P7 maps each Power BI concept (data model, measures, row-level security, refresh) to its Tableau and QuickSight equivalent. Looker Studio is a different product from Looker. |
| Qualtrics, Culture Amp | Engagement survey platforms | P5 works from a survey extract and uses their standard concepts: favorability, engagement index, eNPS, minimum group sizes |
| An HRIS (Workday, Oracle HCM and others) | System of record for people data | P1's effective-dated extract mirrors how these export history |
| Greenhouse | Applicant tracking system | P6's requisitions and applications follow the same shape |
| R | Alternative to Python | Accepted by the role; see the table below |

### pandas and R side by side

| Task | pandas | R (dplyr) |
|---|---|---|
| Filter | `df[df["status"] == "Active"]` | `filter(df, status == "Active")` |
| Sort | `df.sort_values(["id", "date"])` | `arrange(df, id, date)` |
| Group and count | `df.groupby("dept").size()` | `count(df, dept)` |
| Latest per group | `df.sort_values(...).groupby("id").tail(1)` | `df %>% group_by(id) %>% slice_max(date, n = 1)` |
| Next row's value | `groupby("id")["date"].shift(-1)` | `group_by(id) %>% mutate(end = lead(date))` |
| Join | `a.merge(b, on="id", how="left")` | `left_join(a, b, by = "id")` |

### What's simulated, and what isn't

| Real in this course | Simulated |
|---|---|
| Your Python, SQL and tests | The company and every person in it |
| Power BI Desktop dashboards and security roles | HRIS, ATS and survey platforms (extracts instead) |
| The analysis methods (point-in-time, turnover, regression, suppression) | The patterns in the data, planted so you can check your findings |

Never describe a simulated part as experience with a company's real people data.

## Setup requirements

**Before Project 1:** Windows PC, Python 3.11+, Git, VS Code with the Python and SQLite Viewer extensions, this repo cloned, a virtual environment, `pip install -r projects/p1-headcount-turnover/requirements.txt`, `py -m people_data` with the matching fingerprint.

**Before Project 2:** `pip install statsmodels`.

**Before Project 3:** Excel or a Google account for Sheets.

**Before Project 7:** Power BI Desktop (Microsoft Store or download).

**Never needed:** employer systems, employer data, or a paid plan.
