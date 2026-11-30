---
name: testing-usage-billing-tax
description: Simulates tax rounding on tiny usage charges and maps when prepaid credits may be taxed, with a billing reconciliation defect list. Use when a founder says "our API calls cost 2 cents, does tax round to zero", "when is VAT due on credits", "tax on token billing", or "our usage and invoices do not match". Not for deciding tax points or filing.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Testing usage billing tax

A charge of 2 cents at 20% is 0.4 cents of tax, which rounds to zero. Repeat it a hundred thousand times and $400 is missing. Prepaid credits add a second risk: tax may be due at sale, or at use. Both are cheaper to fix before launch.

## Light path

For "does it round to zero?", take unit price, rate and volume, work `references/calculation.md`, show the gap.

## Ask

Unit prices; volume per customer and month; where rounding happens (meter, rating, invoice, payment); invoice currency; customer locations and evidence; business or consumer; credit terms: what can be bought, expiry, refund, transfer; tax engine settings; registered places and rates **verified by the founder**.

## Procedure

1. Draw the path from usage event to rated charge, invoice line, tax, payment, ledger. Mark each rounding and each total.
2. Work the steps in `references/calculation.md` with the founder's numbers.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
3. Run three volumes: today, 10x, and the largest customer. Positive gap: undercollected, coming from margin. Negative gap: customers were overcharged; also a defect.
4. Ask the authority's or adviser's rule on aggregation before rounding. Aggregate first **where allowed**.
5. Trace ten events by ID from usage to invoice to tax record. Include a refund, a credit, a timezone edge and a plan change (house rule).
6. Fill the credit table.
7. Agree the tax point with an adviser before launch and write it into billing tests.

## Credit table

| Question | One product, rate and country ("single-purpose" in EU terms) | Several possible services or rates ("multi-purpose") |
|---|---|---|
| Reported EU starting point | Tax generally at purchase | Tax generally at redemption |
| Evidence | Product and country fixed at sale | Which use consumed which credit |
| Expiry | Ask: is unused value income, refund or taxable? | Same |
| Bonus credits | Ask separately | Ask separately |

Confirm by country; this split is a reported rule, not a decision. In the US, taxability of stored value and software differs by state.

## Decision rules

- Use one source of usage truth for billing, revenue and tax. If totals differ, stop release until explained.
- Customer location must exist **before** the first taxable use, with the evidence kept.
- Free usage, overage, minimum commitment and refunds each need a row.
- Margin test: gap divided by usage revenue. House rule: any gap above zero on registered places is a defect, not a rounding matter to ignore.
- A merchant of record moves collection by contract; ask whether it covers credits and corrections.
- The guide sells tooling. Any compatible billing stack can implement these tests.

## Mistakes to check

- Rounding per call and again per invoice.
- Testing totals only, not a single customer.
- Counting credits as revenue and tax at different times with no reconciliation.
- Adding markets without new rules. The guide reports that its 100 largest AI companies averaged 120 markets by the third year (Stripe data; an example, not a target).
- Exchange rates changed between usage and invoice.

## International founders

The guide says a small non-EU seller may owe VAT from one EU consumer subscription. Verify in the EU scheme. Place mapping: `mapping-indirect-tax`.

## Output

1. Path drawing with rounding points.
2. Simulation table: line, base, per-event tax, invoice tax, gap, at three volumes.
3. Credit tax-point table with UNKNOWN cells.
4. Defects: ID, expected, actual, money effect, owner.
5. Launch tests.
6. Adviser questions. "Not reviewed by a CPA."

## Stop and refer

Tax already undercollected, credits sold widely with no rule, cash-like or transferable credits (possible payments regulation), a tax notice.

## Sources

[Three tax surprises for AI companies, Stripe](https://stripe.com/guides/three-tax-surprises-for-ai-companies-and-how-to-avoid-them): rounding, credits, market count. Vendor guide; verify.
