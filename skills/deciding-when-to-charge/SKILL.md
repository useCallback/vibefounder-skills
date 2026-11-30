---
name: deciding-when-to-charge
description: Decides whether to charge now, stay free or stay generous, with evidence gates, a monetization trigger, a runway ceiling, a generosity versus growth calculation, and a giveaway policy for AI products. Use when a founder asks "can we stay free for now", "users love it but we make no money", "charge more or grow faster", "should our free tier be this generous" or "someone wants free credits, yes or no". Not for the amount to charge (pricing-b2b-deals, designing-pricing-tiers).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Deciding when to charge

Free users tell you they like it; payers tell you it matters. But some famous products waited. This separates the two cases and sets a date, so "free for now" does not become forever.

## Light path

B2B with a clear problem: charge the next ten people something. If they refuse, that is information. Stop.

Credits request only: use the giveaway table below. Stop.

## Ask

1. Business or consumer? What is unproven besides payment?
2. Acquisition cost, retention shape, engagement, share who recommend unprompted.
3. Cash, weekly cost, revenue.
4. Cost of serving a free user.
5. A paid thing users already request.
6. Does each free user bring others?

## Procedure

1. Count the major open questions. More than one: charge a small group now, to answer one.
2. Only payment open: check the delay gates.
3. Compute months of free growth you can pay for: cash ÷ (cost − revenue) with free users growing. Keep 6 months aside (house rule; see modeling-runway).
4. If deciding between a higher price and faster growth, calculate with `references/calculation.md` (it has a worked example).
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Ask for evidence that generosity raises growth. Without a test, set generous growth equal to ordinary growth.
6. Name the trigger: a date, a number of weekly users, or a customer asking for a contract.
7. Write the charge test: who, what, price, what would change your mind.
8. Put the decision and trigger where the team sees it. Review on the date.

## Delay gates (Lalit Keshre, Groww; consumer only)

All must hold: near-zero acquisition cost, high retention and engagement, people love it, plenty of money already moving through the activity. He believes such products rarely fail to monetise. Groww had four years with no revenue, then stocks unlocked it. One winner: many who waited are not here to speak.

## Decision rules

- **Charge early:** Michael Seibel and Adora Cheung say free users mislead; Segment's Peter Reinhardt and YC agree for B2B. Free only with an explicit feedback duty and an end date.
- **Delay:** Keshre's gates; a16z for strong organic loops or networks.
- **Product first, sensible model later:** Paul Graham. Sam Altman wants good unit economics soon after monetising, and at least a sensible model before.
- Condition: stage, funded runway, and whether payment is the question you most need answered.
- **Generosity math** (Paul Graham): delay = ln(1 ÷ share kept) ÷ ln(1 + weekly growth). From $1,000 a month at 5% a week, about $160k after two years. Half the price puts you about 15 weeks behind; if it lifts growth to 6% you reach about $214k.
- The formula assumes steady growth. Market size, retention or cash usually end it first; the calculation shows the cash low.

## Giveaways as marketing (Elena Verna, Lovable)

Preconditions: new category, visible surprise in the first session, strong word of mouth, few staff and little paid spend.

1. Find the moment of surprise and let it happen free.
2. Book free model use and credits as acquisition cost, in its own line.
3. Cost per activated user = (free model use + credits) ÷ activated users. Compare with paid.
4. Show gross margin with and without giveaways. She cites about 40% as typical for AI (verify).
5. Re-check about every three months, since models and expectations move.
6. Track returning use before revenue.

| Request | Answer |
|---|---|
| Will teach others: workshop, class, workplace hackathon | yes, small fixed credit |
| Wants to evaluate for a real purchase | yes, dated, with a call |
| Heavy user with no link to others | paid plan |
| Reseller, or breaks terms | no |

Table is a house rule built on her policy. Lovable's growth ($100M yearly revenue by July, $200M four months later) is self-reported; do not use it as a target. Influencer video beat paid social about tenfold there.

## Mistakes to check for

- Copying a survivor.
- Survey love without behaviour.
- "Free beta" with no end.
- Free cost hidden in research spend.
- Giving away in a category with no demand.
- Charging late, then losing nearly everyone: Scribd lost over 90% of users in year five, and then had a business. Plan for the drop.
- Founder posts written by a chatbot as proof of love.

## International

Groww grew in India, where many paid behaviours differ. Where cards are rare, a payment test may measure the payment method, not willingness. Use a local method first (choosing-payment-methods).

## Output

1. Verdict: charge now, charge a group, delay to trigger, or giveaway.
2. Gate table with evidence.
3. Runway ceiling in months, and cash low from the calculation.
4. Trigger, date, owner.
5. Charge test or giveaway policy with ledger line.

## Stop

If runway is under 6 months, do not recommend delay. If taking money needs a licence (finance, health), list questions; not reviewed by a lawyer.

## Sources

- [Groww](https://www.ycombinator.com/library/bb-groww-if-your-customers-don-t-love-it-or-hate-it-you-ve-already-lost), Lalit Keshre. [Safe to be nice](https://paulgraham.com/safe.html), [Earn](https://paulgraham.com/earn.html), [18 mistakes](https://www.ycombinator.com/library/8t-the-18-mistakes-that-kill-startups), Paul Graham.
- [Later-stage advice](https://www.ycombinator.com/library/4q-later-stage-advice-for-startups), [How to succeed](https://www.ycombinator.com/library/89-how-to-succeed-with-a-startup): unit economics, model.
- [AI growth playbook](https://www.youtube.com/watch?v=6qAB6aUMIeA), Elena Verna (promotional). [Building product](https://www.youtube.com/watch?v=C27RVio2rOs), Michael Seibel. [Building, users](https://www.ycombinator.com/library/dS-how-to-start-a-startup-building-product-talking-to-users-and-growing), Adora Cheung.
