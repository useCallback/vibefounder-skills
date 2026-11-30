---
name: generalizing-custom-work
description: Compares custom deployments to find a shared product primitive, what stays local and how to test it. Use when a founder says "turn these three custom deployments into one feature", "what is the abstraction?" or "build a demo-led roadmap". Not for deciding whether to take custom work, or single requests, see triaging-feature-requests.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Generalizing custom work

Prevents a core product shaped by one customer, and an elegant platform that the people deploying it avoid.

## Light path

With one customer only: record the local fix, do not generalize, and name two others to compare with.

## Ask

- Local solution, outcome, hours spent, at least two other plausible customers.
- Who deploys it, and how much they change each time.

## Procedure

1. Describe the local solution and its outcome in user terms.
2. Bring in field people from several other plausible customers.
3. Compare workflows. Find the operation shared by things with a given property.
4. Move customer-specific words into configuration.
5. Build the general version for the original and other sites.
6. Send builders into the field until deployers choose it voluntarily.
7. Add it to one continuous customer-story demo; show handoff friction between parts.
8. Measure: hours to second and third deployment, reuse share, deployer opt-in rate.
9. Checkpoint: if hours do not fall, the abstraction is wrong or premature.

## Decision rules

- One customer cannot settle the abstraction. Deployers are product customers too (McGrew).
- A demo should make a viewer want to take it from you.
- The next deployment should take less effort. If not, stop adding to the core.
- Local fix simple, core broader: a tension to manage, not an error.
- Palantir replaced fixed tables with objects, properties, media and links, plus a per-customer ontology (vocabulary). One long demo story forced features to fit together.
- Keep local whatever only one customer needs and is cheap to keep (house rule).

## Mistakes to check for

- Overfitting the core to one customer.
- Product team inventing in isolation.
- Elegant platform deployers avoid; opt-in is the test.
- Counting custom revenue as product fit.
- Contract terms that give the customer ownership of shared code; ask counsel.

## Output

1. Comparison: step | site A | site B | site C | shared? | local word.
2. Shared primitive in one sentence, and the keep-local list.
3. Configuration list: value | who sets it.
4. Test plan with two sites and success measures.
5. Demo story outline in five scenes, marking where handoffs break.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Fewer than two comparable customers: stop and list who to ask. Do not expose one customer's data or words to another; anonymise. Intellectual property questions go to counsel (not reviewed by a lawyer or CPA).

## Sources

- [Bob McGrew, ex-Palantir (YC)](https://www.ycombinator.com/library/Mt-the-fde-playbook-for-ai-startups-with-bob-mcgrew): method and Palantir example.
