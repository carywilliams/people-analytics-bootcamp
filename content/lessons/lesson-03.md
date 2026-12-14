# Lesson 3: AI tools and people data

**Project 0 · Foundations**

AI assistants are useful for analysis code, and people data is the most sensitive data most companies hold: pay, performance ratings, terminations, health-related leave, survey comments. This lesson sets the rules for the whole boot camp and trains the habit that matters most: catching what an assistant gets wrong, including the mistakes that leak information.

## Teach

### Where assistants help

- Explaining an error or an unfamiliar pandas method
- Drafting boilerplate you already understand (a chart's formatting, argument parsing)
- Reviewing your finished code for edge cases
- Translating between tools you know (SQL to pandas and back, Python to R)

### Where they fail on HR analysis

- **Wrong definitions, confidently.** Dividing separations by ending headcount, counting contractors, annualizing a single month.
- **No point-in-time logic.** Treating the latest row as the truth for every date.
- **Invented methods or arguments** from older library versions.
- **Privacy blind spots.** Printing names next to salaries, exporting a file with emails "for convenience", showing a breakdown for a team of three.
- **Stale facts.** Benchmarks, legal thresholds and tool limits quoted without a source.

### The boot camp rules

1. **No real people data in any AI tool, ever.** Not names, not IDs, not "just a few rows". At work, only the tools and data your employer approves. Here, synthetic data only.
2. **Learning tasks are yours.** Tasks marked "write it yourself" get no AI-written code. Use AI to explain an error or to review your finished version.
3. **Checkpoint first.** Commit before you accept a suggestion; read `git diff`; `git restore` undoes it.
4. **Read every line before you run it.** If you can't explain it, don't accept it.
5. **Check definitions against the course's written definitions**, and facts against official docs.
6. **Tests and hand-checks decide.** Work one small example by hand.
7. **Log it:** what you asked, what was wrong, what you kept.

## Demonstrate

Someone asked an assistant for "a script that shows 2025 turnover by department for the leadership meeting." It returned something that runs. It has at least five problems. Open `projects/p0-foundations/ai-review/suspect_turnover.py` and find them before you read on.

<details><summary>Show the five problems</summary>

1. **The denominator is year-end headcount** from the latest rows, not average headcount over the year.
2. **"Latest row" logic ignores dates entirely.** Everyone's newest row, including future-dated ones, stands in for "current".
3. **Contractors and interns are counted** as employees and as separations.
4. **It prints the names and salaries of everyone who left**, then writes them to a CSV "for the appendix". That file would be the most sensitive document in the meeting.
5. **Small groups aren't suppressed.** Any department or cut with only a handful of people would show 0%, 50% or 100%: identifiable and meaningless.

Smaller ones: it filters on the Termination row's effective date, which is the day after the last day worked, so a December 31 exit lands in the wrong year; and it never cleans the legacy department names.

</details>

## Practice

### Task 3.1: Write your own rules

*No setup needed.*

Rewrite the rules above in your own words in your learning log, and add one from your own experience: something you've seen go wrong with a report, an export or a tool. Bring it to review.

### Task 3.2: Catch the mistakes

*Needs your dev setup.*

1. List every problem you find in `suspect_turnover.py` before opening the answer.
2. Fix it: average headcount, point-in-time rows, Regular employees only, no names or salaries anywhere, and departments under 5 people suppressed.
3. Run it and compare your 2025 total with `separations` and `monthly_turnover` once you've built them in Lesson 6.
4. Anything you missed goes in your log.

### Task 3.3: The checkpoint routine

*Needs your dev setup.*

```powershell
git switch -c ai-experiment
git add -A; git commit -m "Checkpoint before AI suggestion"
# ask an assistant to add a --year argument to your fixed script; paste its change in
git diff
git restore .                # if you reject it
git switch main
```

In your log: did you accept or reject it, and what in the diff decided it?

## Interview practice

1. **"How do you use AI tools in your analysis work?"** Strong: specific uses, how you verify (hand checks, tests, written definitions), and one real example of catching a mistake. Use your Task 3.2 log.
2. **"How would you handle employee data with AI tools?"** Strong: only approved tools, never real employee data in prompts, synthetic or masked data for development, follow the company's policy.
3. **"An assistant gives you turnover code. How do you know it's right?"** Strong: check the definition (who counts, which denominator), work a small case by hand, compare with a trusted number.
