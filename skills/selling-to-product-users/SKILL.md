---
name: selling-to-product-users
description: Ranks accounts to contact today from product signals, drafts help-first notes, and tests with a holdout whether sales or success caused growth. Use when a founder asks which self-serve users should sales contact, who should I contact today, build usage alerts, did our success team cause the growth, pay commission only on uplift. Not for cold lists (finding-first-customers) or retention curves.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Selling to product users

Contacting active users feels productive because they were growing already. Pick real distress or intent signals, help first, and measure against accounts left alone.

## Light path

"Who today?": rank up to ten accounts with signal, person, reason, next step. No campaign.

## Ask

- Events and dates per account, plan, spend, user role, past conversions.
- Which data may be used for contact under your terms and law.
- Contacted and untouched accounts for the test. No invented signals.

## Procedure

1. Order decisions: time, company, person, then message (Notion).
2. Define triggers from product data: limits reached, resource strain, many databases, new workspace in a known account.
3. Check each trigger against past conversions. Depth of use can predict better than seats.
4. Tier accounts and match with CRM; resolve same-name confusion.
5. Research within a source and search limit. Define "notable" exactly.
6. Choose sender: developer signal, engineer; business signal, seller.
7. Draft three short help-first messages per account; a human picks.
8. On reply, a technical person brings the usage report, solves the problem, then suggests only relevant products.
9. Before starting, randomly keep some eligible accounts untouched.
10. After a fixed period calculate uplift with `references/calculation.md`. Include accounts that did not reply and those lost.
    Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
11. Pay commission only on positive, shown uplift; see `designing-sales-comp`.

Checkpoint: if a trigger fires for more accounts than people can help, tighten it.

## Decision rules

- **Prioritise before copy.** At Notion an engineer made 40 calls and got no meetings before this order was used.
- **Sell to developers at all?** RevenueCat: no sales to developers. Supabase: help-style contact. Separator: a distress signal and real help.
- **Phone or no phone?** An NFX investment post says AI ends cold calls (promotion); Case says human phones cut through. Test on your own list.
- **Uplift caution.** Supabase reports 25% versus 125% quarterly usage growth, comparing accounts that replied with others. Those who reply differ already, so this does not prove cause. Compare all contacted with a random holdout (house rule).
- **Commission base:** uplift = contacted growth minus control growth. If the interval includes zero, pay for activity or nothing, not "growth".
- **Product request:** build if about a thousand customers benefit and it is a few months away; refuse bespoke at this stage (Copplestone).
- **Support posture:** always available, rarely needed (Plaid).
- **Moving up:** add layers rather than jump from hobby users to bank-level buyers.

## Mistakes to check for

- Noisy alerts; more calls with no research.
- Open-ended research agents; tools nobody opens.
- Crediting sales for natural growth.
- Messages that reveal uncomfortable tracking.
- Holdout accounts contacted by another team.
- Dropping churned accounts from the data.

## Example

Notion tested its tool with about 30 sellers and tracked usefulness and outcomes. One company.

## International founders

Using personal usage data to sell needs a lawful basis in the EU, UK and others: verify with counsel before step 2.

## Output

1. Trigger table: event, threshold, past conversion, sender. 2. Ranked accounts: trigger, date, person, two-line research with source, matching case, three drafts. 3. Holdout plan: eligible group, share, period, measure. 4. Uplift result with warnings in plain words. 5. Commission base or "not shown".

## Stop

- Draft only; never send or call. Check CAN-SPAM, GDPR/ePrivacy and own privacy notice before outreach: verify. Product notices and sales mail can follow different rules. Not reviewed by a lawyer.
- Remove opted-out people. Under 20 accounts per group, report direction only.

## Sources

- [Paul Copplestone, Supabase](https://review.firstround.com/how-supabase-became-the-essential-infrastructure-for-the-ai-era-paul-copplestone-co-founder-ceo/) - triggers, help-first, uplift (method limit noted)
- [Theo Bleier, Notion](https://review.firstround.com/notion-ai/) - order, research limits; [Eric Sager, Plaid COO](https://review.firstround.com/executive-function-eric-sager-coo-plaid/) - support posture
- [RevenueCat founders (YC)](https://www.ycombinator.com/library/d3-revenuecat-powering-subscriptions-for-the-app-economy) - counterview; [Stevie Case, Vanta CRO](https://review.firstround.com/executive-function-stevie-case-cro-vanta/) - phones; [NFX on Warmly (investor promotion)](https://nfx.com/post/why-nfx-invested-warmly) - promotion
- [a16z: Adding Top Down Sales](https://a16z.com/the-20m-to-500m-question-adding-top-down-sales/) - usage to sales signals
