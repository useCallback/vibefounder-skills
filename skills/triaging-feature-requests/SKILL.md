---
name: triaging-feature-requests
description: Traces feature requests to the underlying problem and returns build, solve differently or ignore decisions. Use when a founder says "customers want a plugin, should we build it?", "turn these 30 requests into problems" or "our biggest customer demands feature X". Not for planning a build cycle, see running-product-cycles, or setting up support, see running-support-loops.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Triaging feature requests

Prevents a product made of other people's solutions, where each new feature hides the original problem.

## Light path

For one request: ask who asked, what happened just before, and how they would know it worked. Restate it as a problem and give two solutions, one of them not building.

## Ask

- Requests in the customer's own words, with requester, segment and paying status.
- The target segment for this release.
- Effort estimates from the builders. Do not invent them.

## Procedure

1. Log each request word for word: requester, segment, paying or not, moment it arose.
2. Ask why, up to five times. Stop at a constraint the customer did not choose.
3. Ask how the requester measures success. Restate the outcome with no "how".
4. Check whether your own product caused it (slow, unclear, not trusted).
5. Group by cause. Count distinct target-segment customers per cause, not requests.
6. Write at least two solutions per cause, including none and a simpler fix.
7. Tag enabler (keen users become much happier) or blocker (a fitting user cannot adopt).
8. Score: customers sharing the cause x frequency x severity / effort, each on a stated scale (house rule). Show the raw request count beside it.
9. Decide: build, solve differently, ignore for now. Draft a reply for each requester.

## Decision rules

- Users bring good problems and poor solutions (Alstromer). They have no reason to refuse a feature you offer.
- A request outside the release's main persona goes out (Cagan, citing Patton).
- Mostly work enablers; scan blockers periodically (Saarinen). A fitting user who cannot log in is a blocker: Linear found this with Google-only login.
- Ignore developers who say they could build it in a week (Dessaigne).
- A complaint that the tool was missing or down is a good sign: it is needed.
- A mid-level sponsor may ask for what is easy rather than what matters (McGrew). Ask what their boss would miss.
- **Fans or critics?** Saarinen studies why fans like it; Glasgow digs for negatives. House rule: negatives from fitting users are evidence, from others noise.
- Webflow asked five whys about a plugin request and built its own visual CMS (content tool) in 2015; it reported monthly revenue up 25% within a month. One case.

## Mistakes to check for

- Sales-promised requirements turning the product into custom software.
- Counting one loud account ten times.
- Agreeing in the call.
- Writing "needs an export button" as the problem.

## Output

Table: verbatim request | who, segment, paying | cause | in-segment customers | enabler or blocker | options incl. none | decision | reply draft. Then the top three causes, what was not asked, and follow-up questions.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not promise dates or send replies. If a contract already promises the feature, stop and ask counsel (not reviewed by a lawyer or CPA).

## Sources

- [Bryant Chou, Webflow (First Round)](https://review.firstround.com/webflows-path-to-product-market-fit-lessons-on-creating-a-market-with-rigorous-customer-empathy/): five whys. [Karri Saarinen, Linear (First Round)](https://review.firstround.com/linears-path-to-product-market-fit/): enablers and blockers. [Ryan Glasgow, Sprig (First Round)](https://review.firstround.com/8-product-hurdles-every-founder-must-clear-this-pm-turned-founder-shares-his-playbooks/): looking for negatives.
- [Adora Cheung, Homejoy (YC)](https://www.ycombinator.com/library/dS-how-to-start-a-startup-building-product-talking-to-users-and-growing): feature pile-up. [Gustaf Alstromer, YC](https://www.ycombinator.com/library/Iq-how-to-talk-to-users): problems over solutions. [Nicolas Dessaigne, Algolia and YC](https://www.ycombinator.com/library/Lu-how-to-start-a-dev-tools-company): developer advice.
- [Marty Cagan, Patton's advice](https://www.svpg.com/pattons-advice-for-product-managers/) and [Marty Cagan, What Product Management Is Not](https://www.svpg.com/what-product-management-is-not/): what versus how, requirements trap. [Bob McGrew, ex-Palantir (YC)](https://www.ycombinator.com/library/Mt-the-fde-playbook-for-ai-startups-with-bob-mcgrew): sponsor requests.
- [Marty Cagan, The nature of product](https://www.youtube.com/watch?v=h-KVGHoQ_98): success measure behind a request.
