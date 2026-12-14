# Lesson 9: Communicate and defend Project 1

**Project 1 · Headcount and turnover, done right**

The posting asks for someone who turns findings into narratives for Talent and Executive leadership. That's a skill you practice like any other: number first, then what changed, why, and what to do, on one page. This lesson finishes Project 1 as a portfolio piece you can explain and defend.

## Teach

### The one-page brief

Executives read the first two lines. Write them last.

1. **Headline, with the number and the direction**: "Turnover [rose/fell] to [x]% over the last 12 months, [y] points [above/below] the 12 months before."
2. **Where it concentrates**: two or three segments, with rates and sizes.
3. **What's driving it**: evidence, not guesses. Exit reasons, tenure, timing, events.
4. **What to do**: one to three recommendations someone can own.
5. **Caveats and definitions**: in one short block at the bottom.

What doesn't belong: methodology narrative, every segment you calculated, charts without a takeaway in the title, anything identifiable.

### A metric definitions sheet

Every number in the brief needs one line: what's counted, what's excluded, as of when, and the formula. Yours becomes the [definitions doc](#/doc/definitions) for your own projects. When someone challenges a number, the definition sheet is your first answer.

### Honest framing

This is an independent project with synthetic data. That's a strength when you say it plainly: you built the hard parts (point-in-time logic, definitions, quality checks, suppression) and tested them. It becomes a weakness only if it sounds like work you did for an employer.

| Say | Don't say |
|---|---|
| "I built a headcount and turnover pipeline on synthetic HR data to learn effective-dated logic properly." | "I built our attrition reporting." |
| "In my current role I do the same point-in-time and churn logic on customer data." | Anything implying you've worked with a company's real HR data if you haven't. |

## Practice

### Task 9.1: Write the brief

*Needs your dev setup.*

Write `projects/p1-headcount-turnover/BRIEF.md`: one page, for a Chief People Officer, using only numbers your code produced. Then cut it by a third. AI may review it for clarity after you've written it, not write it.

### Task 9.2: Definitions and README

*Needs your dev setup.*

Write the definitions for headcount, FTE, separation, turnover (monthly and TTM), regretted turnover and cohort retention in `projects/p1-headcount-turnover/DEFINITIONS.md`, and finish the "Your sections" part of the project README.

### Task 9.3: Project 1 interview

*No setup needed. Done in a review session.*

Prepare out loud, timed:

- **30 seconds**: what it is and why it matters.
- **60 seconds**: plus how it works and one hard problem you solved.
- **3 minutes**: plus definitions, data quality, privacy, testing, limitations.
- **One STAR story**: a real mistake from your log and how you found it.

Then a technical round with a skeptical hiring manager. Expect:

1. Headcount on a date: walk me through the logic, including same-day changes and future-dated rows.
2. Why average headcount in the denominator?
3. Why did you exclude contractors? Who decided?
4. A leader says your turnover number is wrong. What do you do?
5. How did you keep small teams from being identifiable?
6. What would change with a real HRIS like Workday or Oracle HCM?
7. How much of this did an AI tool write?

## Definition of done for Project 1

- All tests pass (`py -m pytest` shows 0 failures), plus both bug hunts and both SQL tasks.
- The one-page brief and the definitions sheet exist, in your words, using your numbers.
- README finished, including what's simulated.
- Project 1 interview passed in review without notes.

Tracker levels for HR metrics, point-in-time logic and pandas move to 3 when the code and tests are done, and to 4 only after the interview round shows you can implement and defend it without help.
