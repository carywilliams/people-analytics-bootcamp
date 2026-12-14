# AI tools: the rules

The full lesson with practice is [Lesson 3](#/lesson/03). These rules are in force for the whole boot camp.

1. **No real people data in any AI tool, ever.** At work, only approved tools and approved data. Here, synthetic only.
2. **Learning tasks are yours.** Tasks marked "write it yourself" get no AI-written code.
3. **Checkpoint first.** Commit before accepting a suggestion; review with `git diff`.
4. **Read every line before running it.**
5. **Check definitions** against the [definitions doc](#/doc/definitions), and facts against official sources.
6. **Hand-check and test.** Work one small example yourself.
7. **Log it:** what you asked, what was wrong, what you kept.

## Failure patterns to watch for in HR analysis

| Pattern | Example | Catch it with |
|---|---|---|
| Wrong denominator | Separations / ending headcount | The definitions doc; a hand-worked example |
| No point-in-time logic | Latest row used for every date | Tests on dates before and after a change |
| Everyone counted | Contractors and interns in headcount | Filter checks against the definition |
| Privacy leaks | Names and salaries in an "appendix" | Reading every output line before sharing |
| Tiny groups shown | 100% turnover for a team of two | Minimum group size in the code, not in your head |
| Stale or invented facts | A "typical" turnover benchmark with no source | Ask for the source; usually there isn't one |
