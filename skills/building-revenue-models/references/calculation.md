# Revenue model by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".

## Inputs
- start_customers: today's paying customers, 0 or more.
- monthly_churn: 0 to 1 (5% = 0.05). price: average revenue per customer per month, 0 or more. months: whole, 1 or more.
- Each channel: leads per month (0 or more, held constant), conversion steps (each 0 to 1), lag in months (0 if absent).
- At least one channel. A missing number stays blank: ask, or show a labelled low and high case. Outside these limits: stop.

## Steps
1. New customers per channel = leads x step 1 x step 2 x ...
2. Month 0 = start_customers.
3. Month t = month t-1 x (1 - churn) + new from every channel whose lag is smaller than t. Lag 1 means nothing in month 1, first customers in month 2.
4. Revenue in month t = customers x price.
5. Lifetime = 1 / churn months; lifetime revenue = price / churn. Skip 5 to 7 when churn is 0.
6. Plateau = total new per month, all channels / churn. Lag does not change it.
7. First month at 90% of plateau: first t from 0 to 600 with customers >= 0.9 x plateau. No new customers: none.

Closed form, no lags: customers(t) = P + (C0 - P) x (1 - churn)^t, P the plateau.
If C0 >= 0.9P the month is 0. Otherwise it is ln(0.1 x P / (P - C0)) / ln(1 - churn), rounded up.
With lags, use the table. One shared lag L, start below 90%: start the closed form from C0 x (1 - churn)^L and add L months.

## Lever ranking
Base = revenue in the last month. Change ONE lever, recompute the last month, subtract the base:
- price x 1.1; churn x 0.9; each channel's leads x 1.1; each step x 1.1 but never above 1.
Sort from largest to smallest. Without lags, the closed form does each run quickly.
Keep full precision. Show customers to 0.1, money to whole units.

## Spreadsheet
B1 churn, B2 price, B3 start, B4 new per month, B5 lag. A8 down = 0, 1, 2 ...; B8 `=B3`;
B9 `=B8*(1-$B$1)+IF(A9>$B$5,$B$4,0)`, fill down; C8 `=B8*$B$2`. One pair of cells and one IF term per channel.

## Worked example A
Start 0, churn 5%, price 30, 2 months, one channel: 100 leads, steps 0.5 and 0.2.
- New = 100 x 0.5 x 0.2 = 10. Month 1: 10. Month 2: 10 x 0.95 + 10 = 19.5; revenue 585.
- Lifetime 20 months, lifetime revenue 600, plateau 10 / 0.05 = 200.
- 90% month: ln(20/200) / ln(0.95) = -2.302585 / -0.051293 = 44.9, so 45.
- Price: 19.5 x 33 = 643.5, +58.5. Leads or either step: 11 new, 11 x 0.95 + 11 = 21.45, x 30 = 643.5, +58.5.
- Churn 4.5%: 10 x 0.955 + 10 = 19.55, revenue 586.5, +1.5.

## Worked example B: lag
Start 50, churn 5%, price 30, 100 leads, steps 0.4 and 0.25, lag 1, 3 months.
- New 10. Month 1: 47.5 (1,425). Month 2: 47.5 x 0.95 + 10 = 55.125 (1,654). Month 3: 62.36875 (1,871).
- Plateau 200. 90% month: from 47.5, ln(20/152.5) / ln(0.95) = 39.6, so 40, + 1 lag = 41.
- Price 1,871.06 x 0.1 = +187. Leads or either step: one more new in months 2 and 3, (0.95 + 1) x 30 = +58.5. Churn 4.5%: +22.

## Self-check
- At the plateau, lost per month (plateau x churn) equals new per month.
- Recompute the last month with the closed form; it must match the table. Without lags every month lies between start and plateau.
- Price +10% must equal exactly 10% of base revenue.
