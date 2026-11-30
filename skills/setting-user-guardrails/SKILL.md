---
name: setting-user-guardrails
description: Defines good, bad and deceptive user states and pairs the main metric with guardrails and stop rules. Use when a founder says "our north-star rose but people hate it", "set feed guardrails", "write what we will not optimise" or "is engagement the wrong metric?". Not for cohort maths, see diagnosing-retention.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Setting user guardrails

Prevents a number going up while users feel worse and the best users leave.

## Light path

Ask for the main metric and one way it could rise for a bad reason. Add one guardrail and one stop rule.

## Ask

- Who is the user and what lasting benefit do they get?
- Main metric, revenue source and who can stop a feature.
- Evidence on regret, complaints, hidden controls.

## Procedure

1. Write the purpose: user, lasting benefit, and what is outside the purpose.
2. Describe good states, bad states, and deceptive states that look like success.
3. Pair the main metric with retention, regret, quality and user control.
4. Ask a sample after use: are you glad you spent this time? Keep the wording neutral.
5. Check whether revenue rewards the bad state.
6. Name one decision owner.
7. Set the review date, the guardrail level and what happens when it fails: alter or end.
8. Make controls findable inside the product.

## Decision rules

- No single engagement target.
- Altman's stated test for Sora is whether most users feel better off over six months. It is an aspiration in a promotional post.
- **Complaints or metrics?** YC hosts criticise engagement; a Facebook protest coincided with higher metrics. Separate dislike of change from later regret and best-user churn (house rule).
- Search can succeed through a fast exit, so short visits may be good.
- A trust badge should mean one thing. X's paid badge confused trust (Blomfield and Lieb).
- Guardrails need a level set before results are seen (house rule).

## Mistakes to check for

- Controls that need off-site instructions.
- Feature outside the product's purpose.
- Regret measured by asking only happy users.
- Writing principles with no owner or stop rule.
- One metric that rewards tricks, such as dark patterns that trap users.

## Output

1. Purpose line and "we will not optimise" list.
2. Table: state | looks like | really is | metric that shows it.
3. Guardrail sheet: metric | level | owner | action if it fails | review date.
4. Two after-use questions and who is asked.
5. Open questions where data is missing.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

For minors, health, self-harm or addiction-like harm, stop and refer to qualified experts. Regulatory duties may apply by country (not reviewed by a lawyer or CPA). Draft only; do not remove or ship features.

## Sources

- [Tom Blomfield and David Lieb, Twitter vs. X (YC)](https://www.ycombinator.com/library/Ls-twitter-vs-x-product-lessons-for-startup-founders): metric and badge critique.
- [Sam Altman, Sora 2 (self-promotional)](https://blog.samaltman.com/sora-2): stated principles, self-promotional.
