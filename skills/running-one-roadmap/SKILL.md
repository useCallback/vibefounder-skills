---
name: running-one-roadmap
description: Builds one company roadmap from a full project inventory, with a cut list, dependency map, founder review calendar, ship-date status and a launch story. Use when a founder says "too many teams ship and customers notice nothing", "build our one company roadmap", "set up founder product reviews", "CEO reviews without micromanaging", or "plan two launches a year". Suits teams whose work depends on each other; not for separable products (running-parallel-bets) or pre-product startups.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Running one roadmap

Many busy teams can produce nothing a customer notices. The cause is often shared dependencies and no single plan, not slow people.

## Light path

Put every project in one sheet with an owner and a customer-visible result. Mark the ones without either. If the founder cannot list them all, report that as the first finding.

## Ask

- Every project, including small and forgotten ones; its owner and original advocate.
- What depends on what.
- Dates promised outside the company.
- How much time the founder can truly spend on reviews each week.

## Procedure

1. Put every project in one sheet.
2. Keep a fraction. Merge teams onto fewer outcomes.
3. Map shared dependencies and duplicated services.
4. Draw one roadmap: next month fixed, later months provisional.
5. Write the customer story early. If a project does not appear in it, ask why it exists.
6. Pair product with marketing from the start: distribution, demo, teaching.
7. Give each project a review rhythm: 1, 2, 4, 8 or 12 weeks.
8. Use `references/calculation.md` to find weekly review hours, owner load and circular dependencies. Adjust rhythms until the load fits.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
9. In reviews, look at partly assembled work. A program lead marks green, yellow or red for **ship date only**.
10. Clear the blocked person live and name an owner.
11. Package releases. Hold capacity back for shocks.
12. Refresh monthly.

## Decision rules

Airbnb's version, as told by its CEO (one company, not a benchmark):

- two-year roadmap refreshed monthly; releases around May and October/November;
- budgeting limited to a week or two;
- about 20% of listed work kept;
- nothing ships off the roadmap except some infrastructure;
- leaders are expert in the work, with no pure people managers;
- about 80% large steps and 20% improvements (a metaphor, not a statistic);
- every A/B test needs a hypothesis;
- health check: how close are engineering and marketing?

| Condition | Choice |
|---|---|
| Parts share data, screens or services | One roadmap, founder reviews |
| Products have separate customers and code | Autonomous teams, see `running-parallel-bets` |
| Preview products with fast feedback | Low process; Anthropic's product lead describes this |
| Lean team of experts | Delegate more; AppLovin's CEO calls founder mode a reaction to bloat |
| Review load above founder's real hours | Lengthen rhythms or cut projects, never skip silently (house rule) |

The conditions combine claims from Chesky, Storonsky, Wu and AppLovin's CEO; the split by separability is a house rule.

Being in the details means knowing, not dictating. Horowitz supports founder engagement and rejects it as a reason to refuse senior hires.

## Mistakes to check for

- Green read as market success. It only means on time.
- Marketing invited after the build.
- Projects that outlived an advocate who left.
- Queues at shared services that lead teams to copy the service, then to politics.
- Two separate teams for the two sides of one marketplace.
- Founder delegating the thing they do best.
- Expecting relief soon: Chesky says the first one to two years were harder.
- Copying a post-crisis reset without the crisis. Airbnb had lost about 80% of business in eight weeks in 2020, and staff had reported 80 hours of work for 20 productive (his recollection).

## Output

| Project | Owner | Customer result | Depends on | Keep / merge / stop | Status | Review |
|---|---|---|---|---|---|---|

Then: the rolling roadmap (fixed month, provisional months), the launch story in one paragraph, weekly review hours, the dependency warnings, reserve capacity, and drafts for people whose project stops.

**Review note (one line each):** what was seen, what is blocked, who unblocks it, by when.

## Stop / limits

Draft only; do not announce cuts. If stopping work ends jobs, use `planning-closure-or-layoff` and counsel; not reviewed by a lawyer or CPA. Stop if fewer than about three projects exist (house rule); a list is enough.

## Sources

- [Brian Chesky's new playbook](https://www.youtube.com/watch?v=4ef0juAMqoE), Airbnb CEO: the main sequence, his own account.
- [Horowitz](https://www.youtube.com/watch?v=dFT4xj57D7U): engagement and senior hires.
- [Nik Storonsky](https://www.youtube.com/watch?v=IXubBqd8uXs), Revolut; [AppLovin CEO](https://www.youtube.com/watch?v=dlPCz8Jwypw); [Cat Wu](https://www.youtube.com/watch?v=PplmzlgE0kg), Anthropic: opposing models.

All are auto-captioned videos by people describing their own companies; verify numbers.
