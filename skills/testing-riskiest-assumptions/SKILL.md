---
name: testing-riskiest-assumptions
description: Turns a startup idea into a one-page test of its single riskiest assumption, with the smallest item sold, the cheapest honest test, a pass line written in advance and the next risk. Use when a founder says "test my idea before I write code", "what is the riskiest assumption", "is this MVP too big", "what is the least I can build to learn this", "test this tonight" or "prototype or MVP". Not for delivering a service by hand over weeks (running-manual-pilots) or comparing several ideas (preselling-competing-ideas).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Testing riskiest assumptions

Most first versions test the whole company at once, so a failure teaches nothing. Test one fatal assumption.

## Light path

Ask: "which single fact, if false, ends this?" Then: "what could you do by Friday that would show it false?" Write the pass line before starting. Done.

## Ask

- The idea and exactly what one customer would buy first.
- What is already known, with evidence.
- Time, cash, tools, and an audience you can reach.
- Any safety, licence or payment rule that applies.

## Procedure

1. Name the atomic unit: the smallest specific thing a customer buys, not the value statement. Make it niche (Biyani).
2. List every assumption that kills the company if false.
3. Rank by chance of being false x damage / cost to test (house rule). Pick **one** primary. Two or three others may be tested by accident, but with no primary the result is inconclusive.
4. Classify: demand, price or margin, execution, regulation.
5. Choose the test:

| Risk | Test |
|---|---|
| Demand | Page with a phone number or payment, shown where users gather |
| Price or margin | Sell one real unit at the real price |
| Execution | Deliver by hand, openly |
| Usability | Clickable prototype, goal given, no instructions |
| Feasibility | Technical spike with a hard end date |
| Regulation | Interviews: mapping-regulated-markets |

6. Remove everything that does not bear on the assumption.
7. Write pass line, deadline, capacity and what each result will change.
8. Run it. Contact every new user.
9. Record result. Ask which risk is now the largest; loop.

**Checkpoint:** "Would a fail change our plan?" If no, the assumption is wrong. Choose again.

## Decision rules

- Money paid up front is the strongest signal. A public launch counts only if it adds learning.
- Borrow a partner's audience to avoid building marketing, and note that the result may reflect the partner's trust, not your offer (house rule).
- AI product: people in the loop and proof of payment before paying to train models (Chaubard).
- Plan only for the next tenfold level of use.
- A test raises the odds; it does not prevent failure (Biyani).

**Disagreements, kept apart**

- *Evidence first?* Biyani, YC and Chaubard say yes. Thiel doubts lean iteration and surveys and wants a very large improvement. Branch: cheap incremental or sales-led ideas, test preference; a technical leap where asking takes longer than the window, test feasibility.
- *How fast?* DoorDash and Kubecost launched in hours or days. WorkOS, Airtable, Canva and Color took much longer. Branch: unknown demand that is cheap to fail, go fast; trust, completeness or scientific rigour, go longer with users involved. Airtable says it perhaps waited too long.
- *Secrecy:* building in secret hides real reactions (Graham on the Segway).

## Mistakes to check for

- Testing what you are already good at.
- Rebuilding an incumbent as the "test".
- A page that implies a finished product: say "early access" or "taking first customers". Refund if you cannot deliver (house rule).
- Many small rapid payments on a new account, which can trigger closure (DoorDash story).
- Safety-critical services with no real safeguards.
- Moving the pass line after seeing results.

## Examples, not benchmarks

Maven ran one course with a partner: 9 of 10 rating, over $150,000 in the first cohort. Focal spent three months on people-tracking; stores would not pay. Zum had over 300 parents in 24 hours; Kubecost over 150 users in days. Cagan gives a prototype phase of three weeks to two months.

## Output

One page: atomic unit | assumptions ranked | primary | test | what we will not build | pass line, deadline, capacity | honest wording shown to users | result | next risk.

## Stop and limits

Stop at one page. Draft the page or message; do not publish, charge or contact. Health, finance, transport and children's services may need permission even for a test: ask counsel; not reviewed by a lawyer.

## Sources

- [Is Your Startup Idea Any Good? (First Round, several founders)](https://review.firstround.com/unconventional-tactics-for-validating-your-startup-idea/): Biyani's minimum viable test
- [10 Habits PhDs Must Unlearn (Francois Chaubard, YC)](https://www.ycombinator.com/library/ik-10-habits-phds-must-unlearn-to-build-a-startup): people in the loop, Focal
- [Competition is for Losers (Peter Thiel)](https://www.ycombinator.com/library/dT-how-to-start-a-startup-competition-is-for-losers): the dissent
- [Getting Started, Press, Things That Don't Scale (Stanley Tang, DoorDash; Walker Williams, Teespring)](https://www.ycombinator.com/library/JL-how-to-start-a-startup-getting-started-getting-press-and-doing-things-that-don-t-scale): DoorDash and Teespring tests
- [Zum's Path to PMF (Ritu Narayan, CEO)](https://review.firstround.com/zums-path-to-product-market-fit/), [Kubecost's Path to PMF (Webb Brown, CEO)](https://review.firstround.com/kubecosts-path-to-product-market-fit-how-the-co-founders-validated-their-idea-with-100-customer-conversations/): fast launches
- [Startup Product Management (Marty Cagan, 2005)](https://www.svpg.com/startup-product-management/): prototype phase
- [Talking to Users (Emmett Shear, Twitch)](https://www.ycombinator.com/library/JQ-how-to-start-a-startup-talking-to-users): payment and add-on tests
- [WorkOS's Path to PMF (Michael Grinich, CEO)](https://review.firstround.com/workos-path-to-product-market-fit/), [Airtable's Path to PMF (Andrew Ofstad)](https://review.firstround.com/airtables-path-to-product-market-fit-lessons-for-building-horizontal-products/), [Canva's Path to PMF (Cameron Adams)](https://review.firstround.com/canvas-path-to-product-market-fit-2/), [To Learn a New Market, Start by Building (Othman Laraki, Color)](https://review.firstround.com/to-learn-a-new-market-start-by-building-your-product/): slow path
- [The Trouble with the Segway (Paul Graham)](https://paulgraham.com/segway.html): secrecy
