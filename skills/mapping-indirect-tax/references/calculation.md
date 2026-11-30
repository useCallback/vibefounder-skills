# Threshold check by hand

Contains no tax thresholds. Every threshold must come from an official page the founder or agent opened.

## Inputs
- **Sales list**, one row per transaction: date (YYYY-MM-DD), jurisdiction, amount, marketplace (yes or no on every row of a place being checked). Refunds are negative rows.
- **Rule list**, one row per place: `amount` threshold, `count` threshold (blank if none), `logic` (amount, count, or, and), `comparison` (over, at_least), `window` (rolling_12m, current_year, previous_year), `include_marketplace` (yes or no), `verified_on` date, `source` link.
- `as_of` date.
Any other logic, comparison or window word is an error. Every logic except "count" needs an amount threshold; every logic except "amount" needs a count threshold. If missing, stop for that place.
Over ~30 sales rows use a spreadsheet.

## Steps for each rule
1. Window, both ends included:
   - current_year: 1 January to as_of. previous_year: the whole calendar year before.
   - rolling_12m: the day after the same date one year earlier, to as_of (2026-11-30 → 2025-12-01 to 2026-11-30). For 29 February use 28 February of the earlier year, then the day after.
2. Keep rows of that jurisdiction (same spelling) inside the window.
3. If include_marketplace is no, drop marketplace rows.
4. Sales = sum of amounts, refunds included. Transactions = number of rows with an amount **above 0**.
5. Amount test: sales > threshold (over) or sales ≥ threshold (at_least). Count test the same way.
6. Crossed: amount → amount test; count → count test; or → either; and → both. A test with no threshold is "no".
7. Status = ok only if both verified_on and source are filled; otherwise "UNVERIFIED RULE".
8. List every jurisdiction in the sales with no rule: `no_rule_for`. That is an open task, not a pass.

Always state what was not checked: physical presence, taxability, customer type, home-rule cities.

## Spreadsheet
Sales sheet: A date (real dates), B place, C amount, D marketplace. Rule row 2: A place, B from, C to.
- Rolling start: `=DATE(YEAR(asof)-1,MONTH(asof),IF(AND(MONTH(asof)=2,DAY(asof)=29),28,DAY(asof)))+1`
- Sales without marketplace: `=SUMIFS(Sales!C:C,Sales!B:B,A2,Sales!A:A,">="&B2,Sales!A:A,"<="&C2,Sales!D:D,"no")`
- Transactions: `=COUNTIFS(Sales!B:B,A2,Sales!A:A,">="&B2,Sales!A:A,"<="&C2,Sales!C:C,">0",Sales!D:D,"no")`
- To include marketplace, remove the last pair. Marketplace cells must be exactly yes or no.

## Worked example
Place XX, as of 2026-11-30, thresholds amount 100, count 2, logic or, over, rolling_12m. Rows: 2025-11-30 500 no; 2026-05-01 100 no; 2026-05-02 60 yes; 2026-05-03 −10 no.
- Window 2025-12-01 to 2026-11-30: the 500 row is one day too early.
- Marketplace excluded: 100 − 10 = 90; transactions 1. 90 > 100 no; 1 > 2 no. Not crossed.
- Marketplace included: 100 + 60 − 10 = 150; transactions 2. 150 > 100 yes; 2 > 2 no. "or" → **crossed**; with "and" → not crossed.
- A single 100 sale: "over" 100 → no; "at_least" 100 → yes.

## Self-check
- Sales with marketplace − sales without = marketplace rows in the window.
- Used rows + dropped rows = all rows of that place; list the dropped rows and why.
- Sum over all places by window matches the billing total for the same dates.
- If the result is near a threshold, show the distance to it.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
