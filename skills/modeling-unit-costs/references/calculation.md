# Unit cost sheet by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".

## Inputs
- price per unit, above 0.
- lines: name and cost per unit; cost 0 or more; names unique.
- human minutes per unit, rework rate (0.1 = 10%, 0 or more; 0 if absent), loaded hourly cost (needed when minutes are given).
- target margin: 0 to below 1, optional.
- Low-volume block, all together or none: units per month for each case (low, base, high), fixed monthly cost, cash.
Total cost must be above 0. A missing cost needs a measurement or a quote: mark it missing, do not fill it in.

## Steps
1. Human cost = minutes x (1 + rework rate) x hourly / 60. Add it as the line "human time incl. rework". Skip with no minutes.
2. Unit cost = sum of lines. Sort the lines, largest first.
3. Gross profit = price - unit cost. Gross margin = 1 - unit cost / price.
4. For each line: share of cost = line / unit cost; cutting it 20% adds 0.2 x line / price to the margin (as points of price).
5. Price needed for the target margin = unit cost / (1 - target margin).
6. Each volume case: monthly net = units x gross profit - fixed monthly cost. If net is below 0, days of cash = cash / (-net) x 365 / 12. If 0 or more, no days.
7. Breakeven units = fixed monthly cost / gross profit. Gross profit 0 or below: none, each unit loses money.
Show costs to 2 decimals, margin and shares in whole percent, the 20% gain to 0.1%, net and days whole, breakeven to 0.1.

## Spreadsheet
Lines in A2:B20 (human line included), price E1, target E2, minutes E3, rework E4, hourly E5.
- human line: `=E3*(1+E4)*E5/60`; unit cost `=SUM(B2:B20)`; share `=B2/SUM(B$2:B$20)`.
- margin `=1-SUM(B2:B20)/E1`; price needed `=SUM(B2:B20)/(1-E2)`.

## Worked example
Price 164; one line, reagents 60; 20 minutes, rework 10%, 60 an hour; target 60%; fixed 8,200; low 50, base 100; cash 4,100.
- Human = 20 x 1.1 x 60 / 60 = 22. Unit cost 60 + 22 = 82. Gross profit 82. Margin 50%.
- Reagents: 60 / 82 = 73% of cost; a 20% cut adds 12 / 164 = 7.3%. Human: 27%; 4.4 / 164 = 2.7%.
- Price needed: 82 / 0.4 = 205.00.
- Low: 50 x 82 - 8,200 = -4,100 a month; 4,100 / 4,100 x 30.4167 = 30 days.
- Base: 100 x 82 - 8,200 = 0, no days. Breakeven 8,200 / 82 = 100.0 units.
With price 50 instead: gross profit -32, so there is no breakeven.

## Self-check
- Shares add to 100%.
- At the needed price, 1 - cost / price equals the target: 1 - 82 / 205 = 60%.
- At breakeven units the net is zero.
- Net differs between cases by the unit gap x gross profit: 50 x 82 = 4,100.
