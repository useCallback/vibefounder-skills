# Investor ranking by hand

## Inputs
Today's date (`as_of`) and the target raise (`target`, above zero). For each investor:
- `status`: not_contacted (default), contacted, talking, verbal, written, signed, cash, passed. Anything else is an error.
- `check`: likely check in one currency, above zero. Required for every row, including cash and passed.
- `p_yes`: chance of any check, 0 to 1. `p_first`: chance of being the first commitment, 0 to 1; missing means 0. `p_first` must not exceed `p_yes`. Both are guesses: the founder must give them. Required `p_yes` is missing: ask. It is not needed for cash, passed or conflict rows.
- `leads`, `valuation_sensitive`, `conflict`: yes or no; missing means no.
- `next_step_due`: a date, or blank.
Over about 30 investors, use a spreadsheet with one row each.

## Steps, for each row in order
1. Status cash: add `check` to **banked**. Done with this row.
2. Status passed, or conflict = yes: put the name in **excluded**. Done with this row.
3. Status verbal, written or signed: add `check` to **promised_not_banked**. Continue (it still counts as open).
4. Expected value = `p_yes` × `check`. Add it to **expected_from_open**.
5. First-check value = `p_first` × `check` if `leads` is yes, otherwise 0.
6. If status is not not_contacted: no due date → stale, "no agreed next step". Due date before today → stale, "N days overdue" (N = today − due date). Due today or later is fine.
Then **still_to_bank** = target − banked, never below 0.

## Call order
Sort the open rows by these keys, in this order:
1. Valuation-sensitive = no before yes.
2. First-check value, largest first.
3. Expected value, largest first.
4. Name, A to Z.

## Rounding
Money to 2 decimals at the end.

## Spreadsheet
Row 2 with B status, C check, D p_yes, E p_first, F leads, G sensitive, H conflict: open `=AND(B2<>"cash",B2<>"passed",H2<>"yes")`; expected `=IF(open,C2*D2,0)`; first `=IF(AND(open,F2="yes"),C2*E2,0)`. Banked `=SUMIF(B:B,"cash",C:C)`. Replace "open" with that cell. Sort by the four keys.

## Worked example
Today 2026-12-01, target 1,000,000.

| Name | Status | p_yes | p_first | Check | Leads | Sensitive | Due |
|---|---|---|---|---|---|---|---|
| Follower | talking | 0.9 | 0.5 | 1,000,000 | no | no | 12-05 |
| Lead | talking | 0.2 | 0.1 | 500,000 | yes | no | 11-28 |
| Bargain | contacted | 0.9 | 0.9 | 1,000,000 | yes | yes | none |
| Verbal | verbal | 0.5 | 0 | 200,000 | no | no | 12-09 |
| Paid | cash | | | 100,000 | | | |
| Rival (conflict) | not_contacted | 0.5 | | 1,000,000 | | | |

- Expected: Follower 900,000; Lead 100,000; Bargain 900,000; Verbal 100,000. Sum 2,000,000.
- First-check: Follower 0 (does not lead); Lead 50,000; Bargain 900,000; Verbal 0.
- Banked 100,000. Promised 200,000. Still to bank 900,000. Excluded: Rival.
- Stale: Lead, 3 days overdue; Bargain, no agreed next step.
- Call order: Lead, Follower, Verbal, Bargain (last because valuation-sensitive).

## Self-check
- Open rows + excluded + cash rows = all rows.
- Banked + still to bank = target (unless banked is above target).
- Sum of expected values must not exceed the sum of open checks.
- Promised money is never inside banked.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
