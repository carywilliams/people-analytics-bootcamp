# Lesson 7: Data quality in HR extracts

**Project 1 · Headcount and turnover, done right**

HR data is entered by people across many processes and often migrated between systems. Every extract has problems. The analyst's job is to find them, decide what each does to the numbers, fix what the definition allows, and report the rest to whoever owns the system, not to quietly patch it in a spreadsheet nobody else sees.

## Teach

### Problems you'll meet in almost every HRIS extract

| Problem | What it does to numbers | Handling |
|---|---|---|
| Exact duplicate rows | Usually nothing for snapshots; inflates counts of events | Drop, and report so the extract gets fixed |
| Legacy codes and spellings | Splits one department into two | Map to current names with a documented table |
| Stray whitespace | `"Engineering "` is a different department | Trim |
| Future-dated rows | Counts people who haven't started or are still here | Filter by as-of date |
| Contractors and interns in the same table | Inflates headcount and turnover | Filter by employee type per the definition |
| Rehires under the same ID | Two hires and possibly two separations for one person | Decide tenure rules; count each separation |
| Missing manager | Breaks span of control and manager-level views | Report to HRIS owners; exclude with a note |
| Retroactive corrections | Last month's number changes after it was published | Keep a snapshot of published numbers; explain restatements |

### Check, then clean, then report

1. **Check**: run the same checks every time, before analysis, and keep the output.
2. **Clean**: apply only fixes that follow from written definitions (mapping names, dropping duplicates).
3. **Report**: what you found, how many rows, what you changed, and what needs fixing at the source. A short table is enough.

Silent fixes create two versions of the truth. If the HR operations team never hears about the missing managers, next month's extract has them again.

## Demonstrate

The shape of a quality report (counts are for the full Fernwood extract; yours must match once `find_issues` works):

| check | rows | what to do |
|---|---|---|
| legacy_department | 50 | Map; ask HR ops to update old rows or confirm the mapping |
| future_dated | 28 | Exclude from as-of reporting; they're expected |
| missing_manager | 25 | Send the list to HR ops; exclude from span-of-control views |
| duplicate_row | 19 | Drop; ask why the extract repeats rows |

### Task 7.1: Implement find_issues

*Needs your dev setup. Write it yourself.*

```powershell
py -m pytest tests/test_quality.py
```

Then write the four-line report above in your own words in your log, including which issues change headcount and which don't.

### Task 7.2: Bug hunt: the headcount helper

*Needs your dev setup. No AI for the finding part.*

`exercises/bugs/bug01_headcount.py` has three bugs. Instructions are in the file.

```powershell
py -m pytest exercises -k bug01
```

### Task 7.3: Bug hunt: the turnover helpers

*Needs your dev setup.*

`exercises/bugs/bug02_turnover.py` has two. Work an example by hand first.

```powershell
py -m pytest exercises -k bug02
```

## Check yourself

<details><summary>Duplicates don't change headcount. Why bother reporting them?</summary>

They change event counts (hires, terminations, promotions) the moment someone counts rows instead of people, and they signal an extract problem that may get worse.
</details>

<details><summary>Your October headcount was 1,719. After a correction it's 1,721. What do you tell people?</summary>

That October was restated by 2 because of a retroactive correction, what the correction was, and that the published number has been updated. Keep the old snapshot so you can explain it.
</details>

## Interview practice

1. **"How do you handle data quality issues in HR data?"** Strong: standard checks before analysis, documented fixes only, report problems to the system owner, track restatements.
2. **"Tell me about a time you found a data problem."** Use a real one from your work if you have it; otherwise this project's, framed as an independent project.
3. **"How do you join data from different HR systems?"** Strong: a reliable shared ID, checks for unmatched records on both sides, point-in-time joins, and reconciling totals before analysis.
