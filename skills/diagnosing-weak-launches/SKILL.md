---
name: diagnosing-weak-launches
description: Finds whether a disappointing launch is a reach, message or product problem and plans one change at a time. Use when a founder says "our launch gets clicks but users leave", "nobody came", "is this marketing or product?" or "our references do not match our customers". Not for page design fixes, see reviewing-landing-pages, or cohort analysis, see diagnosing-retention.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Diagnosing weak launches

Prevents blaming awareness for a product that does not deliver, and rebuilding a product that nobody saw.

## Light path

Ask for visits, signups, first useful action and returns for the launch. Point at the largest loss and suggest one test.

## Ask

- What exactly was promised, where, and to whom?
- Counts per step and per source. Blank is fine; never fill gaps.
- What happened in the first session, and who returned?
- Reference customers: are they the same type as the new buyers?

## Procedure

1. Write the promise by customer type and source.
2. Compute step rates per promised use: traffic to activation, activation to retention. Report counts next to rates.
3. Grade three pieces separately: attractive message, reach, delivered experience (Cagan).
4. Scan the site for defensive content: tips to make it faster, long "is it right for you" pages.
5. Compare the benefit to the end user with the benefit to the builder or buyer.
6. Match references to the target segment.
7. Name the largest loss and assign one owner: reach, message or product.
8. Change one variable a week. Log hypothesis, change, result.
9. Checkpoint: if several levers do nothing, write the assumption that must be false and test that next.

## Decision rules

| Pattern | Likely problem | First move |
|---|---|---|
| Few visits | Reach | New channel or personal outreach |
| Many visits, few signups | Message | Rewrite promise, test with strangers |
| Signups, no first value | Onboarding or product | Watch people; `running-usability-tests` |
| First value, no return | Product or wrong user | Interview leavers; `diagnosing-retention` |
| Only one segment returns | Wrong target | Re-aim, do not rebuild for all |

The table is a house rule. It suggests where to look; it does not prove cause.
- Exceeding the promise is fine, failing it is not (Cagan).
- Have referenceable customers at launch; measure satisfied customers, not delivered prospects (Cagan).
- Filter for users with an urgent problem before judging the rest (YC partners).
- Macromedia Flex (2005 case) was sold for consumer web apps while the end-user experience was slow. Better advertising would not fix that.

## Mistakes to check for

- Changing five things at once.
- Reading a rate from a handful of users.
- References from another segment.
- Sales pushing the product into the wrong market.
- Friendly first users counted as demand.

## Output

1. Promise vs experience table by segment.
2. Funnel with counts, rates and "not enough data" flags.
3. Verdict: reach, message, product or undetermined, with evidence for and against.
4. Fix owner and a one-variable log for three weeks.
5. The assumption to test if none works.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Stop when data is missing for the key step; name what to log. Draft only; contact nobody.

## Sources

- [Marty Cagan, Lipstick on a Pig](https://www.svpg.com/lipstick-on-a-pig/): symptoms and Flex case.
- [Marty Cagan, Product vs. Marketing](https://www.svpg.com/product-vs-marketing/): three-piece model.
- [YC partners, Launch Sooner](https://www.ycombinator.com/library/LG-why-startup-founders-should-launch-companies-sooner-than-they-think): one variable at a time.
- [Kat Manalac, YC](https://www.ycombinator.com/library/Ir-the-best-way-to-launch-your-startup): finding acute users.
