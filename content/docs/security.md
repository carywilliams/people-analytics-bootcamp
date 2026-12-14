# Confidentiality and data handling

People data includes pay, performance, terminations, leave, demographics and survey comments. Mishandling it hurts real people and ends careers. These are the rules every project follows; each has a reason you should be able to say in an interview.

## Handling data

| Rule | Why |
|---|---|
| Synthetic data only in personal projects; never real employee data | A personal laptop or repo has none of the controls an employer requires |
| Data stays out of Git (`data/` is ignored) and out of AI prompts | Anything committed or pasted can't be taken back |
| Minimize: only pull the columns the question needs | Names, emails and IDs are rarely needed for aggregate answers |
| Aggregate by default; detail only for people with a need to know | Most questions are answered at team or department level |
| Delete working files with personal data when you're done | Old exports are how data leaks |

## Small groups

| Rule | Why |
|---|---|
| No rate or score for groups under 5 people (surveys: 5 responses; comments: 10) | Small cuts identify individuals |
| Check for differencing between overlapping cuts | Two safe numbers can reveal an unsafe one |
| Suppress, don't round to zero | A 0% for a tiny group still says something about someone |

## Access

| Rule | Why |
|---|---|
| Row-level security in dashboards (each HR partner sees their business unit) | Least privilege: access matches the job |
| Pay, performance and individual exit data: named people only | The most sensitive fields get the narrowest access |
| Manager-level turnover goes to HR partners and the manager's leader, not broad decks | It's about identifiable people and careers |
| Pay equity analysis is usually privileged and run with legal counsel | Results can have legal consequences; know the process before offering to run one |

## Sensitive fields in this data

`workers.csv` holds names, emails and gender; `compensation.csv` salaries; `performance.csv` ratings; `survey_responses.csv` comments, a few of which identify their author on purpose (Project 5 teaches you to catch them). Treat them as if they were real.

## AI tools

See [Lesson 3](#/lesson/03). No real people data in any AI tool, only employer-approved tools at work, and check every definition an assistant uses.
