---
name: defining-startup-metrics
description: Writes a 4-5 entry metric dictionary (definition, edge cases, query, owner), starter formulas and optional SQL for net revenue, MRR, churn and overdue invoices, and the header block for investor updates. Use when a founder says "what should I track before launch", "write our metric dictionary", "sales and marketing disagree on leads", "SQL for MRR and churn" or "is this Stripe query right". Not for choosing targets (setting-growth-targets) or cohort curves (diagnosing-retention).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Defining startup metrics

Founders launch blind, then argue about definitions in meetings. Fix four or five definitions once, with a query and an owner each.

## Light path

Pre-launch founder with no data: choose 4 metrics, one line each, and list the events to log from day one (who, what, when, source). At minimum, be able to tell a new visitor from a returning one. Stop.

## Ask

1. Business model and who pays.
2. Where the data lives: own database, payment provider, spreadsheet.
3. Currencies, refunds, and payments received outside the provider (bank transfers).
4. Who argues about which number today.

## Procedure

1. Choose 4 or 5 metrics. Not 30 (Tom Blomfield).
2. Use the simplest tool that works: a spreadsheet export, or SQL on your own database.
3. For each metric fill one row: name, plain definition, period, what is included, what is excluded, formula or query, owner, where it is shown.
4. Write the edge cases down: refunds, trials, paused accounts, annual plans, currency conversion date, one person with two accounts, internal users.
5. Have sales and marketing agree on lead versus qualified lead in one sentence each. Give both teams the same end goal even when their inputs differ (Sheila Joglekar Vashee, Figma).
6. Use `references/metric-queries.md`: plain formulas, spreadsheet formulas and optional SQL for net revenue by currency, MRR, missing exchange rates, period churn and overdue invoices.
7. Test every formula or query on 10 hand-made rows with a known answer before trusting it.
8. Reconcile one month against bank receipts. Explain every difference.
9. Put revenue, net burn (cash lost per month) and runway at the top of every investor update.
10. Show the whole team one monthly readout.

## Definitions that go wrong

| Term | Rule |
|---|---|
| MRR (monthly recurring revenue) | Recurring only. No setup fees, usage, pilots or one-off services. Annual plan divided by 12 |
| Bookings | Signed, not yet earned. Never call it revenue |
| GMV (value of goods sold through you) | Not your revenue. Report your fee |
| Period churn | Customers live at the start who left during the period, divided by those live at the start |
| Net revenue | Receipts minus refunds, plus payments received outside the provider |
| Overdue | Due date BEFORE today, unpaid, not void |
| Lead | One sentence that two people would apply the same way |

Definitions in the table are common practice, stated as house rules. Accounting revenue follows accounting standards: ask an accountant.

## Check vendor queries

- The Stripe guide's sample for unpaid invoices filters for due dates later than today, so it lists invoices not yet due and misses the overdue ones.
- Its churn sample divides cancellations by subscriptions started. That is not period churn.
- Check the current version before repeating this (verify).

## Decision rules

- Agreement on a definition matters more than perfection (Blomfield).
- With hundreds or a few thousand users, split-test only large choices, such as $80 against $200 a year, not button colours (Blomfield). See reviewing-growth-roadmaps for sample sizes.
- Change a definition only with a date, a reason and both versions shown for one quarter (house rule).
- If no one can name a decision a metric changed, drop it.

## Mistakes to check for

- A launch spike with no way to say who came back. Blomfield describes founders with large launch traffic who could not.
- Dashboards used to avoid talking to users.
- Multi-currency MRR added without conversion, or converted at today's rate for past months, which rewrites history.
- A currency missing from the rate table: the MRR formula drops it silently, so check for missing rates first.
- Discounted and full-price customers mixed. Compare their churn separately.

## International

Keep the currency on every row. Store the rate and its date. Report growth once in reporting currency and once at constant rates.

## Output

1. Metric dictionary table.
2. Formulas (or SQL with mapped names) and a toy-data test result.
3. Event list to log.
4. Investor-update header: revenue, net burn, runway, each with definition and source.
5. Open disagreements and who decides.

## Stop

Do not connect to live databases without permission; prefer a read-only copy. For recognised revenue, tax or audited figures, prepare questions for an accountant; this is not reviewed by a CPA.

## Sources

- [Key startup metrics](https://www.ycombinator.com/library/KR-key-startup-metrics), Tom Blomfield, YC: few metrics, agreement, split-test advice.
- [Surface business insights](https://stripe.com/guides/how-to-surface-business-insights-with-stripe), Stripe (vendor): query list and the flawed samples.
- [Beloved tech brand](https://review.firstround.com/how-to-build-a-beloved-tech-brand-sheila-joglekar-vashee-cmo-figma/), Sheila Joglekar Vashee: shared goal, readouts.
- [Business models](https://www.ycombinator.com/library/Gh-yc-guide-to-business-models), Aaron Epstein, YC: mislabelled revenue.
