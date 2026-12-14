# Metric definitions

The definitions this course uses. Every number you publish should point to one of these lines. Companies differ on details; what matters is that yours are written down and applied the same way every time.

## Workforce

| Metric | Definition | Formula or rule |
|---|---|---|
| Headcount | Regular employees (full and part time) whose row in effect on the date is Active | Count of people on a date |
| FTE | Full-time equivalents for the same people | Sum of `fte` (a half-time employee = 0.5) |
| Workforce | Headcount plus contractors and interns | Report separately from headcount |
| Row in effect | Latest row with effective date on or before the date; same-day ties go to the higher sequence (`row_id`) | Ignore rows dated after the date |
| Span of control | Direct reports per people manager | Count of headcount by `manager_id` on a date |
| Hire / Rehire | A Regular employee's Hire or Rehire row | Counted on the effective date |

## Turnover and retention

| Metric | Definition | Formula or rule |
|---|---|---|
| Separation | A Regular employee's Termination | Counted on the last day worked (effective date minus one day) |
| Voluntary / involuntary | Employee's choice / company's decision | From `termination_type` |
| Regretted | A voluntary separation the company wanted to keep | From `regretted` = Y |
| Average headcount | Mean of headcount at the start and end of the period | Start = close of the day before the period |
| Turnover rate (period) | Separations / average headcount | Say which period |
| TTM turnover | Trailing 12 months | Sum of the 12 monthly rates |
| Cohort retention at N days | Share of a hire cohort still employed N days after hire | Leave out hires whose N days haven't passed |
| Early attrition | Separations within 90 or 180 days of hire | Share of hires in the cohort |

## Recruiting

| Metric | Definition |
|---|---|
| Time to fill | Requisition opened to offer accepted, in days |
| Time to hire | Candidate applied to offer accepted, in days |
| Time to start | Offer accepted to first day |
| Offer acceptance rate | Accepted offers / offers decided (accepted + declined) |
| Stage conversion | Candidates reaching the next stage / candidates reaching this stage |
| Quality of hire (proxy) | 180-day retention of hires, by source |

## Compensation and performance

| Metric | Definition |
|---|---|
| Compa-ratio | Base salary / midpoint of the employee's pay range (1.00 = at midpoint) |
| Range penetration | (Salary - range minimum) / (range maximum - range minimum) |
| Fully loaded cost | Salary × 1.28 in this course (benefits and employer taxes; an assumption) |
| Merit increase | Percent change at the April merit date |
| Rating distribution | Share of employees at each final rating, by cycle |
| Calibration shift | Final rating minus pre-calibration rating |

## Engagement survey

| Metric | Definition |
|---|---|
| Response rate | Responses / invited |
| Favorability | Share answering 4 or 5 on a 1–5 item |
| Engagement index | Mean favorability of the engagement items (q1 to q3) |
| eNPS | % promoters (9–10) minus % detractors (0–6) on the recommend question |
| Minimum group size | No results shown for groups under 5 responses (comments: under 10) |
