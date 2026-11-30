# Per-event and per-invoice tax rounding by hand

## Inputs, for each billing line
- `unit_amount`: price of one event (zero or more), with every decimal.
- `events`: whole number, zero or more.
- `rate`: a fraction below 1 (0.20 means 20%). 20 is an error: ask.
Missing number: ask. The founder's tax adviser confirms the rate and the rounding rule.

## Steps for each line
1. Base = unit_amount × events. Do not round.
2. Tax per event = unit_amount × rate, rounded half up to 2 decimals. Third decimal 5 or more rounds up: 0.005 → 0.01, 0.00499 → 0.00.
3. Per-event method = tax per event × events.
4. Invoice method = base × rate, rounded half up to 2 decimals **once**.
5. Gap = invoice method − per-event method.
   - Positive: undercollected with per-event rounding; it comes from margin.
   - Negative: customers were overcharged; also a defect.
6. Total gap = sum of line gaps. Show each line too, because a plus and a minus can hide each other.

## Rounding
Half up to 2 decimals only at steps 2 and 4. Currencies with 0 or 3 decimals and local rules differ: confirm before using. Never round the unit price first.

## Spreadsheet
A unit, B events, C rate. Per event `=ROUND(A2*C2,2)*B2`; invoice `=ROUND(A2*B2*C2,2)`; gap `=E2-D2` if those are D and E. If a product ends exactly on half a cent, use `=ROUND(ROUND(A2*C2,8),2)` to avoid spreadsheet decimal errors. Over ~30 lines use a spreadsheet.

## Worked example
| Line | Unit | Events | Rate | Tax per event | Per-event total | Base | Invoice tax | Gap |
|---|---|---|---|---|---|---|---|---|
| a | 0.02 | 100,000 | 0.20 | 0.004 → 0.00 | 0.00 | 2,000.00 | 400.00 | +400.00 |
| b | 0.03 | 1,000 | 0.20 | 0.006 → 0.01 | 10.00 | 30.00 | 6.00 | −4.00 |

Total gap +396.00. Line a loses 400; line b overcharges 4.

## Largest possible gap
Each event can be wrong by at most half a cent, so a line's gap is at most events × 0.005 plus half a cent. Line a: 500 is the limit, 400 is inside it.

## Self-check
- Gap ÷ events is between −0.005 and +0.005 (nearly).
- Invoice tax ÷ base ≈ rate, within rounding.
- With 1 event both methods are equal and the gap is 0.
- Repeat at 10× the events: the gap should be about 10× as large.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
