# Channel fit by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".

## Inputs
- acv: revenue per customer per YEAR, above 0. A monthly price: x 12 first.
- cac: full sales and marketing cost per new customer, 0 or more, including wages and lost deals.
- margin: gross margin as a fraction, above 0 and at most 1.
- target: yearly revenue goal, above 0 (100,000,000 if not given).
- rep pay: yearly pay of one rep, above 0, optional. multiple: yearly revenue wanted per rep / pay, above 0 (5 if not given).
Missing acv, cac or margin: ask. Cycle not measured: the label is "unknown".

## Steps
1. Band by acv (Kevin Hale, YC, dated):
   - up to 2,000 (included): self-serve, inbound, same-day purchase, minimal support
   - up to 10,000: inside sales, demos, 1-3 month cycle
   - up to 25,000: between bands, no rule given; decide on measured payback
   - above 25,000: enterprise, 6-12 month cycle
2. Customers for target = target / acv, rounded UP (if it divides exactly, no extra).
3. CAC payback in months = cac / (acv x margin / 12). 1 decimal. Assumes nobody leaves before then.
4. With rep pay: needed yearly revenue per rep = multiple x rep pay.
   - deals per rep per year = that / acv, rounded UP
   - deals per rep per month = that / acv / 12, 1 decimal, from the unrounded number

## Spreadsheet
acv B1, cac B2, margin B3, target B4, pay B5, multiple B6:
`=ROUNDUP(B4/B1,0)`, `=B2/(B1*B3/12)`, `=ROUNDUP(B6*B5/B1,0)`, `=B6*B5/B1/12`.

## Worked example
acv 900, cac 1,500, margin 0.8, rep pay 100,000, default target and multiple.
- Band: self-serve.
- 100,000,000 / 900 = 111,111.1, so 111,112 customers.
- Gross profit per month: 900 x 0.8 / 12 = 60. Payback 1,500 / 60 = 25.0 months.
- Needed per rep 500,000. 500,000 / 900 = 555.6, so 556 deals a year; 555.56 / 12 = 46.3 a month.
Second: acv 1,000, cac 800, margin 0.8, pay 100,000: 100,000 customers; payback 800 / 66.667 = 12.0; 500 deals a year.
Third: acv 25,000, pay 100,000: 20 deals a year. acv 15,000 falls between bands.

## Self-check
- payback x acv x margin / 12 must return cac: 25 x 60 = 1,500.
- deals per year x acv must reach multiple x pay, and one deal fewer must not: 556 x 900 = 500,400; 555 x 900 = 499,500.
- The same check for customers: 111,112 x 900 is at least 100 million.
- A payback below 1 month or above 10 years usually means a monthly and yearly mix-up: check units.
