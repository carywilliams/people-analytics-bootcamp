# Lesson 8: Comparing groups fairly

**Project 1 · Headcount and turnover, done right**

"Which teams have the worst attrition?" sounds simple. Answered carelessly, it ranks a 6-person team's one exit above a 250-person department's real problem, or it shows a breakdown so small that everyone knows who left. This lesson builds segment turnover with two protections: suppression and uncertainty.

## Teach

### Small groups: privacy first

With people data, a small group is a privacy problem before it's a statistics problem. "Legal, women, 5+ years tenure: turnover 100%" names a person. Common practice is a **minimum group size**: don't show a rate (or a survey score) for any cut below a threshold, often 5, sometimes higher for sensitive topics like pay or survey comments. The suppressed row still exists; its numbers are hidden.

Watch for **differencing**: if Engineering shows 40 people and "Engineering, excluding the platform team" shows 37, the 3 are exposed even though no cut is under 5 on its face.

### Small groups: statistics second

A rate from a small denominator swings wildly. One way to show it is an interval. The **Wilson interval** works well for rates near 0 or with small counts; `segments.wilson` is provided. Treating average headcount as the denominator is an approximation, but it makes the point honestly: 1 exit out of 19 people is "somewhere between about 1% and 25%".

### Comparing fairly

- Compare rates, not counts, and compare segments of similar size where you can.
- Put the interval next to the rate when segments differ a lot in size.
- Attribute a separation to the segment the person was in **when they left** (the department on the Termination row), and headcount to the segment on each date.
- Manager-level turnover is legitimate and sensitive: share it with the people who act on it (HR business partners, the manager's leader), not in a company-wide deck.

## Demonstrate

What the output should look like for the last 12 months (first and last rows; your function produces the rest):

| department | avg_headcount | separations | rate | 95% interval |
|---|---|---|---|---|
| Patient Support | 250.5 | 59 | 23.6% | 18.7% to 29.2% |
| ... | | | | |
| Executive Office | 6.0 | 0 | suppressed at min_n=10 | |

Patient Support's rate is high *and* its interval is tight, because it's big. A small department can show a higher rate with an interval so wide it might be ordinary.

### Task 8.1: Implement turnover_by

*Needs your dev setup. Write it yourself.*

```powershell
py -m pytest tests/test_segments.py
```

### Task 8.2: Managers

*Needs your dev setup.*

Run `turnover_by(clean_jh, "2025-12-01", "2026-11-30", by="manager_id", min_n=8)`. Some managers have much higher turnover than the company. In your log:

1. How many managers stand out, and how confident are you, given their intervals?
2. What else would you check before calling it a manager problem? (Think: department, the kind of roles they manage, exit reasons, team size changes.)
3. Who would you share this with, and who would you not?

### Task 8.3: Levels and tenure

*Needs your dev setup.*

Run it `by="job_level"`. Which levels stand out, and would you lead a one-page brief with this view or the department view? Why?

Stretch: turnover by tenure band. A person's tenure band changes over time, so it has to be worked out on each date you count (and on each last day worked), not stored once. Plan how before you write code.

## Check yourself

<details><summary>A department of 7 has 3 exits (43%). A department of 250 has 59 (24%). Which do you escalate?</summary>

Usually the big one: 59 people is a pattern with a tight interval. The 7-person team may be one bad quarter; look at it, but its interval spans most plausible rates. And at 7 people, any breakdown below the department level must be suppressed.
</details>

<details><summary>Why attribute separations to the department on the Termination row?</summary>

That's where they were when they left. Using today's department would move exits into teams the person never belonged to after a transfer, or drop them entirely.
</details>

## Interview practice

1. **"How do you protect confidentiality in people analytics reporting?"** Strong: minimum group sizes, watching for differencing, role-based access to detail, aggregated views by default, extra care for pay, performance and survey comments.
2. **"How do you decide whether a difference between teams is meaningful?"** Strong: rates not counts, group size, intervals or a significance test, and checking for confounders before drawing conclusions.
