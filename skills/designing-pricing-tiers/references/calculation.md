# Plan back-test by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".
Up to about 30 customers: a table. More: the spreadsheet.

## Inputs
- Usage rows, one per customer, all from the same month: customer, units, current bill. Both 0 or more.
- Plans: name, base; included units (0 if absent); overage price per unit (0 if absent); max units = hard limit (blank = none).
- Shock threshold: 0.25 (25%) unless given.
- At least one plan and one customer. Missing units or bill: ask.

## Steps, for each customer
1. For each plan: units above max units means the plan does not fit (exactly at the limit fits). Otherwise
   bill = base + larger of 0 and (units - included) x overage.
2. Choose the lowest bill among plans that fit. Equal bills: the plan whose name is first alphabetically (capitals before small letters).
3. No plan fits: list "check: no plan fits"; leave this customer out of both revenue totals.
4. change = new / current - 1. With a current bill of 0 there is no percentage.
5. shock when change is strictly above the threshold, or when current is 0 and new is above 0.

## Totals
- Old revenue and new revenue: customers with a plan only. Change % = new / old - 1 (skip when old is 0).
- Say "if nobody leaves or changes usage".
- Customers per plan; list of no-fit customers.
- Shock list sorted by increase in money, largest first; equal increases keep the input order. Show 2 decimals there, whole units in totals.

## Spreadsheet
A customer, B units, C current bill; plan bills in D and E (one column per plan, name in row 1, names in alphabetical order).
Sheet P: B base, C included, D overage, E max (a huge number for none), one row per plan from row 2.
- D2: `=IF($B2>P!$E$2,"",P!$B$2+MAX(0,$B2-P!$C$2)*P!$D$2)`; E2 the same with row 3.
- F2 new bill: `=IF(COUNT(D2:E2)=0,"no plan fits",MIN(D2:E2))`
- G2 plan: `=IF(COUNT(D2:E2)=0,"no plan fits",INDEX($D$1:$E$1,MATCH(MIN(D2:E2),D2:E2,0)))` (first match = first alphabetically)
- H2 shock: `=IF(ISNUMBER(F2),IF(C2=0,F2>0,F2/C2-1>0.25),FALSE)`
- Old revenue: `=SUMIFS(C:C,F:F,">=0")`; new revenue: `=SUM(F:F)`.

## Worked example
S: base 10, included 100, overage 0.1, max 200. L: base 30, included 1,000, overage 0, no max.

| Customer | Units | Current | S | L | New | Change | Shock |
|---|---|---|---|---|---|---|---|
| a | 150 | 15 | 10 + 50 x 0.1 = 15 | 30 | 15 (S) | 0% | no |
| b | 900 | 20 | no fit | 30 | 30 (L) | +50% | yes |
| c | 0 | 0 | 10 | 30 | 10 (S) | none | yes, was 0 |

- Revenue 35 to 55, +57%. S has 2 customers, L has 1. Shock list: b 20.00 to 30.00 (L), c 0.00 to 10.00 (S).
With plan S alone, a customer with 500 units has no plan.

## Self-check
- Customers per plan + no-fit = all customers.
- New revenue - old revenue = sum of individual changes: 0 + 10 + 10 = 20.
- No chosen bill is above another fitting plan's bill. Recheck customers right at a limit.
