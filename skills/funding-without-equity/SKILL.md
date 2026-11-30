---
name: funding-without-equity
description: Compares ways to fund a startup before or instead of selling shares and calculates the revenue that covers founders' living costs (ramen profitability). Use when a founder asks "can we bootstrap this", "how much revenue lets us survive", "should we take consulting work", "non-dilutive options before a seed", or "are we a product company or an agency". Not for grant writing, loan advice or tax.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Funding without equity

The failure here is bootstrapping by accident: service work that pays the rent, builds nothing, and has no end date. The fix is a number, a rule on what work counts, and a stop date.

## Light path

Required monthly revenue = (founders' real living costs + unavoidable company costs) ÷ contribution margin, the part of each sale left after its direct cost. Give the gap to today and stop.

## Ask

- Each founder's true monthly cost including tax and dependants, in local currency.
- Company costs, cash, product revenue, service revenue, margin, growth from history.
- Any employer contract, IP clause, or existing customer contract.
- What proof the money must buy.

## Procedure

1. Name the first independent proof and its cost in money and months.
2. Work the steps in `references/calculation.md`. Report the required revenue, gap, and whether cash lasts.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
3. Split revenue into product and labour. For each labour job ask: does it build the one product? If no, count it as a side job.
4. Compare routes in a table: paying customer, design partner, prize or bounty, community, employer project, consulting, grant, debt. Columns: weeks to cash, custom work, IP risk, market learning, chance.
5. Choose one or two. Write a cap on custom work and a date or revenue level when consulting stops.
6. Compare against raising, using `assessing-fundraise-readiness`.

Checkpoint: before any paid pilot, the draft terms must leave product IP with the company.

## Decision rules

- Ramen profitable means living costs are covered. Graham treats it as freedom to choose, not as success. Temporary revenue need not be the final model.
- Charge now when the team lacks focus or when payment is the assumption being tested. Delay charging only if early limits would stop learning. (Kraus said charge from day one; Graham found that too strict.)
- Consulting is a rescue, not a habit: keep IP, sell a defined result, no hourly billing, high price (Graham).
- Employer project: only after reading the employment policy. Ask a lawyer who owns the result.
- Community first is slow but can show demand (Cain).
- Copplestone's rule: until fit, act as though only $100K is in the bank, even after raising.
- If raising later, Graham (2006) suggested taking 50 to 100% more than expected need.

**Is bootstrapping safer?** Misti Cain claims much better survival; the text gives no support for the figure, so do not repeat it. Graham says many bootstrapped companies struggle and only consulting pays reliably. Decide by feasibility: biotech and hardware often cannot.

**Raise at all?** YC's test: venture only if cash is needed first and a very large return is plausible. Otherwise bootstrap and revisit.

## Mistakes to check for

- Counting consulting that teaches nothing about the product.
- Building one customer's private system and calling it a pilot.
- Ignoring unpaid founder time in the cost.
- Grants whose decision comes after the cash runs out.
- Copying another company's living-cost number. Graham's $3,000 for two people is from 2009.

## International founders

Use local living cost, payroll tax and grant rules. Graham's doubt about grants is a US view; some countries fund early companies well. Slidebean's founder ran about 18 months from Costa Rica at roughly $3,500 a month (dated, one company).

## Output

- Break-even number, gap, months, and lowest cash.
- Route table with the chosen one or two.
- Custom-work cap and consulting stop date.
- One sentence: what this does to fundraising leverage.

## Stop and limits

Loans, personal guarantees, immigration work limits, employer IP and tax go to a professional. Not reviewed by a lawyer or CPA. Never suggest household debt as a default. Draft only.

## Sources

- [Ramen Profitable](https://paulgraham.com/ramenprofitable.html), Paul Graham: definition and limits
- [A Fundraising Survival Guide](https://paulgraham.com/fundraising.html), Paul Graham and [How to Fund a Startup](https://paulgraham.com/startupfunding.html), Paul Graham: consulting tradeoffs, grants, family money
- [The 18 Mistakes That Kill Startups](https://www.ycombinator.com/library/8t-the-18-mistakes-that-kill-startups), Paul Graham: raise buffer
- [Supabase interview](https://review.firstround.com/how-supabase-became-the-essential-infrastructure-for-the-ai-era-paul-copplestone-co-founder-ceo/), Paul Copplestone: the $100K rule
- [Six Non-Obvious Ways to Bootstrap](https://www.techstars.com/blog/founder-advice/give-first-week-six-non-obvious-ways-to-bootstrap-your-vision), Misti Cain, investor: alternative routes
- [How to Raise Money lecture](https://www.ycombinator.com/library/dV-how-to-start-a-startup-how-to-raise-money), Marc Andreessen, Ron Conway, Parker Conrad: bootstrap and debt views
- [How Startup Fundraising Works](https://www.ycombinator.com/library/Il-how-startup-fundraising-works), Brad Flora, YC (YC created the SAFE): contrary early-raise case
- [Should Your Startup Bootstrap or Raise Venture Capital?](https://www.youtube.com/watch?v=D81y-kh11oI), YC: when venture makes sense
- [Seed Funding](https://www.youtube.com/watch?v=4RAs9Y5wwDo), Slidebean CEO (promotes Slidebean): small-burn example
