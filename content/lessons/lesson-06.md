# Lesson 6: Turnover and retention

**Project 1 · Headcount and turnover, done right**

"What's our attrition?" is the most common question a people analyst gets, and the one most often answered inconsistently. This lesson pins down the definitions, builds monthly and trailing-12-month turnover, and adds the view leaders often need more: how many new hires stay.

## Teach

### Separations

A **separation** is a Regular employee leaving. In this data that's a Termination row for an employee of type Regular. It counts in the month of the **last day worked** (effective date minus one day). Contracts and internships ending are workforce changes, not turnover.

| Split | Meaning | Why leaders care |
|---|---|---|
| Voluntary | The employee chose to leave | Retention, pay, managers, growth |
| Involuntary | The company ended it (performance, restructuring) | Hiring quality, org changes |
| Regretted | A voluntary exit the company wanted to keep | The one that costs the most |

Turnover and attrition are used interchangeably in most companies. Some use "attrition" for roles not backfilled. Ask, and write the definition next to the number.

### Monthly and trailing-12-month turnover

```text
monthly rate = separations in the month / ((HC at close of previous month + HC at month end) / 2)

TTM turnover = sum of the last 12 monthly rates
```

Summing 12 monthly rates handles a headcount that changes during the year. Another common method divides 12 months of separations by the average of 13 month-end headcounts. They usually land close together. Pick one, document it, and don't switch quietly between reports.

**Don't annualize short windows for small groups.** One exit in a 10-person team in March is 10% for the month and "120% annualized", which is arithmetic, not insight.

### Cohort retention

Turnover asks "how many left?". Retention asks "of the people who started together, how many are still here?". Group hires by quarter and measure the share still employed 90, 180 and 365 days later.

- **Early attrition** (gone within 90 or 180 days) usually points at hiring and onboarding, not pay or managers.
- **A cohort can't be measured before its time is up.** Hires from last month have no 365-day retention yet: leave them out of that average instead of counting them as retained.

This is survival analysis in its simplest form. Lesson 2's projects go further with curves by segment.

### Events tell stories

A spike is only an insight with a cause. June 2025 at Fernwood has a jump in involuntary exits: open the separations for that month and look at the reasons and departments before writing a word about it.

## Demonstrate

What a correct monthly table looks like for three months of 2025 (your function will produce this):

| month | hc_start | hc_end | separations | voluntary | involuntary | turnover_rate |
|---|---|---|---|---|---|---|
| 2025-05 | ... | ... | ... | ... | ... | ... |
| 2025-06 | 1,679 | 1,670 | 38 | 13 | 25 | 2.27% |
| 2025-07 | ... | ... | ... | ... | ... | ... |

June's average headcount is (1,679 + 1,670) / 2 = 1,674.5, so 38 / 1,674.5 = 2.27%. Most of it is involuntary, which is the first clue.

### Task 6.1: Implement separations

*Needs your dev setup. Write it yourself.*

```powershell
py -m pytest tests/test_turnover.py -k separation
```

### Task 6.2: Implement monthly_turnover

*Needs your dev setup. Write it yourself.*

```powershell
py -m pytest tests/test_turnover.py -k "monthly or restructuring or trailing"
```

Then run `ttm_turnover` for December 2025 and November 2026 and, in your log, answer: did turnover go up or down over the year, by how much, and which months drove the change? Open June 2025's separations and say what happened.

### Task 6.3: Implement cohort_retention

*Needs your dev setup. Write it yourself.*

```powershell
py -m pytest tests/test_turnover.py -k cohort
```

Then: which hire cohort had the worst 180-day retention, and what would you check first to explain it?

## Check yourself

<details><summary>A December 31 last day: which year's turnover is it in?</summary>

The year of the last day worked, December. The Termination row is dated January 1, which is why you subtract a day.
</details>

<details><summary>TTM turnover went from 18.8% to 15.6%. Is that "a 3.2% drop"?</summary>

No. It's a drop of about 3.3 percentage points (18.82 to 15.55 before rounding), which is about a 17% relative decrease. Say "points" for differences between rates, and do the subtraction before rounding.
</details>

<details><summary>Why exclude a cohort's unmeasurable hires instead of counting them as retained?</summary>

Counting people who simply haven't had time to leave as "retained" makes recent cohorts look better than they are.
</details>

## Interview practice

1. **"How do you define and calculate turnover?"** Strong: Regular separations by last day worked, average headcount denominator, monthly and TTM, voluntary vs involuntary vs regretted, and the caveat about small groups.
2. **"Attrition went up last quarter. How would you investigate?"** Strong: confirm it's real (definition, data changes), break down by type, department, tenure and manager, look at reasons and timing, check for events, then form hypotheses to test, not conclusions.
3. **"What's the difference between turnover and retention?"** Strong: turnover is exits over a period relative to headcount; retention follows a starting group over time; give an example of when each is the right question.
