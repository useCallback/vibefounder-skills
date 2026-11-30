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
