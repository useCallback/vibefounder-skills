---
name: choosing-devtool-model
description: Compares open source, self-hosting, cloud, open-core and usage pricing for a developer or data-sensitive product. Use when a founder asks "should we open source this?", "a customer wants self-hosting", "what do we keep closed?" or "set free, team and enterprise tiers". Not for choosing a licence as legal advice, or setting exact prices.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Choosing a developer-tool model

Prevents open sourcing for stars, with no path to revenue, and free self-hosting support that drains a small team.

## Light path

Ask why the buyer would want the code or their own servers. If no deal, privacy concern or distribution effect is named, recommend staying closed for now and record what would change it.

## Ask

- Build-time (used while making software) or runtime (running while customers use it)? What breaks if it is down?
- Is sensitive data involved? Which deals stalled, and on what words?
- Who uses, who pays, who approves?
- Hosting and support cost if known. Never estimate without saying so.

## Procedure

1. Label build-time or runtime, and how crowded the category is. Write one way to win.
2. Name the benefit: distribution, trust, compliance or recruiting. One primary.
3. List deals that stalled on privacy or lock-in, with evidence.
4. Choose: closed, open with hosted service, open-core (extra enterprise features closed), or open as differentiation.
5. Draw the boundary: what is open, what stays closed (for example the billing and platform code at Supabase). Licence wording goes to counsel.
6. Price self-hosting: compare deal value brought forward with yearly support cost.
7. Set tiers by reader: developer, engineering manager, CTO.
8. Write an export policy so leaving is possible.
9. Measure sales cycle and paid conversion, not stars. Set a review date.

## Decision rules

- Must open (Dessaigne): frameworks, libraries, sensitive-data tools. Optional: APIs and apps. Or open as a different position against a closed leader (PostHog, Supabase, Airbyte).
- Best enterprise fit for openness: sensitive data and a hard trust sale. Buyers may never read code but value the option (YC partners).
- Runtime tools are must-have and usage can grow with the customer (Dessaigne).
- Enterprise tier usually holds single sign-on (SSO), disaster recovery and service guarantees (SLA).
- Charge a high price for self-hosting. Running it reliably can be a moat even when code is open (YC partners).
- Reject services and support as the core revenue; they reward complexity (Dessaigne).
- **Disagreement:** Graham favours openness and APIs broadly; Dessaigne gives category conditions; YC partners see mostly dev tools with exceptions on trust.
- Copplestone says he cannot prove that no-lock-in works, so treat it as a choice.
- Crowded market: have a way to win, yet start and learn.

## Mistakes to check for

- Stars as a goal. Counting on community contributions.
- Hiring a business co-founder by default. YC said 74% of its dev-tool firms had only technical founders versus 45% elsewhere (verify).
- Claiming openness shortened sales. Medplum's "maybe a year" is the speaker's belief.
- No monetisation plan.

## International founders

Open source may let you recruit maintainers worldwide (YC discussion). Check employment rules locally; not reviewed by a lawyer or CPA.

## Output

1. Decision in one line and the buyer reason behind it.
2. Boundary table: component | open or closed | why.
3. Self-hosting sheet: deal value moved forward, support cost, price floor.
4. Tier table: developer | team | enterprise.
5. Export policy, metrics, reversal trigger, questions for counsel.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not pick a licence, promise compliance or change terms; not reviewed by a lawyer or CPA. Draft only.

## Sources

- [Nicolas Dessaigne, Algolia and YC](https://www.ycombinator.com/library/Lu-how-to-start-a-dev-tools-company): category rules, tiers, founder statistic.
- [Paul Graham, Making Startups Powerful](https://paulgraham.com/powerful.html): broad case for openness.
- [YC partners on AI, pivots and hiring](https://www.ycombinator.com/library/N2-startup-advice-ai-gtm-pivoting-how-to-hire): trust case and self-hosting price.
- [Paul Copplestone, Supabase (First Round)](https://review.firstround.com/how-supabase-became-the-essential-infrastructure-for-the-ai-era-paul-copplestone-co-founder-ceo/): boundary and lock-in view.
