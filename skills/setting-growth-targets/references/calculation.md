# Growth arithmetic by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".
Keep 6 digits inside; round only when showing. A calculator with powers or a spreadsheet is enough.

## 1. Needed weekly rate
Inputs: current and target, both above 0; weeks, whole, 1 or more. Current is 0: no rate exists; set absolute weekly counts (1, 2, 4, 8).
- rate = (target / current)^(1 / weeks) - 1. Same as e^(ln(target / current) / weeks) - 1. Show 2 decimals.
- path: week k = current x (1 + rate)^k for k = 0 to weeks. Whole units.
- A target below current gives a negative rate: report it as a decline.
Spreadsheet, current B1, target B2, weeks B3: `=(B2/B1)^(1/B3)-1`, and the path `=B$1*(1+B$4)^A6` with the rate in B4 and k in A6.

Worked example: 500 to 5,000 in 8 weeks.
- 5,000 / 500 = 10; ln 10 = 2.302585; / 8 = 0.287823; e^0.287823 = 1.333521. Needed 33.35% a week.
- Path: 500; 667; 889; 1,186; 1,581; 2,108; 2,812; 3,749; 5,000.
Second: 100 to 200 in 1 week: 100%.

## 2. Convert
Input: one of weekly or monthly, in %, above -100. A year is 52 weeks = 12 months.
- Yearly multiple = (1 + weekly)^52, or (1 + monthly)^12.
- weekly = multiple^(1/52) - 1. monthly = multiple^(1/12) - 1.
Do not multiply a weekly rate by 4 to get a month.
Spreadsheet, rate in B1: `=(1+B1)^52`, weekly to monthly `=(1+B1)^(52/12)-1`, monthly to weekly `=(1+B1)^(12/52)-1`.

Worked examples:
- Weekly 5%: 1.05^52 = 12.64x a year; 12.6428^(1/12) - 1 = 23.54% a month.
- Monthly 15%: 1.15^12 = 5.35x; 5.35025^(1/52) - 1 = 3.28% a week.
- Weekly 1%: 1.68x a year.

## 3. Actual history
Input: two or more totals in time order, none negative.
- Week k growth = value k / previous value - 1, 1 decimal with sign. Previous value 0: "n/a (previous week was zero)".
Spreadsheet: `=IF(A2=0,"n/a",A3/A2-1)`.

Worked example: 100, 104, 111, 109.
- 104/100 = +4.0%; 111/104 = +6.7%; 109/111 = -1.8%.
- Second: 0, 5, 10: n/a, then +100%.

## Self-check
- Week 0 of the path = current and the last week = target.
- current x (1 + rate)^weeks returns the target: 500 x 1.333521^8 = 5,000.
- (1 + monthly)^12 returns the yearly multiple: 1.2354^12 = 12.64.
- Product of (1 + each history growth) = last / first: 1.04 x 1.0673 x 0.9820 = 1.09 = 109/100.
- A weekly rate above about 10% for months: say it is rare and compare with past weeks.
