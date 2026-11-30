# Metric formulas and optional queries

Use the plain formulas with a spreadsheet export; the SQL below is optional text for a founder who queries a database.
Show every step, recompute a second way, never guess a missing row or rate, and label results "calculated without a program; check before relying on it".
Over about 30 rows, use the spreadsheet formulas. Periods: `from` is included, `to` is not. Amounts are positive and in major units.

## Plain formulas
1. Net revenue, per currency = payments with paid_on in the period (bank transfers included) - refunds with refunded_on in the period. A refund counts in the period it was paid back and takes its payment's currency.
2. Missing rates: list every subscription currency with no exchange rate. Do this before MRR; fix or report each.
3. MRR on a date = sum of monthly price x rate for subscriptions with started_on on or before the date and ended_on blank or after the date. Round to 2 decimals.
4. Period churn, per product = subscriptions live at the start that ended inside the period / subscriptions live at the start. Live at the start: started_on before `from`, and ended_on blank or on/after `from`. Ended inside: ended_on from `from` to before `to`. Round to 4 decimals. Nobody live at the start: no rate.
5. Overdue invoices, per currency = count and sum where paid_on is blank, not voided, and due_on is before the date.

## Spreadsheet
Dates are real dates; `from` in H1, `to` in H2, the as-of date in H3, currency or product in G5.
- Payments sheet (A id, B currency, C amount, D paid_on) and Refunds sheet (A payment id, B amount, C refunded_on, D currency `=XLOOKUP(A2,Payments!A:A,Payments!B:B)`):
  `=SUMIFS(Payments!C:C,Payments!B:B,G5,Payments!D:D,">="&H1,Payments!D:D,"<"&H2)-SUMIFS(Refunds!B:B,Refunds!D:D,G5,Refunds!C:C,">="&H1,Refunds!C:C,"<"&H2)`
- Subs sheet (A product, B mrr, C currency, D started_on, E ended_on, F rate `=XLOOKUP(C2,Fx!A:A,Fx!B:B,"missing")`):
  missing rates: `=COUNTIF(Subs!F:F,"missing")`
  G2 live MRR: `=IF(AND(D2<=$H$3,OR(E2="",E2>$H$3),ISNUMBER(F2)),B2*F2,0)`, then `=ROUND(SUM(Subs!G2:G5000),2)`. Put the as-of date in H3 of that sheet.
  live at start: `=COUNTIFS(Subs!A:A,G5,Subs!D:D,"<"&H1)-COUNTIFS(Subs!A:A,G5,Subs!D:D,"<"&H1,Subs!E:E,"<"&H1)`
  ended inside: `=COUNTIFS(Subs!A:A,G5,Subs!D:D,"<"&H1,Subs!E:E,">="&H1,Subs!E:E,"<"&H2)`
- Invoices sheet (A currency, B amount, C due_on, D paid_on, E voided 0 or 1):
  `=SUMIFS(Invoices!B:B,Invoices!A:A,G5,Invoices!D:D,"",Invoices!E:E,0,Invoices!C:C,"<"&H3)`; COUNTIFS with the same conditions gives the number.

## Worked example (January 2026: from 2026-01-01 to 2026-02-01)
- Payments: usd 100 (5 Jan), eur 50 (31 Jan), usd 70 (1 Feb). Refunds of the first: 30 (20 Jan), 10 (2 Feb).
  usd 100 - 30 = 70 (1 Feb and 2 Feb are outside). eur 50.
- Subscriptions, product p: #1 usd 10 from 2025-12-01, live; #2 eur 20 from 2025-12-01, ended 2026-01-10; #3 usd 30 from 2026-01-05, ended 2026-01-20; #4 usd 40, ended 2025-12-15; #5 gbp 5 from 2026-05-01. Rates usd 1, eur 1.1.
  MRR on 6 Jan: 10 + 20 x 1.1 + 30 = 62.00. Missing rate: gbp.
  Churn: live at start #1 and #2 = 2; ended inside: #2 = 1; 1 / 2 = 0.5. #3 started inside, #4 ended before.
- Invoices on 1 Feb: usd 10 due 1 Jan unpaid = overdue; due 1 Mar is not; paid and voided ones are not. Count 1, sum 10.

## Self-check
- Opening subscriptions - ended + started inside and still live = closing subscriptions.
- Net revenue for the month against bank receipts; explain each difference.
- Currency totals are never added without a rate and its date.

## Optional SQL

```sql
-- Starter metric queries. Written for SQLite; tested on toy data. Adapt date functions for Postgres or MySQL.
-- Tables assumed:
--   payments(id, currency, amount, paid_on)              amount in major units, positive; include bank transfers
--   refunds(payment_id, amount, refunded_on)             same currency as the payment
--   invoices(id, currency, amount, due_on, paid_on, voided)   paid_on NULL if unpaid; voided 0/1
--   subscriptions(id, customer_id, product, mrr, currency, started_on, ended_on)   ended_on NULL if live
--   fx(currency, rate)                                   multiply by rate to reach the reporting currency; store the date used
-- Parameters: :from inclusive, :to exclusive, :as_of a date.

-- name: net_revenue
SELECT currency, SUM(amount) AS net
FROM (
  SELECT currency, amount FROM payments WHERE paid_on >= :from AND paid_on < :to
  UNION ALL
  SELECT p.currency, -r.amount FROM refunds r JOIN payments p ON p.id = r.payment_id
  WHERE r.refunded_on >= :from AND r.refunded_on < :to
) GROUP BY currency ORDER BY currency;

-- name: mrr
-- Run missing_fx first: a currency without a rate is silently left out here.
SELECT ROUND(SUM(s.mrr * f.rate), 2) AS mrr
FROM subscriptions s JOIN fx f ON f.currency = s.currency
WHERE s.started_on <= :as_of AND (s.ended_on IS NULL OR s.ended_on > :as_of);

-- name: missing_fx
SELECT DISTINCT s.currency FROM subscriptions s LEFT JOIN fx f ON f.currency = s.currency WHERE f.rate IS NULL;

-- name: period_churn
-- Subscriptions live at the start of the period that ended inside it, divided by those live at the start.
SELECT product,
       COUNT(*) AS live_at_start,
       SUM(CASE WHEN ended_on >= :from AND ended_on < :to THEN 1 ELSE 0 END) AS ended,
       ROUND(1.0 * SUM(CASE WHEN ended_on >= :from AND ended_on < :to THEN 1 ELSE 0 END) / COUNT(*), 4) AS churn
FROM subscriptions
WHERE started_on < :from AND (ended_on IS NULL OR ended_on >= :from)
GROUP BY product ORDER BY product;

-- name: overdue_invoices
SELECT currency, COUNT(*) AS n, SUM(amount) AS overdue
FROM invoices WHERE paid_on IS NULL AND voided = 0 AND due_on < :as_of
GROUP BY currency ORDER BY currency;
```
