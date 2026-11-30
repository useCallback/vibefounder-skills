# Convertible note outcomes by hand

## Inputs
- F = fully diluted shares before notes (above zero). At least one note.
- Each note: `principal` (above zero), yearly `rate` (0 to 1; missing means 0), `issued`, `maturity` date (optional), `cap` (optional, above zero), `discount` (0 to 0.99; missing means 0), `sale_multiple` (0 to 10; missing means 1).
- `cap_includes_notes` (c = 1 for yes, 0 for no): does the cap price divide by shares that include note shares? Missing means no.
- `pre_money_includes_notes` (i = 1 or 0): does the new investor's price treat note shares as already in the pre-money? Missing means no.
- Rounds: date, pre_money, investment. Sales: date, price after other debt. Cash at maturity (missing means 0).
Take c and i from the document; if unclear do both ways. A date before the note was issued is an error.

## Amount owed
Owed = principal × (1 + rate × days ÷ 365). Days = event date − issue date (actual days; spreadsheet: subtract the date cells). Simple interest.

## Priced round (let S = all note shares)
1. Start S = 0.
2. For each note compare: cap price = cap ÷ (F + c × S), if it has a cap; round price = pre_money ÷ (F + i × S) × (1 − discount). Use the lower. A tie counts as cap.
3. A = sum of owed ÷ cap over notes using the cap. R = sum of owed ÷ (pre_money × (1 − discount)) over the others.
4. Bottom = 1 − c × A − i × R. If it is 0 or less, stop: "no stable conversion, notes are too large for these terms". S = F × (A + R) ÷ bottom. If S is above 1,000 × F, stop the same way.
5. Repeat step 2 with the new S. If no note changed its basis, stop; otherwise repeat 3 and 4. Two or three rounds are normally enough.
6. Conversion price of each note from step 2; its shares = owed ÷ price.
7. Round price = pre_money ÷ (F + i × S). New shares = investment ÷ round price. Total = F + S + new shares. Percent = shares ÷ total × 100.
Basis names: "cap", "discount", or "round price" when the discount is 0.

## Sale
Repay total = sum of owed × sale_multiple. Repay notes = smaller of that and the price. Left = price − repay total, not below 0. Shortfall = repay total − price, not below 0.
Only if every note has a cap: A = sum of owed ÷ cap; S = F × A ÷ (1 − c × A) (bottom 0 or less: stop). Notes get price × S ÷ (F + S); others price × F ÷ (F + S). The group prefers "convert" only if the converted amount is more than repay notes; otherwise "repayment".

## Maturity (notes with a maturity date)
Owed at that date; cash covers **this note alone** if cash ≥ owed. If it has a cap and c = 0: shares at cap = owed × F ÷ cap. Also add all notes together and compare with cash.

## Rounding
Money 2 decimals, prices 6, percents 4, shares whole. Round only at the end.

## Worked example
F 10,000,000. Note 500,000 at 5%, issued 2026-01-01, matures 2028-01-01, cap 5,000,000, discount 20%. Round 2027-01-01: pre 8,000,000, investment 2,000,000. c = i = 0.
- Days 365; owed 500,000 × 1.05 = 525,000.
- Cap price 5M ÷ 10M = 0.50; discounted 0.80 × 0.8 = 0.64. Cap. A = 0.105; S = 1,050,000.
- Round price 0.80; new shares 2,500,000; total 13,550,000. Existing 73.8007%, note 7.7491%, new investor 18.4502%.
- **c = i = 1:** bottom 1 − 0.105 = 0.895; S = 1,050,000 ÷ 0.895 = 1,173,184. Cap price 5M ÷ 11,173,184 = 0.4475; round price 8M ÷ 11,173,184 = 0.716 (discounted 0.5728, so cap stays). New shares 2,793,296; total 13,966,480: 71.6%, 8.4%, 20%.
- **Sale 1,000,000 (c = 0):** repay 525,000, left 475,000. Convert: 1,000,000 × 1.05 ÷ 11.05 = 95,022.62. Repayment.
- **Sale 20,000,000:** convert 20M × 1.05 ÷ 11.05 = 1,900,452.49 > 525,000. Convert; others 18,099,547.51.
- **Maturity:** 730 days; owed 500,000 × 1.10 = 550,000; cash 100,000 does not cover; shares at cap 1,100,000.

## Self-check
- Existing + notes + new investor = 100%. Each note's shares × price = owed.
- New shares × round price = investment. With i = 1 the new investor holds exactly investment ÷ (pre + investment).
- Put S back into step 2: every note keeps the lower price.
Not modeled: SAFEs, pool increase, preferred stock, warrants, security, compounding.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
