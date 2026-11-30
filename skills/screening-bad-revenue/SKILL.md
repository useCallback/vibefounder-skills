---
name: screening-bad-revenue
description: Produces an accept, reshape or decline memo for a deal, or sorts claimed ARR into committed, cancellable, usage and one-off. Use when a founder says should we accept this on-prem deal, a big customer wants custom work, will this ad partner hurt us, does this ARR deserve a forecast, score good and bad revenue. Not for choosing a whole market (deciding-upmarket-move) or accounting treatment.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Screening bad revenue

Money can buy your roadmap. Check what a deal costs the other customers, and whether the revenue will still be there.

## Light path

One deal: name who else needs it, hours to serve, effect on users, answer accept / reshape / decline.

## Ask

- Deal value, term, custom requests, hosting, support expectation, sponsor.
- Team hours and cost, current customers who need the same.
- For ARR: each contract, start, opt-out date, paid, usage, renewal. Blanks stay blank.

## Procedure

**A. Deal memo**

1. Effect on customer experience: better, neutral, worse.
2. Classify: standard, strategic discovery, custom special.
3. Forecast build, support, security and roadmap load for two years.
4. Would you want ten of these?
5. Net = contract value - delivery - support - opportunity cost. Opportunity = ideal customers the same time could win.
6. Find a reshaped version: less scope, standard hosting, paid discovery, exit clause.
7. Decide, with the condition that would change it.

**B. ARR (yearly recurring revenue) check**

1. List each line. Label committed, cancellable (opt-out open), usage, one-off (pilot, services).
2. Check use in the last 30 days and renewal date.
3. Forecast only supported classes; show others apart.
4. Report ARR by class and the share with live use.

Checkpoint: if the sum of "committed and used" is far below the headline, correct the headline before using it.

## Decision rules

- **Good revenue** is neutral or better for customer experience (Cagan).
- **Custom work?** Cagan rejects specials. The forward-deployed school accepts them. Resolver: generalisable, high value and measured for reuse; see `deciding-forward-deployed-engineers`.
- **Logo size is not a reason.**
- **Hourly-paid attention** crosses into consulting (Graham).
- **Not ARR:** a monthly figure or a peak day multiplied. The host's illustration: one $10k day becomes "$3.6M".
- **Long contracts unused?** Degnan and Peets: contracts buy time against rivals. Lemkin (as quoted): unused multi-year deals are delayed churn. Both make usage the evidence.
- **Pay sellers** on committed contracts, with part tied to use; see `designing-sales-comp`.
- **NPS** (recommendation score) = % of 9-10 minus % of 0-6. Happy customers can still lose you money, so do not use it alone.
- **House rule:** decline when fewer than three target customers would use the work and net is below winning standard deals.

## Mistakes to check for

- One customer's scope becoming the roadmap.
- Booked but unused contracts counted as growth.
- Reselling models at a negative margin.
- One-year experimental AI budgets projected forward.
- Reading "strategic" as a price.
- Saying yes to on-premise without support cost.

## Examples

Sentry's handling of Uber and Best Buy is described by Cramer. Harness "broke up" with Netflix (mention only). Single cases.

## Output

**Memo:** decision; effect on users; class; two-year load table; net against standard deals; reshaped offer text; stop condition.
**ARR sheet:** customer, class, amount, opt-out end, usage, renewal, include yes/no; totals by class; one corrected sentence for updates.

## Stop

- Revenue recognition and investor statements: accountant and counsel. Not reviewed by a lawyer or CPA.
- Do not cancel, sign or tell the customer; draft only.
- If past updates overstated ARR, tell the founder to raise it with counsel promptly.

Related: `designing-pilots`, `closing-first-deals`.

## Sources

- [Marty Cagan, SVPG: Measuring Product Managers](https://www.svpg.com/measuring-product-managers/) - good revenue, NPS
- [First Round: 30 pieces of advice, 2025](https://review.firstround.com/the-30-best-pieces-of-company-building-advice-we-heard-in-2025/) - decline cases (Cramer); [First Round: honest lessons on fit](https://review.firstround.com/the-most-honest-lessons-about-the-path-to-product-market-fit/) - Harness mention
- [Paul Graham](https://www.ycombinator.com/library/96-do-things-that-don-t-scale) - consulting line
- [Chad Peets and Chris Degnan (they sell team-building services)](https://www.youtube.com/watch?v=vRPBhik_AXU) and [Jeanne DeWitt Grosser, Vercel COO (promotes Vercel)](https://www.youtube.com/watch?v=RmnWHz8HD74) - ARR classes, usage evidence
