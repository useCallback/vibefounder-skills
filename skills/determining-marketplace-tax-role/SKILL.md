---
name: determining-marketplace-tax-role
description: Prepares a role table and adviser brief on whether a platform or its sellers may have to collect sales tax or VAT in the US, EU or Australia. Use when a founder says "does my marketplace collect tax for sellers", "are we a marketplace facilitator", "deemed supplier", "DAC7", or "do sellers still file". Not for deciding liability, registering or filing.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Determining marketplace tax role

A platform may owe tax on other people's sales. Labels in the terms of service do not settle it; what the platform controls does. This prepares facts for an adviser.

## Light path

Ask who takes payment, who sets price, who delivers and where buyers are. Name the two places with the most sales and the missing facts. No verdict.

## Ask

Business flow from listing to refund; contract parties; payment processor and who instructs it; price and terms control; delivery, support and brand; seller and buyer countries; business or consumer buyers; goods, digital, services, stays, events; own direct sales; monthly totals by place; current registrations; seller data held.

## Procedure

1. Draw the flow. Mark **who authorizes the charge, sets general terms, and is responsible for delivery**. Add payments, support and branding.
2. Make one row per product type and place. Never one answer for the platform.
3. Open the official definition for each place. Copy its tests as yes/no questions and answer with evidence. A missing answer is UNKNOWN.
4. Check the threshold with direct **and** facilitated sales as that place requires: `mapping-indirect-tax`.
5. State the candidate collector: platform, seller, both, unclear.
6. List what sellers must still do: registration, zero returns, resale certificates.
7. List extra taxes (stays, amusement, food) and data reports.
8. Draft agreement topics: who supplies tax data, who corrects errors, who keeps evidence, what happens if a seller's data is wrong. Counsel writes the clause.
9. Put a review date on each changing rule.

## Decision rules: reported, verify each

| Place | Reported point | Test to make |
|---|---|---|
| US states | "Facilitator" differs; Florida's definition requires payment collection, North Carolina's differs | Read the state's definition; do not reuse another state's answer |
| US returns | Many states take one combined return; Georgia and Tennessee separate | State form |
| US sellers | May stay liable when they gave wrong information | Keep seller data and error evidence |
| EU | Platform can be the deemed seller for named digital supplies, imported consumer goods up to EUR 150 and certain goods inside the EU. Contract cannot override the facts | National authority |
| EU reporting | DAC7 (seller reporting) may apply to an intermediary that is not the deemed seller | Member state guidance |
| Australia | Digital platform operator; AUD 75,000; digital or low-value imports; written five-condition exception | Each condition in writing |

**Conflicts, not blended**
- EU ViDA dates: one guide describes 2025 as proposed; the EU marketplace guide says optional 1 July 2028 and mandatory 1 January 2030. Use the later guide only as a lead and check official EU text.
- Seller with marketplace-only sales: one guide says returns often required, another says state-dependent. Ask each state.

- A payment processor and a marketplace facilitator are not the same. Compare the facts.
- A seller selling through an EU deemed supplier may avoid EU VAT registration for those sales only; own-site sales are separate.
- Some countries add joint liability. Voluntary agreements exist, e.g. Airbnb. Neither answers a different platform.

## Mistakes to check

- "Our terms say we are only an intermediary."
- One test for goods, stays and software.
- Combining direct sales under the platform registration without asking.
- No record of why each row was decided.
- Old ViDA article.

## International founders

Nothing here depends on where the founder lives; buyer and seller places matter. Ask local advisers in the two largest places and one for the platform's home.

## Output

1. Flow map.
2. Role table: place, product, tests, evidence, candidate collector, confidence, official link, date.
3. Seller duties and platform duties.
4. Contract topics and data to keep.
5. Report list.
6. Adviser questions. "Facts for an adviser. No liability conclusion. Not reviewed by a lawyer or CPA."

## Stop and refer

Tax collected and not paid, past sales over a threshold, government letter, hotels, food delivery, vehicles, alcohol, or a platform that holds funds without a licensed provider.

## Sources

Stripe guides (vendor): [US marketplaces](https://stripe.com/guides/understanding-the-tax-obligations-of-marketplaces-in-the-us), [marketplace sellers](https://stripe.com/guides/guide-to-sales-tax-and-vat-for-marketplace-sellers), [EU](https://stripe.com/guides/understanding-the-tax-obligations-of-marketplaces-in-the-eu), [Australia](https://stripe.com/guides/understanding-the-tax-obligations-of-marketplaces-in-australia), [creators](https://stripe.com/guides/navigating-tax-compliance-as-a-content-creator). No official tax page was read for this skill.
