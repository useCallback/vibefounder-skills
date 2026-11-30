# Value price and quote log by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".

## Part 1: value band
Inputs, all yearly, one currency:
- lines: name, low, base, high value to the customer, 0 <= low <= base <= high. Only values the buyer confirmed; mark guesses.
- shares of value: 10%, 20%, 25%, 33%, 50% unless given; each above 0 and at most 100%.
- annual variable cost: 0 or more, at cash prices. minimum gross margin: 0 to below 1 (0 if not given).
- price to test: optional.

Steps:
1. Total low, base and high: add each column.
2. For each share: share x low, base, high.
3. Cost floor = annual variable cost / (1 - minimum gross margin).
4. If a price is given: price / base total = share of value; base total / price = times back (1 decimal). Price at or above the floor: above; otherwise BELOW.
   Base total 0: stop, the value is not established.
Show whole units and whole percent. Spreadsheet: `=SUM(B2:B20)*B22` and `=B23/(1-B24)`.

### Worked example
One line, support hours 60,000 / 120,000 / 200,000. Shares 10%, 20%, 33%. Cost 8,000, margin 70%, price 40,000.
- 10%: 6,000 / 12,000 / 20,000. 20%: 12,000 / 24,000 / 40,000. 33%: 19,800 / 39,600 / 66,000.
- Floor: 8,000 / 0.3 = 26,667.
- Price: 40,000 / 120,000 = 33% of base value; 120,000 / 40,000 = 3.0x back; above the floor.
Second: base 2,000,000: 25% is 500,000, 50% is 1,000,000. Cost 30, margin 70%: floor 100.

### Self-check
- Floor x (1 - margin) returns the cost: 26,667 x 0.3 = 8,000.
- Share of value x times back = 1: 0.3333 x 3.0.
- Low is never above base, base never above high, in every row.

## Part 2: quote log
Rows: price, outcome, reaction. Outcome exactly won, lost_price, lost_other or open. Any other word: stop and ask.
Reaction too_high, fair or cheap; blank is allowed.

For each price, lowest first:
1. quoted = all rows at that price. closed = all but open. won = won rows.
2. lost on price = lost_price rows / closed. Not divided by lost rows.
3. revenue per closed pitch = price x won / closed.
4. Reactions: count each over ALL quoted rows, including open.
5. Nothing closed: report quoted, "none closed" and reactions only.
6. Fewer than 8 closed: add "do not conclude".
Spreadsheet, A price, B outcome, C reaction, price in E2: F2 closed `=COUNTIF(A:A,E2)-COUNTIFS(A:A,E2,B:B,"open")`;
G2 won `=COUNTIFS(A:A,E2,B:B,"won")`; `=COUNTIFS(A:A,E2,B:B,"lost_price")/F2`; `=E2*G2/F2`.

### Worked example
Price 10, five rows, all reaction fair: won, won, lost_price, lost_other, open.
- quoted 5, closed 4, won 2 (2/4). Lost on price 1 / 4 = 25%. Revenue per closed 10 x 2 / 4 = 5. Fair 5. Fewer than 8 closed: do not conclude.

### Self-check
- won + lost_price + lost_other + open = quoted.
- revenue per closed x closed = total won money: 5 x 4 = 20 = 10 x 2.
- Compare prices by revenue per closed pitch, only when both have 8 or more closed.
