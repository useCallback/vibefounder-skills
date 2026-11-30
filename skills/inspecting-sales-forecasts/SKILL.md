---
name: inspecting-sales-forecasts
description: Reviews open deals with evidence for each MEDDIC item, sorts them into commit, likely and stretch, lists deals to drop and questions to ask today, and checks win rate and coverage. Use when a founder says is this deal real, review my pipeline, why did the forecast miss, is our win rate healthy. Not for hiring capacity (planning-sales-capacity) or past losses (diagnosing-lost-deals).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Inspecting sales forecasts

A forecast built on hope fails late. Each deal must show evidence a stranger would accept.

## Light path

One deal: fill the seven items, give the score, category and the two questions that could change it.

## Ask

- Deal list: value, stage, age, people met, last buyer action, next dated step.
- Last forecast versus result; target; counts by segment.
- Source per claim (mail, meeting, opinion). "I think so" counts as unknown.

## Procedure

1. For each deal fill: metrics (value in numbers), economic buyer, decision criteria, decision process, identified pain, champion, competition.
2. Score each 0 unknown, 1 stated by our side, 2 shown by buyer action (house rule). Max 14.
3. Ask why they must act now. Write the event and date.
4. Assign commit / likely / stretch / drop by the rules.
5. Choose the top three or four and get answers the same day.
6. Compare the previous forecast with the result, deal by deal.
7. Review leading numbers: meetings, qualified pipeline, new-customer pipeline, win rate, time in stage.
8. Split new and existing revenue.
9. Coverage = qualified pipeline / target. Compare with your own win rate: needed coverage is about 1 / win rate.
10. Follow late losses back to qualification.

Checkpoint: any commit without a signer name goes down one level (house rule).

## Decision rules

- **Hard stops** (Degnan, Cranney): no champion, no deal. No compelling event, no commit. No competition listed means not inspected; doing nothing is a competitor.
- **Rhythm** (Snowflake practice): weekly Monday call; from week seven look to next quarter. Fits quarterly sales.
- **In a shock:** ask how it affects the project and sort into no change, delayed, unknown (a16z, 2020).
- **Order of attention:** forecast accuracy, then top of funnel; renewals lag.
- **Win rate.** Abel: enterprise qualified-to-signed 25-35%; above may mean price is too low. About another 25% of lost deals return after a year. Client experience, not a benchmark; her per-stage losses do not multiply to that rate, so use only the end-to-end rate.
- **Stage weights** quoted by Abel (intro 10%, proposal 50%, contracting 80%) are illustrations. Use your own history when you have 20+ closed deals (house rule).
- **Outbound interest** of 5-7%, range 2-15%, for mature programs (Abel). Volume depends on win rate.
- **Method or freedom?** Degnan allows looseness in very fast growth but installs method before growth flattens. Choose by whether demand still exceeds capacity.
- **Small numbers:** with fewer than 10 closed deals, give a range and say so.

## Mistakes to check for

- Hearing only good news. Trusting a quiet champion. Counting maybe as half a yes; it is worse than no (Abel).
- CRM stages used as the sales plan (she estimates 90% do).
- Revenue growth hiding weak new-customer pipeline: Snowflake missed new-customer goals while hitting revenue, and later slowed.
- Facts taken from a slide only. Managers who report spreadsheets but cannot sell.

## Output

1. Evidence table: deal, seven items with score and source, why now, next step and date.
2. Commit / likely / stretch totals, with the deals named.
3. Drop list with reason and a polite closing message draft.
4. Today's questions for top deals.
5. Win rate, coverage, forecast error; sample sizes shown.
6. One cause of the last miss.

## Stop

- Do not change a CRM or contact a buyer; draft only.
- Forecasts given to investors or lenders need finance review.
- If evidence is missing on most deals, deliver the question list, not a number.

## Sources

- [Chris Degnan, ex Snowflake CRO (First Round)](https://review.firstround.com/executive-function-chris-degnan-cro-snowflake/) - method, rhythm, hard stops; [Mark Cranney, a16z Field Sales Boot Camp](https://a16z.com/go-to-market-boot-camp-for-startups-field-sales/) - champion
- [a16z: 16 selling questions (2020)](https://a16z.com/16-questions-for-selling-in-covid-19/) - shock sorting; [Lindsey Scrase, Checkr COO](https://review.firstround.com/what-startups-get-wrong-about-enterprise-lindsey-scrase-coo-checkr/) - new versus existing
- [Jen Abel, enterprise sales](https://www.youtube.com/watch?v=YS9In813jJ0) and [Jen Abel, founder-led sales](https://www.youtube.com/watch?v=969dwgu98qc) - rates with limits; [Jeanne DeWitt Grosser, Vercel COO (promotes Vercel)](https://www.youtube.com/watch?v=RmnWHz8HD74) - outbound and evidence
