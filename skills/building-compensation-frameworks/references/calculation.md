# Equity budget and bands: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- Pool % and already granted % (default 0 only if confirmed), as percent of the **fully diluted company**, not of the pool.
- Levels: salary low and high, equity % low and high. Hires in start order: name, level, salary, equity %.
- Include existing employees only if their grants are not in already granted.
- Every number 0 or more. Missing: ask. Errors: pool above 100; granted above pool; a reversed band; a hire with an unknown level.
- Over about 30 hires, use the spreadsheet.

## Steps

1. Used = already granted.
2. For each hire in order:
   - salary below low: "salary below band"; above high: "salary above band". Equal to an edge is inside. Same for equity.
   - used = used + equity. Pool left = pool - used (can be negative).
   - the first hire where used is **strictly above** pool is where the pool runs out. Exactly 0 left is fine.
3. First five total = sum of the first five listed grants; first ten likewise (fewer if fewer are listed). Already granted is not included.
4. Flag first five **above** 8, first ten **above** 10. These are US rules of thumb, not limits, and cover only listed hires.
Use exact decimals. Do not round grants or totals.

## Spreadsheet

A name, B level, C salary, D equity; levels on sheet `L` (A level, B salary low, C high, D equity low, E high); pool `$H$1`, granted `$H$2`.
- Left in F: `=ROUND($H$1-$H$2-SUM(D$2:D2),10)`. Run out: first row with F below 0.
- Salary check `=IF(C2<VLOOKUP(B2,L!A:E,2,FALSE),"below",IF(C2>VLOOKUP(B2,L!A:E,3,FALSE),"above",""))`; equity uses columns 4 and 5.
- `=SUM(D2:D6)` and `=SUM(D2:D11)`.

## Worked example

Pool 10, granted 0. L2: salary 90,000 to 120,000, equity 0.3 to 0.8. Six hires, h0 to h5, each 100,000 and 2%.
- Salary inside; equity 2 above 0.8: "equity_pct above band" for all six.
- Left: 8, 6, 4, 2, 0, -2. Runs out at h5 (h4 leaves exactly 0).
- First five 5 x 2 = 10, above 8. First ten (six listed) 12, above 10.
Example 2: pool 0.3, three grants of 0.1. Left 0.2, 0.1, 0. Never runs out.

## Self-check

Pool - already granted - sum of all grants = last pool left. First five <= first ten. Number of rows = hires. Convert one grant to shares (grant % x fully diluted / 100) and back.
