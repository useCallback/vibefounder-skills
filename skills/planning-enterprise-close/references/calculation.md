# Close plan dates by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".
Calendar days, not working days. Over about 30 steps use a spreadsheet.

## Inputs
- today and signature date (YYYY-MM-DD).
- steps: unique name, days (whole number 0 to 3,650), owner, "after" = steps that must end first. At least one step.
- Stop and ask when: a name repeats, "after" names an unknown step, days is missing or not whole, or steps depend on each other in a circle.
- No owner: write "NO OWNER".
A step of N days started on day D ends on D + N. Steps with no shared dependency run in parallel.

## Steps
1. Order: list first the steps with no dependency, then those whose dependencies are all listed, and so on. If some steps can never be listed, they form a circle or wait for one.
2. Forward: early start = latest early end of its "after" steps, or today if none. Early end = early start + days.
3. Earliest signature = latest early end of all steps.
4. Backward, in reverse order: finish-by = earliest start-by of the steps that wait for it, or the signature date if none wait. Start-by = finish-by - days.
5. Slack of a step = start-by - early start, in days. It may be negative.
6. Feasible when earliest signature is on or before the signature date. Days short = the gap if not, otherwise 0.
7. Critical steps = all steps with the smallest slack.

## Spreadsheet
Dates add as numbers: early end `=B2+C2` (B early start, C days). Early start: `=MAX(...)` of the dependencies' early ends, or today.
Finish-by: `=MIN(...)` of the followers' start-by dates, or the signature date. Start-by = finish-by - days. Format all as dates.

## Worked example
Today 2026-12-01, signature 2026-12-31. security 10 days (Ana); legal 4 days (no owner); sign 6 days (Raj) after both.

| Step | Early start | Early end | Start by | Finish by | Slack |
|---|---|---|---|---|---|
| security | 1 Dec | 11 Dec | 15 Dec | 25 Dec | 14 |
| legal | 1 Dec | 5 Dec | 21 Dec | 25 Dec | 20 |
| sign | 11 Dec | 17 Dec | 25 Dec | 31 Dec | 14 |

- Forward: sign starts on the later of 11 and 5 Dec, ends 17 Dec. Earliest signature 2026-12-17: feasible, days short 0.
- Backward: sign finish-by 31 Dec, start-by 25 Dec. security 25 - 10 = 15 Dec. legal 25 - 4 = 21 Dec.
- Slack: 15 - 1 = 14; 21 - 1 = 20; 25 - 11 = 14. Critical: security, sign. legal: NO OWNER.
- Signature 2026-12-10 instead: not feasible, 17 - 10 = 7 days short; security start-by 24 Nov, slack -7.

## Self-check
- Longest chain of days from today: 10 + 6 = 16, so 17 Dec.
- Smallest slack = signature date - earliest signature: 31 - 17 = 14.
- No step may start before its dependencies' early end.
- Check month lengths and leap days when adding. Slack 0 is feasible with no room. Buyer holidays are not counted: add days for them.
