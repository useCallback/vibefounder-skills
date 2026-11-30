---
name: mapping-indirect-tax
description: Builds a country and state register of possible sales tax, VAT and GST duties from a founder's sales data and thresholds verified on official pages. Use when a founder says "where do I owe sales tax or VAT", "did we cross New York or Texas nexus", "I sell SaaS worldwide from Kenya", or "tax on live versus recorded course". Not for registering, filing or marketplace role questions.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Mapping indirect tax

Sales tax, VAT and GST are taxes on sales, separate from income tax. They can start with no office, no US company and no profit. Founders discover them after the tax can no longer be charged to customers. ("Nexus" is the link that lets a state require collection.)

## Light path

"Should I worry yet?": ask for 12 months of sales by customer country and US state. List the top five places with no verified rule and stop.

## Ask

What is sold, per product (software, goods, service, event, course, credits); seller country and entities; customer location evidence; business or consumer; direct or marketplace; people, stock or offices anywhere; current registrations; sales export by date. Remove names and payment details from the export.

## Procedure

1. Split products. A bundle gets one row per part.
2. **Physical presence first**: staff, contractors, inventory, events. Any of these can create a duty with no sales threshold.
3. For each place with sales, open the **official** tax authority page. Record threshold, amount/count logic, "over" or "at least", time window, whether marketplace sales count, date and link. The "Claims to check" list below is not a rule source.
4. Make a sales list and a rule list and compare them with `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. `UNVERIFIED RULE` and `no_rule_for` are open tasks, not passes.
6. For each crossed or close place check taxability of that product and customer type, then city rules.
7. Compare three responses: register, use a merchant of record (a seller that takes over the sale and tax), or stop selling there. Income tax is separate.
8. List duties that follow: collect, file, zero returns, certificates, records, letters.

## Decision rules

- Register **before** collecting. Collecting without registration and registering without filing are both errors.
- After registering, find out whether zero returns are required; some places require them.
- US: use the customer's full address. ZIP code alone is not precise; one guide counts over 11,000 and another over 13,000 local areas.
- Exempt buyer: keep a valid certificate; no certificate, treat as taxable until a tax adviser says otherwise.
- Non-local consumer digital sales in the EU and UK may start at the first sale (verify).
- Marketplace sales: one Stripe guide says generally excluded from thresholds, another says only about half of states exclude. Decide state by state and set `include_marketplace`.
- A 2018 US Supreme Court decision ended the presence-only view (Numeral CEO; verify). His estimate that about half the states tax software is an estimate.
- A state exemption may not apply in a city. Chicago is his example.
- House rule: at 70% of a verified threshold, schedule the adviser call.
- Courses and events: read `references/courses-events.md`.
- Marketplaces: `determining-marketplace-tax-role`. Usage billing and credits: `testing-usage-billing-tax`.

## Claims to check

From Stripe guides and one founder; each row needs an official page before it enters the rule list.

| Place | Claim |
|---|---|
| New Jersey | Over $100,000 or 200 transactions; quarterly by the 20th; zero returns. Access-only SaaS generally not taxable, some components are |
| New York | $500,000 and 100 transactions; hosted AI generally software |
| Texas | $500,000 in the preceding 12 months; SaaS taxed on 80%; 6.25% plus up to 2%; 1.75% remote election for 2026. Guides conflict on origin or destination sourcing: use the state page |
| California; Alabama | $500,000; $250,000 |
| Illinois | $100,000 or 200 orders (founder example) |
| Many US states | $100,000 or 200; some dropped the count, e.g. Louisiana |
| Canada; Australia; New Zealand | CAD 30,000 over 12 months; AUD 75,000; NZD 60,000 |

## Mistakes to check

- Paying uncollected tax from margin because price was "inclusive" by accident.
- Mixing income tax with sales tax.
- Forgetting inventory held by a fulfilment service.
- Using a Stripe or blog threshold as law.
- Ignoring refunds or counting them as transactions (the calculation counts positive rows only; confirm the rule).

## International founders

Being outside the US does not remove a US state duty, and the reverse is true for VAT. One founder-run group of small shops filed in over forty states. Ask the bank whether you can pay each authority. Home-country export rules still apply.

## Output

1. Register: place, presence, sales, transactions, window, threshold with link and date, product treatment, customer type, status, next step, owner.
2. Places not checked.
3. Calculation result.
4. Evidence list per place.
5. Adviser brief with questions.
6. "Not a filing, not reviewed by a CPA."

## Stop and refer

Crossed threshold in the past, tax collected but not paid, government letter, goods import, alcohol, health, telecom or financial products, voluntary disclosure. Draft only; do not register or contact an authority.

## Sources

[Sam Ross, Numeral CEO](https://www.ycombinator.com/library/d7-numeral-building-the-global-tax-platform) (sells tax software): process, city example. Stripe, sells tax software: [calculator](https://stripe.com/guides/tools/sales-tax-calculator), [New Jersey](https://stripe.com/guides/tools/sales-tax-calculator/new-jersey), [New York](https://stripe.com/guides/tools/sales-tax-calculator/new-york), [Texas](https://stripe.com/guides/tools/sales-tax-calculator/texas), [content creators](https://stripe.com/guides/navigating-tax-compliance-as-a-content-creator), [AI company surprises](https://stripe.com/guides/three-tax-surprises-for-ai-companies-and-how-to-avoid-them). No official sales tax page was read for this skill.
