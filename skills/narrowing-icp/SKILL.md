---
name: narrowing-icp
description: Finds the ideal customer profile by contrasting people who loved the product with people who did not, and produces about five yes or no criteria, an exclusion list, signup screening questions and a gate for expansion. Use when a founder says "some love our prototype and others shrug, who is our ICP", "write beta screening questions", "are we too broad" or "who should we say no to". Includes lift steps. Not for ranking existing paying segments (ranking-customer-segments) or brand personas (defining-high-expectation-customers).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Narrowing ICP

An ICP (ideal customer profile) written from imagination cannot be wrong. One built from contrast can be tested and dropped.

## Light path

List five fans and five shruggers. Name two differences you can check before a call. Turn them into two screening questions.

## Ask

- People who tried it, marked enthusiastic or not **by behaviour** (repeat use, payment, referral).
- Known attributes: size, product stage, digital-first or not, one or many products, team size, customer focus, B2B or consumer, plus your own.
- Current outreach results.

## Procedure

1. Write a hypothesis that can fail: role, company size, situation.
2. Put everyone in a table with `enthusiast` yes or no and attributes. Leave unknown cells empty.
3. Compute lift and gap per attribute with [references/calculation.md](references/calculation.md).
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Keep attributes with a large gap, enough people and a reason that makes sense.
5. Write about five yes/no criteria and an exclusion list.
6. Test with cold outreach. Compare reply speed and seniority, not only rate.
7. Put criteria into signup questions; admit only matches. Tell the others honestly that it is not for them yet.
8. If the hypothesis dies, record why and take the next.
9. **Expansion gate** (Palan): acquisition cost, engagement, monetisation and churn all healthy in segment one.

**Checkpoint:** would each criterion let a stranger sort a list of 20 companies? If not, it is too vague.

## Decision rules

- Gong's first filter, as a model of precision: B2B software, North America, ticket $1,000 to $100,000, selling in English, by video call.
- LTV:CAC (lifetime value against cost to win a customer) of 3 or more is healthy in Palan's view.
- Quickest adopters or highest payers? Graham usually picks quickest.
- Keep a visible path from the niche to larger segments.
- Reply evidence: Retool assumed FileMaker developers, sent a few hundred emails and got about three replies. Real users wrote React or JavaScript.

**Disagreement, kept apart**

Noon wants one shared buying reason. Retool's customers had very different uses, and he names it as an exception. Branch: a horizontal platform shares a kind of job (for example "internal tools"), everyone else shares a use.

## Mistakes to check for

- Praise from 50 enthusiasts called a market.
- A valuable feature used once.
- Many profiles at the same time, producing a bloated product (early Clay).
- Attributes you only learn after the sale: they cannot screen.
- Small samples: the calculation flags them. Treat those rows as questions.
- Screening on protected personal traits. Use business attributes.

## Example, not a benchmark

Webflow narrowed from all app building to freelance designers' websites after a YC rejection.

## International founders

Language, selling method and ticket size can be criteria, as in Gong's filter. Choose them on evidence and not because you happen to live there.

## Output

1. Hypothesis and status.
2. Lift table with counts and flags.
3. Criteria sheet, exclusion list, three to five signup questions.
4. Outreach test plan.
5. Expansion gate and who decides.

## Stop and limits

Differences found after looking at many attributes are leads, not proof: confirm on new people. Do not send outreach. Once chosen, use holding-icp-commitment.

## Sources

- [Productboard's Path to PMF (Hubert Palan, CEO)](https://review.firstround.com/productboards-path-to-product-market-fit/): dimensions, gate
- [Retool's Path to PMF (David Hsu, CEO)](https://review.firstround.com/retools-path-to-product-market-fit-lessons-for-getting-to-100-happy-customers-faster/): hypothesis loop
- [Gong's Path to PMF (Eilon Reshef, CPO)](https://review.firstround.com/gongs-path-to-product-market-fit/): precise first filter
- [Do Things that Don't Scale (Paul Graham)](https://www.ycombinator.com/library/96-do-things-that-don-t-scale): contained first market
- [The Most Honest Lessons About the Path to PMF (Varun Anand, Clay)](https://review.firstround.com/the-most-honest-lessons-about-the-path-to-product-market-fit/): too many profiles
- [Webflow's Path to PMF (Bryant Chou)](https://review.firstround.com/webflows-path-to-product-market-fit-lessons-on-creating-a-market-with-rigorous-customer-empathy/): narrowing
- [Material Security's Path to PMF (Ryan Noon, Abhishek Agrawal)](https://review.firstround.com/material-securitys-path-to-product-market-fit/): one shared reason
