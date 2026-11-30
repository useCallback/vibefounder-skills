---
name: managing-startup-cash
description: Tests cash against late payers, lost clients and growth gaps, sets account structure and builds a maturity ladder with a liquid floor, using a step-by-step calculation. Use when a founder asks "why are we short of cash while growing", "what if our biggest client pays 60 days late", "how should we split $5M between accounts and T-bills", or "how much reserve do we need". Not investment advice, bookkeeping or the default-alive test (modeling-runway).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Managing startup cash

Growing companies run dry when payments arrive late, one client dominates, or surplus is locked away. The aim is paying every bill on time, not yield.

## Light path

Name the largest client's share. Remove it or delay it two months and show the lowest month-end balance. Stop.

## Ask

- Cash by account and currency, payables and receivables by age.
- Revenue by client, fixed costs, seasonality, forecast versus actual.
- Monthly receipts and costs for 12 months or more.
- Board investment policy, debt covenants.

## Procedure

1. Score eight risks 0 to 2: late payers, overhead, thin reserve, weak forecast, seasonality, concentration, rapid-growth gap, poor books.
2. Work the steps in `references/calculation.md` with at least two shocks.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
3. Assign a fix to each high risk: deposits, clear terms, automatic invoices, supplier terms, subscription audit, slower growth, written triggers.
4. Separate accounts as volume grows: main in, operating, payroll, tax, emergency.
5. Forecast 12 to 15 months. Set the liquid floor.
6. Ladder only the surplus, in maturities matched to when cash is needed, so nothing must be sold early.
7. Keep access at more than one institution.
8. Review weekly; daily when tight (Nathoo).

Checkpoint: the worst shock keeps cash above payroll and tax. If not, cut or fund first.

## Decision rules

- One client over 30% of revenue is a flag (Brex, vendor).
- Large project: take a deposit; payment can take 60 to 120 days.
- Reserve: Brex 3 to 6 months; Mercury 12 to 16 months before fit, about six when predictable and cash-positive. Choose by forecast reliability. Both sell products.
- Mercury's ladder example: $5M, $500k quarterly burn, keep at least $1M liquid, then $500k every three months.
- Deposit insurance limits and fund coverage change; money funds are not insured deposits. Verify.
- Low risk only. The company is already the risk.

## Mistakes to check for

- Peak-season cash as normal.
- Expected collections as cash.
- Long lock-up for a little yield.
- Tax and payroll money spent.
- Month-end balance hides a mid-month dip.

## International founders

FDIC and Treasury rules are US ones. Cross-currency, controls and local tax are separate risks. Match currency of cash to currency of costs.

## Output

| Risk | Score | Shock result | Fix | Owner | Date |
|---|---|---|---|---|---|

Plus account map, floor, ladder table, and months covered in each shock.

## Stop and limits

Do not move money or choose a security. Investment, insurance and tax questions go to professionals. Not reviewed by a lawyer or CPA. Never ask for bank logins.

## Sources

- [8 Cash Flow Problems](https://www.techstars.com/blog/founder-advice/8-most-common-startup-cash-flow-problems-and-how-to-solve-them), Brex (vendor): eight risks and shocks (vendor)
- [Business Banking for Cash Management](https://stripe.com/guides/atlas/business-banking-solutions-for-optimal-cash-management), Mercury CEO (vendor): accounts, reserves, ladder (vendor)
- [Managing Startup Finances](https://www.youtube.com/watch?v=LBC16jhiwak), Kirsty Nathoo, YC: review frequency
- [Five Points Before Expanding Internationally](https://seedcamp.com/views/five-points-to-consider-before/), Jane Hatton Finette: currency and tax on expansion
- [Founder Sentiment Report, Post-SVB](https://nfx.com/post/founder-sentiment-survey-postsvb), NFX survey, 2023: single-bank exposure
