---
name: plotting-user-activity
description: Turns an event log into a dot plot (one row per user, one column per day) with patterns, people to call and a B2B seat-risk list. Use when a founder says "show me what each user does", "which accounts may churn", "I have 40 users and a CSV", "what do people who stay do first" or "are the paid seats used". Not for a retention verdict across cohorts; use diagnosing-retention for that.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Plotting user activity

Averages hide that three people use the product and forty tried it once. A dot plot shows every user, every day. David Lieb (YC) argues it can be the only dashboard a company needs until it has hundreds of users.

## Light path

Fewer than about 20 users: draw the grid, name the three most interesting rows, and write one question to ask each person. Stop.

## Ask

1. Which event shows the user received value? Not login, not app open.
2. A CSV with `user_id,date`; optionally `event,account`.
3. For B2B: seats bought per account, and who the champion is (the person inside who pushed for the purchase).
4. Attributes worth comparing: country, platform, plan, source.
5. The last date the log is complete to.

## Procedure

1. Confirm the value event with the founder. If several exist, plot the strictest one first.
2. Remove staff, test and demo accounts.
3. Build the grid with `references/calculation.md`, up to 56 days, ending on a stated date. Filter by event if needed; for B2B add a table `account,seats`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Mask ids. Show real ones only on the founder's own machine, when choosing people to call.
5. Read rows, oldest first. Look for:
   - one day, then nothing;
   - weekday-only or weekend-only groups;
   - rows that become dense after some date, and what happened then;
   - a long streak that stopped;
   - accounts with bought seats and no dots.
6. Compare groups by attribute: rebuild on filtered rows per country or plan. A country where everyone stops early may have a local failure, such as payment or language.
7. Write each pattern as a hypothesis: "people from X stop after day 2 because ...".
8. Choose who to ask: two from a dense group, two from a stopped group, every silent champion.
9. Ask what happened, then write the answer next to the row.
10. When there are too many rows, hand a random sample per segment to each teammate. Google Photos printed samples such as iOS users in France (Lieb).

## B2B risk list

For each account, show: people ever active / seats bought, active in the last 28 days, the busiest user's days per week, champion active or not. Sort by risk.

House rule for order: champion inactive first, then fewer than half the seats activated, then nobody above two days a week for a tool meant for daily work. Adjust to how often the job really occurs.

Example, not a benchmark: Lieb describes a company that sold 10 seats for about $80,000 a year. Three people activated, none used it more than two days a week, the champion left, and the account left too.

## Decision rules

- Use days or finer. Weekly buckets hide the pattern.
- The log shows what happened and whom to ask. Only conversation shows why. Emmett Shear says Justin.tv studied analytics without learning a direction; Lieb gets value from logs. Use both, in that order.
- What heavy users did first is a correlation. Test it with a change (see diagnosing-retention).
- Set an alert for each new signup while numbers are small, so someone sees it the same day. Airtable's founders also watched how use spread inside teams (Andrew Ofstad).

## Mistakes to check for

- Wrong event: opens and logins make a dead product look alive.
- New signups filling the grid, which hides that old rows went quiet.
- Sold seats counted as used seats.
- Judging users who joined this week. The one-day share uses only people observed for 7 days or more.
- Days in mixed time zones. Use one zone and state it.

## Output

1. Event definition, date range, exclusions.
2. The grid (masked).
3. Three to five patterns, each with row numbers and a hypothesis.
4. People to contact, with one question each, as drafts.
5. B2B only: risk table.
6. One-day-only share with numerator and denominator.

## Stop

Do not contact users; draft only. Do not publish or paste ids, names or emails into other tools. If the founder cannot name a value event, stop and settle that first.

## Sources

- [Dot plots](https://www.ycombinator.com/library/Sn-dot-plots-how-to-actually-see-what-your-users-are-doing), David Lieb, YC: method, seat example, Google Photos samples.
- [Talking to users](https://www.ycombinator.com/library/JQ-how-to-start-a-startup-talking-to-users), Emmett Shear, Twitch: limits of analytics.
- [Airtable's path](https://review.firstround.com/airtables-path-to-product-market-fit-lessons-for-building-horizontal-products/), Andrew Ofstad: signup alerts, team spread.
- Privacy, correlation and risk-order notes are house rules.
