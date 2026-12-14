# Roadmap

How the boot camp is sequenced, three versions for different amounts of time, and how it lines up with an interview process.

## The learning sequence

Inside Project 1, each idea uses only what came before:

1. How HR systems store history: effective-dated rows, sequence numbers, future-dated rows
2. Who counts: headcount, FTE, employee types, written definitions
3. Point-in-time in SQL, then in pandas
4. Flows over stocks: separations, average headcount, monthly and trailing-12-month turnover
5. Retention: cohorts and what can't be measured yet
6. Data quality: checks, documented fixes, reporting to owners
7. Comparing groups: suppression, intervals, fair comparisons
8. Communicating: one-page brief, definitions sheet, defending the work

Across projects:

```text
P0 setup + diagnostic + AI and privacy rules
 └─ P1 headcount + turnover (everything below reuses it)
      ├─ P2 attrition drivers
      ├─ P3 workforce plan vs budget
      ├─ P4 compensation + pay equity
      ├─ P5 performance + engagement
      └─ P6 recruiting funnel
           └─ P7 dashboard with access controls + automated monthly pack
                └─ Capstone
```

### How every lesson runs

**Teach → Demonstrate → Guided practice → Independent practice → Check yourself → Remediation → Application → Interview practice.**

You move on when you can do the independent task and explain it, not when you've read the page.

## Three versions

| Version | Hours | Use when | Covers |
|---|---|---|---|
| **Emergency** | 4 to 6 | A hiring manager or technical round is days away | Lesson 4 with Task 4.1, the HR metrics in the [definitions doc](#/doc/definitions), SQL headcount on a date (4.2), the diagnostic SQL, turnover math (Lesson 6 Teach), confidentiality (Lesson 8 Teach), interview drills |
| **Accelerated** | 12 to 20 | One to two weeks | Emergency, plus all of Project 1 and a first pass at Project 4 (compa-ratio, merit) and Project 6 (time to fill, offer acceptance) |
| **Comprehensive** | 36 to 48 | Four to six weeks at 8 to 10 hours a week | Every project and the capstone |

Estimated hours per project: P0 2 to 3 · P1 8 to 10 · P2 5 to 6 · P3 4 to 5 · P4 4 to 5 · P5 4 to 5 · P6 3 to 4 · P7 5 to 6 · Capstone 3 to 4.

If the Python half of the diagnostic stalls, add 2 to 3 hours of pandas drills before Lesson 5.

## Interview-focused schedule

Keyed to a typical process: recruiter screen, hiring manager, then a technical or case round, then a panel. Dates go in once rounds are scheduled.

| When | Focus | Why |
|---|---|---|
| Before the recruiter screen | Lesson 4 Teach and Task 4.1; the [definitions doc](#/doc/definitions) | Speak the language: headcount, turnover, regretted, compa-ratio, time to fill. Don't describe projects you haven't built. |
| Before the hiring manager | Lessons 1, 2, 4 and 6 Teach; [interview guide](#/doc/interview) bridges | Show you understand the work and how your experience carries over |
| Before a technical or case round | Emergency version at minimum; Accelerated if there's a week | Expect SQL on effective-dated data, turnover math, a take-home with messy HR data |
| 48 hours before any round | Interview drills in Lessons 4 to 9, the question bank | Recall under pressure |
| Between rounds | Finish Project 1; start Project 4 | A finished, defensible project to point to |
| After an offer, or in parallel | Comprehensive version | Be productive in the first month |

### Weekly rhythm while working full time

- **Weeknights (3 × 1 hour):** one lesson's Teach and Demonstrate, one guided task.
- **Weekend (2 × 2 to 3 hours):** independent tasks, tests, write-ups.
- **Phone time:** "no setup needed" tasks, NotebookLM audio, flashcards, interview answers out loud.
