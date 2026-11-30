# Baseline compliance dates by hand

Delaware C corporation only; not a complete list. Rules checked 2026-11-30; `rules_stale` = today is after 2027-06-30; then say so first.

## Inputs
- `tax_year_end` date (required). If unknown, ask; do not assume December.
- `stock_subject_to_vesting` yes/no and the stock transfer date of each person (from the signed agreement).
- `foreign_person_owns_25pct` and `related_party_transactions`: yes, no or unknown (missing means unknown).
- `formed_in_us` (missing means yes).

## Steps
1. **83(b) outer limit**, only if stock vests: transfer date + 30 days, one row per person. Status "DECIDE WITH ADVISER NOW". Cannot be fixed later; aim for the first week; keep proof of filing. Do not move it for weekends.
2. **Delaware annual report and franchise tax:** 1 March of the year after the tax-year-end year, for that year. REQUIRED. Assumes the corporation existed in that calendar year. Late: $200 plus 1.5% per month.
3. **Form 1120** (or Form 7004): the 15th day of the 4th month after the tax year ends; if it ends in **June**, the 15th day of the 3rd month. If that is a Saturday or Sunday, use Monday. REQUIRED. Holidays not checked. An extension to file is generally not an extension to pay.
4. **Form 5472**, same date as step 3:

| Foreign 25% owner | Related-party transactions | Status |
|---|---|---|
| no | any | LIKELY NOT TRIGGERED: confirm direct, indirect and constructive ownership (section 318 rules) |
| yes | yes | LIKELY REQUIRED: attach to Form 1120; penalty for failure $25,000; confirm types with a CPA |
| yes | no | LIKELY NOT REQUIRED: only if there was no reportable transaction; recheck loans, reimbursements, services, property, free use of assets |
| anything else | | UNKNOWN: ask whether any one foreign person owned 25%+ at any time, and whether any transaction with a related party happened |

5. **FinCEN beneficial ownership report**, no date: formed in the US → "EXEMPT (formed in US)"; otherwise "CHECK: foreign entity registered in a state may report". Final rule effective 2026-08-14.
6. Sort by date; rows without a date last.
7. Copy this list as **not covered**: home-country tax, other US states, payroll, 1099/1042, sales tax, immigration, licences, estimated tax.

## Counting days and weekdays
- Adding days: finish the current month first, then subtract whole months. Lengths: Jan 31, Feb 28 (29 in leap years), Mar 31, Apr 30, May 31, Jun 30, Jul 31, Aug 31, Sep 30, Oct 31, Nov 30, Dec 31. Leap year: divisible by 4, but not by 100 unless by 400.
- Weekday: take code m from Jan 0, Feb 3, Mar 2, Apr 5, May 0, Jun 3, Jul 5, Aug 1, Sep 4, Oct 6, Nov 2, Dec 4. For Jan and Feb use year − 1. Add year + whole(year ÷ 4) − whole(year ÷ 100) + whole(year ÷ 400) + m + day; the remainder after ÷ 7 is 0 Sunday … 6 Saturday. Example 2026-12-20: 2026 + 506 − 20 + 5 + 4 + 20 = 2541; remainder 0: Sunday.
- Spreadsheet: `=A1+30`, `=TEXT(A1,"dddd")`.

## Worked example 1
Year end 2026-12-31; Founder A transfer 2026-11-20, vesting; foreign owner yes; transactions unknown; formed in US.
- 2026-12-20: 83(b), Founder A (10 days left in November + 20).
- 2027-03-01: Delaware report for 2026.
- December + 4 months = April 2027: 2027-04-15, a Thursday. Form 1120.
- 2027-04-15: Form 5472, UNKNOWN (transactions not known).
- No date: FinCEN, EXEMPT.

## Worked example 2
Year end 2027-06-30, nothing else known: June + 3 months = 2027-09-15, a Wednesday: Form 1120 and Form 5472 (UNKNOWN); 2028-03-01 Delaware report for 2027.

## Self-check
- 83(b) date − transfer date = 30 exactly. Form 1120 date is never a weekend.
- Recount each date with a spreadsheet or a printed calendar.
- Check every date against the official page in `references/sources.md` and for US holidays.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
