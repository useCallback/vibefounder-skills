# W-8 dates by hand

Forms W-8BEN and W-8BEN-E. Source: the IRS instructions for both forms, linked in SKILL.md (checked 2026-11-30). Some forms last longer; a change in circumstances can end one early.

## Inputs
- Signature date on the form (YYYY-MM-DD). If unsigned, there is no date yet.
- Date of the change in facts, if any. A change before the signature date is an error: correct the dates first.

## Steps
1. General validity ends = 31 December of (signature year + 3). The day and month of signing do not matter.
2. Notice of change due = change date + 30 days. Not moved for weekends.
3. Reminder (house rule) = 90 days before the end: 31 December − 90 days = 2 October of that year.

## Counting days and weekdays
- Adding days: finish the current month first, then subtract whole months. Lengths: Jan 31, Feb 28 (29 in leap years), Mar 31, Apr 30, May 31, Jun 30, Jul 31, Aug 31, Sep 30, Oct 31, Nov 30, Dec 31. Leap year: divisible by 4, but not by 100 unless by 400.
- Weekday: take code m from Jan 0, Feb 3, Mar 2, Apr 5, May 0, Jun 3, Jul 5, Aug 1, Sep 4, Oct 6, Nov 2, Dec 4. For Jan and Feb use year − 1. Add year + whole(year ÷ 4) − whole(year ÷ 100) + whole(year ÷ 400) + m + day; the remainder after ÷ 7 is 0 Sunday … 6 Saturday. Example 2026-12-20: 2026 + 506 − 20 + 5 + 4 + 20 = 2541; remainder 0: Sunday.
- Spreadsheet: `=A1+30`, `=TEXT(A1,"dddd")`.

## Rounding
None. Whole days only.

## Worked examples
- Signed 2015-09-30: 2015 + 3 → 2018-12-31 (IRS example).
- Signed 2014-09-30 → 2017-12-31. Signed 2026-01-01 → 2029-12-31.
- Signed 2026-12-31 → 2029-12-31. Change on 2027-02-01: February 2027 has 28 days, so 27 days reach 28 February and 3 more reach **2027-03-03**.

## Self-check
- End year − signature year = 3, and the end is always 31 December.
- Count back 30 days from the notice date; you must land on the change date.
- From signing to the end is at least 3 years and less than 4.
- If the facts changed, the old form may already be wrong even though the end date is later. Say so.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
