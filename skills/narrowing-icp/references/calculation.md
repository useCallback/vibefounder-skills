# Calculation: attribute lift

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

A table with one row per person: enthusiast (yes or no, capitals ignored), then one column per attribute. Trim spaces. Values are compared as written, so "SMB" and "smb" differ: agree on spelling first. Empty cell = unknown, left out of that attribute only. Minimum group size M = 8 (house rule).

Stop and ask if there are no rows, the enthusiast column or an attribute column is missing, an enthusiast cell is not yes or no, or one of the two groups is empty. Over about 30 people use a spreadsheet.

## Steps, per attribute, per value

1. NY = enthusiasts with a known value for this attribute; NN = non-enthusiasts with a known value.
2. KY and KN = how many in each group have this value.
3. SY = KY / NY; SN = KN / NN.
4. If NY or NN is 0: no lift and no gap.
5. Lift = SY / SN, 2 decimals. If SN is 0: "only enthusiasts". If SY is 0 the lift is 0.
6. Gap in percentage points = 100 x (SY - SN), 1 decimal, from unrounded shares.
7. Small sample if the smaller of NY and NN is under M.
8. Show counts as KY/NY and KN/NN. Sort by size of gap ignoring its sign, largest first; no gap counts as 0. Ties keep table order: attribute order, then value in alphabetical order.

## Spreadsheet

Enthusiast in A2:A500, attribute in B2:B500, value being tested in E2. COUNTIFS ignores capitals, so clean spelling first.
- KY `=COUNTIFS($A$2:$A$500,"yes",$B$2:$B$500,E2)`
- NY `=COUNTIFS($A$2:$A$500,"yes",$B$2:$B$500,"<>")`
- KN and NN: the same with "no".
- With KY, NY, KN, NN in F2:I2: lift `=IF(OR(G2=0,I2=0),"",IF(H2=0,"only enthusiasts",ROUND((F2/G2)/(H2/I2),2)))`
- Gap `=IF(OR(G2=0,I2=0),"",ROUND(100*(F2/G2-H2/I2),1))`

## Worked example 1

Attribute b2b. Enthusiasts: y, y, y, n. Others: y, n, n, n.

| Value | Enthusiasts | Others | SY | SN | Lift | Gap |
|---|---|---|---|---|---|---|
| n | 1/4 | 3/4 | 0.25 | 0.75 | 0.33 | -50.0 |
| y | 3/4 | 1/4 | 0.75 | 0.25 | **3.0** | **+50.0** |

Both gaps have size 50, so alphabetical order is kept. The smaller group is 4, under 8: small sample for both.

## Worked example 2

One enthusiast with x = a; others: x = b and x blank.
- Value a: 1/1 against 0/1. SN = 0: "only enthusiasts", gap +100.0.
- Value b: 0/1 against 1/1 (the blank is left out). Lift 0, gap -100.0.

## Self-check

- For one attribute, KY over all values = NY and KN over all values = NN; gaps over all values add to 0 (within rounding).
- Reverse: lift x SN = SY.
- NY + unknown enthusiasts = all enthusiasts; same for others.
- Gap and lift agree: lift above 1 means a positive gap.
