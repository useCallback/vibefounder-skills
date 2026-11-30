---
name: diagnosing-retention
description: Builds cohort retention tables from an event log with fixed formulas, gives an honest flat, falling or not-enough-data verdict, and looks for the early action that separates users who stay. Use when a founder says "do people come back", "does our retention curve flatten", "an investor asked for cohorts", "find our aha or magic moment", "users grow every week, is that healthy" or "are we ready for growth spend". Not for SaaS revenue benchmarks (diagnosing-saas-health) or per-user grids (plotting-user-activity).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Diagnosing retention

Total users can rise while every cohort is dying. A cohort is the group of users who first got value in the same week or month. This skill prevents flattering definitions and early verdicts.

## Light path

No log, or fewer than 30 users: do not compute a verdict. List each user, the last day they got value, and who to call this week (use plotting-user-activity). Say that percentages mean little at this size.

## Ask

1. What would you accept as real use if you sat beside the customer? That is the value event. Login, app open and notification click are not.
2. How often should a satisfied person need it? Daily for social, weekly for a utility, quarterly or longer for travel (David Lieb, Adora Cheung).
3. The event log: user id and date per value event, going back to launch.
4. Country, device, channel and customer type, if stored.
5. Who pays. Paying is a late signal; count users who pay and are active.

## Procedure

1. Write down the value event, period and cohort rule before looking at results. Print them on every chart.
2. Export `user_id,date`, value events only, one row per event. Remove staff and test accounts. If the export starts after launch, say that older users appear in the wrong cohort, and remove users known to be older.
3. Build the cohort table with `references/calculation.md`, by week or month. Set the end to the date of the export so quiet days at the end count. The unfinished period is dropped.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Check by hand: pick one cohort and five users, and recompute. Reconcile with the analytics tool. Many tools show rolling retention, or the last return, which looks better.
5. Read the verdict line. It follows one fixed set of older users, at least 30 of them, over the last three periods. "Looks flat" means a fall of 10% or less across them (house rule).
6. The pooled curve mixes different users in each column. Use it as a picture, never as the verdict.
7. Read down the columns: are newer cohorts better at the same age?
8. Not flat: cut by country, device, channel and customer type. One subset may be flat. Repeat the calculation per slice; slices below 30 users are leads for interviews.
9. Name the likely cause: product, wrong people acquired, onboarding, or too few other users nearby. Choose one test.
10. Split each month's change in active users into new, returned and lost.
11. Draw a layer cake: active users by calendar period, one layer per cohort.
12. Repeat every one or two weeks with the same definitions.

## Finding the magic moment

1. Compare first-week behaviour of people who stayed with people who left.
2. Pick one simple early action. Agree on a rough number and stop arguing: Facebook's is told as 7 friends in 10 days (Tom Blomfield, second-hand) and 10 in 14 days (Alex Schultz). Both say precision does not matter.
3. It is a correlation. Change onboarding to push more people to the action, then see if their retention moves.
4. Design for the marginal user who gets no value yet, not for power users (Schultz).
5. B2B variant (Rob Snyder): assume each buyer will leave until event X happens; find X by hand, keep asking whether they would leave. His restaurant example was an alert that prevented a staff member quitting, within two weeks. He finds usage and survey scores are rarely X.

## Decision rules

- Shape first, height second. Low but flat beats high and falling to zero (Blomfield, Lieb).
- Heading to zero: stop growth tactics and go back to the product (Schultz). Flat for a subset: focus on that subset.
- Schultz (2014, verify): e-commerce may be fine at 20-30% monthly active, early social cohorts need about 80%. Compare height only with your own category.
- He found about 10,000 customers give a readable day-by-day curve. The right edge is always noisy.
- In a marketplace, count completed transactions. Buyers and sellers alone can be improved at each other's cost (Adam D'Angelo).
- Early, before enough periods exist: Cheung uses reviews and NPS (a 0-10 recommendation score) as a leading signal; Lieb trusts only curves. Use sentiment only until periods exist, then curves decide.
- Retention is needed but not enough. Also chart weekly percent growth of the main metric (setting-growth-targets).
- Separate proportional sources (invites, word of mouth) from fixed ones (press, ads). Fixed sources do not compound (D'Angelo).

## Mistakes to check for

- Period widened before an investor meeting. Lieb says Bump went from week to month to quarter and fooled itself.
- One point quoted without numerator, denominator and period.
- A "monthly active" measure in the first 30 days, which is 100% by construction.
- A later cell above 100% of its cohort: counting error. A cell may fall and rise again.
- A metric nobody opens, or that has not changed a decision.

## Output

Definitions; count and percent tables; pooled curve with n; verdict with numerator and denominator; newer versus older cohorts; slices; one suspected cause and one test; next review date; what the data cannot show.

## Stop

Give no verdict when the calculation says not enough data. Do not change the definition to get one. Masked ids only; remove personal data before sharing.

## Sources

- [Improve cohort retention](https://www.ycombinator.com/library/LV-how-to-improve-cohort-retention), David Lieb, YC: method, Bump, Google Photos.
- [Growth lecture](https://www.ycombinator.com/library/dU-how-to-start-a-startup-growth), Alex Schultz, 2014: curve, thresholds, marginal user.
- [Consumer metrics](https://www.ycombinator.com/library/KT-consumer-startup-metrics), Tom Blomfield: flat versus zero, 7-in-10.
- [Ideas and what works](https://www.ycombinator.com/library/8B-how-to-start-a-startup-how-to-get-ideas-and-find-what-s-working), Adam D'Angelo: hidden decline, marketplaces, growth sources.
- [Building, users, growing](https://www.ycombinator.com/library/dS-how-to-start-a-startup-building-product-talking-to-users-and-growing), Adora Cheung: leading signals.
- [Finding fit](https://www.youtube.com/watch?v=19qrLchbQEc), Rob Snyder (promotes his book): event X.
