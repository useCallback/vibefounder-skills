# 83(b) dates and Form 15620 boxes 6 to 8 by hand

Sources: the Form 15620 instructions and 26 CFR 1.83-2, linked in SKILL.md (checked 2026-11-30). Not tax advice.

## Inputs
- `transfer_date` from the signed stock agreement; today's date. Ask; do not estimate either.
- `quantity` of shares (above zero), `fmv_per_share`, `price_per_share` (zero or more), written with every decimal place.
A missing value: stop and ask. If documents show different transfer dates, use the earliest and tell counsel.

## Date steps
1. Day 30 = transfer date + 30 days. The transfer date is day 0.
2. Rolled date: if day 30 is a Saturday add 2 days; if Sunday add 1; otherwise the same. Legal holidays are **not** checked; say so.
3. Days left = day 30 − today (can be negative).
4. Status, first match:
   - Today is after the rolled date → "PAST THE DATE CALCULATED HERE: take to counsel today; a legal holiday may matter".
   - Days left below 0 → "ONLY THE WEEKEND ROLL MAY REMAIN: take to counsel now".
   - Otherwise → "N days left".
Plan for day 30 itself; never use the extra day.

## Counting days and weekdays
- Adding days: finish the current month first, then subtract whole months. Lengths: Jan 31, Feb 28 (29 in leap years), Mar 31, Apr 30, May 31, Jun 30, Jul 31, Aug 31, Sep 30, Oct 31, Nov 30, Dec 31. Leap year: divisible by 4, but not by 100 unless by 400.
- Weekday: take code m from Jan 0, Feb 3, Mar 2, Apr 5, May 0, Jun 3, Jul 5, Aug 1, Sep 4, Oct 6, Nov 2, Dec 4. For Jan and Feb use year − 1. Add year + whole(year ÷ 4) − whole(year ÷ 100) + whole(year ÷ 400) + m + day; the remainder after ÷ 7 is 0 Sunday … 6 Saturday. Example 2026-12-20: 2026 + 506 − 20 + 5 + 4 + 20 = 2541; remainder 0: Sunday.
- Spreadsheet: `=A1+30`, `=TEXT(A1,"dddd")`.

## Box steps (exact decimals, no rounding)
5. Box 6c total fair market value = quantity × fmv_per_share.
6. Box 7c total paid = quantity × price_per_share.
7. Box 8 income = box 6c − box 7c.
8. If price is above fair market value, box 8 is negative: "price above FMV: recheck both values".

Safe way to multiply small prices: 0.00001 = 1 ÷ 100,000, so 4,000,000 × 0.00001 = 4,000,000 ÷ 100,000 = 40.

## Worked example 1
Transfer 2026-11-20, today 2026-11-30, 4,000,000 shares, FMV 0.0001, price 0.00001.
- November has 30 days: 10 days reach 30 November, 20 more reach **2026-12-20**. It is a Sunday, so rolled date 2026-12-21.
- Days left: 30 November to 20 December = 20. Status "20 days left".
- Box 6c 400. Box 7c 40. Box 8 360.

## Worked example 2
Same dates, FMV and price both 0.00001: 6c 40, 7c 40, box 8 0.
- Today 2026-12-21: days left −1, not after the rolled date → only the weekend roll may remain.
- Today 2026-12-22: past the date.

## Self-check
- Count back 30 days from day 30; you must land on the transfer date.
- Box 8 = quantity × (fmv − price). Box 6c ÷ quantity = FMV.
- Read the weekday from a real calendar too.
- Founder and adviser check all boxes before signing.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
