# Project 1 study source: headcount, turnover and retention (NotebookLM source)

## Plain-language explanations

**Effective-dated data.** HR systems add a row for every change (hire, promotion, transfer, manager change, termination) with the date it takes effect. Nothing is overwritten. To know anything about a person on a date, find the row in effect on that date.

**Row in effect.** The latest row with an effective date on or before the date. If two rows share a date, the one entered later (higher sequence number, row_id in this course) wins. Rows dated after the date are ignored.

**Future-dated rows.** Approved changes that haven't happened yet, like an accepted offer starting next month or a resignation with a last day in two weeks. As-of reporting excludes them.

**Termination convention.** In this course the Termination row is effective the day after the last day worked, so a person is still counted on their last day, and the separation counts in the month of the last day.

**Headcount.** Regular employees (full and part time) whose row in effect is Active. Contractors and interns are workforce, reported separately.

**FTE.** Full-time equivalents: two half-time employees are two headcount and one FTE.

**Stocks and flows.** Headcount is measured on a date. Hires and separations are counted over a period. Rates divide a flow by a stock.

**Turnover rate.** Separations in a period divided by average headcount, where average headcount is the mean of headcount at the start (close of the day before) and at the end.

**Trailing-12-month turnover.** The sum of the last 12 monthly turnover rates.

**Voluntary, involuntary, regretted.** Voluntary: the employee chose to leave. Involuntary: the company ended it. Regretted: a voluntary exit the company wanted to keep.

**Cohort retention.** Of people hired in the same quarter, the share still employed 90, 180 or 365 days after hire. Hires whose window hasn't passed are left out.

**Data quality.** Typical extract problems: duplicate rows, legacy department names, stray spaces, future-dated rows, missing managers, rehires under the same ID, contractors mixed in. Check, apply documented fixes, and report the rest to the system owner.

**Small groups.** Don't show rates for groups under a minimum size (often 5): they identify people and swing wildly. Watch for differencing between overlapping cuts.

**Intervals.** A rate from a small group is uncertain. A Wilson interval shows the plausible range.

## Common mistakes

1. Counting distinct employees who ever had an Active row.
2. Using the latest row for every date instead of the row in effect.
3. Ignoring the sequence number on same-day rows.
4. Including future-dated rows in as-of numbers.
5. Counting contractors and interns in headcount or turnover.
6. Dividing separations by ending headcount instead of average headcount.
7. Annualizing one month of a small team.
8. Dating separations by the termination row's effective date instead of the last day worked.
9. Counting recent hires as "retained" before their window has passed.
10. Showing turnover for a team of three.

## Flashcards

- Q: What is the row in effect on a date? A: The latest row on or before the date, ties broken by entry sequence.
- Q: Headcount vs FTE? A: People vs capacity; two half-time employees are 2 headcount and 1.0 FTE.
- Q: Turnover rate formula? A: Separations / ((start headcount + end headcount) / 2).
- Q: What is regretted turnover? A: Voluntary exits of people the company wanted to keep.
- Q: Why exclude future-dated rows? A: They haven't happened as of the reporting date.
- Q: Which month does a December 31 last day count in? A: December, the month of the last day worked.
- Q: Why suppress small groups? A: Privacy and noise: tiny groups identify people and give meaningless rates.
- Q: What is differencing? A: Exposing a small group by subtracting two larger, overlapping numbers.
- Q: What is cohort retention? A: The share of a hire group still employed N days after hire.
- Q: TTM turnover? A: The sum of the last 12 monthly rates.

## Quiz

1. A department had 100 people at the start of a quarter, 120 at the end and 15 separations. What is the quarter's turnover rate?
2. Someone's resignation is entered today with a last day three weeks away. Are they in today's headcount?
3. Two rows for one person share an effective date. How do you decide which is in effect?
4. Why is "one exit in a 10-person team in March, 120% annualized" a bad headline?
5. Finance reports 1,709.5 and HR reports 1,727 for the same date. What is the likely explanation?
6. Why should separations be attributed to the department on the termination row?
7. A team of 7 has 3 exits. A department of 250 has 59. Which is the bigger concern and why?
8. You found 25 rows with missing managers. What do you do?

Answer key: 1) 15 / 110 = about 13.6%. 2) Yes; the termination row is future-dated. 3) The higher sequence number (entered later). 4) A tiny denominator turns one event into a huge rate; it's noise, and it may identify the person. 5) FTE vs headcount. 6) That's where they were when they left; today's department may be different or gone. 7) Usually the 250-person department: 59 exits is a pattern with a tight interval; the small team's rate is uncertain and must be shown carefully, if at all. 8) Report them to the HRIS owners, exclude them from manager-level views with a note, and recheck next month.
