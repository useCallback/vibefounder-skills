---
name: splitting-founder-equity
description: Produces a founder equity discussion script, split proposal with reasons, control and tie-break design, vesting terms for counsel, and a dated departure table with repurchase cost. Use when founders ask "how should we split equity", "is 50/50 fine", "one of us started earlier", "what does she keep if she leaves in month 14" or "single versus double trigger". Not for employee grants (explaining-equity-offers) or investor dilution (modeling-dilution).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Splitting founder equity

Prevents silent resentment, deadlock, and a departed founder holding a large permanent share.

## Light path

Propose equal or near-equal, four-year vesting with a one-year cliff (nothing vests before month 12), a named final decider, and list the two facts that would change it.

## Ask

- Each founder's future time, start date, horizon, salary need and expected role.
- Reasons anyone gives for unequal shares.
- Shares, price paid, vesting start, terms already signed.
- Entity type and country; planned employee pool.

## Procedure

1. Talk before incorporating. Each writes their expected future contribution alone.
2. Start at equal or near-equal. List reasons to deviate and test them below.
3. Design control separately: CEO decides, or one extra share breaks a tie.
4. Choose vesting, cliff, acceleration and pool.
5. Calculate departures at months 6, 12, 14, 24 and 36 with `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
6. Ask each person: if the hard part takes years, will this still motivate you?
7. Plan death, disability, divorce and long absence with counsel.
8. List papers: stock purchase, vesting, IP assignment, any 83(b) election (a US tax filing with a 30-day deadline; use planning-us-compliance).
9. On departure, exercise the repurchase on time and keep proof.

## Decision rules

- Typical US terms: 4 years, 25% at month 12, then 1/48 monthly. Solo founders too (Nathoo, Levy at YC; Stripe Atlas; verify).
- YC treats as weak reasons: idea origin, earlier start, salary gap, age or experience, earlier MVP, who accepted less, money raised earlier, tie-breaking.
- Reluctance to go near equal should raise doubt about the cofounder (Altman).
- Unequal may fit a real later joiner, unequal time, or a large experience gap (Taggar, Lin).
- **Equal or not:** Pestana (Paul Hastings) warns against defaulting to 50/50, citing deadlock and mismatched contribution; about 42% of two-founder teams do it (verify). YC defaults to equal because most work lies ahead. Branch: equal economics when future commitment is equal, plus a named decider; otherwise document the reason.
- **Uncertain commitment:** Wasserman prefers if/then terms for part-time or not-joining cases; Seibel prefers generosity protected by the cliff. Branch: use conditional terms only when commitment is truly uncertain, with counsel.
- **Minimise founders' share:** Khosla describes keeping 15%, giving 15% to magnet people and the rest to hires. An example, not a norm.
- Double trigger (sale plus termination) acceleration is what investors usually expect; single trigger is not standard (Atlas, verify).
- Five-year or no-cliff variants exist: longer keeps people, but can make hiring harder.
- Revisit only by mutual consent and before the cliff (Pestana); tax advice first.

## Mistakes to check

- Rewarding the idea, a prototype or a three-month head start for a decade.
- Winning the negotiation against your own partner.
- Part-time founder on full-time terms. One healthcare founder kept practising and forced a renegotiation (Lockett).
- Counting calendar months incorrectly, or forgetting that a partial month does not vest.
- Confusing percent of grant with percent of company.

## International founders

Terms here are US practice. Vesting, repurchase and founder stock can be taxed or enforced very differently elsewhere. Ask a local adviser before signing, and before any US election.

## Output

1. One-page proposal: split, reasons, decider, vesting, pool, open questions.
2. Departure table: founder, date, months, vested, unvested, repurchase cost.
3. Discussion script: future work first, then shares, control, exits.
4. Questions for counsel and tax adviser.

## Limits

Organise and calculate only. Do not draft binding agreements, decide tax treatment or file. Not reviewed by a lawyer or CPA. The signed agreement overrides the calculation.

## Sources

- [How to Split Co-Founder Equity (Mike Pestana, partner, Paul Hastings)](https://www.techstars.com/blog/founder-advice/how-to-split-co-founder-equity-the-right-way): 50/50 concerns, control, cliff
- [How To Find A Co-Founder (Harj Taggar, YC)](https://www.ycombinator.com/library/Ld-how-to-find-a-co-founder); [How to find the right co-founder (Taggar, 2020)](https://www.ycombinator.com/library/8h-how-to-find-the-right-co-founder); [Keys To Successful Co-Founder Relationships (Catheryn Li, Divya Bhat, YC)](https://www.ycombinator.com/library/Im-keys-to-successful-co-founder-relationships); [Team and execution (Sam Altman, YC)](https://www.ycombinator.com/library/dR-how-to-start-a-startup-team-and-execution): equal default, weak reasons
- [Equity for founders (Stripe Atlas with Orrick)](https://stripe.com/guides/atlas/equity); [Startup mechanics (Kirsty Nathoo, YC CFO, 2017 examples)](https://www.ycombinator.com/library/JR-how-to-start-a-startup-startup-mechanics); [Legal and accounting basics (Kirsty Nathoo, Carolynn Levy, YC)](https://www.ycombinator.com/library/db-how-to-start-a-startup-legal-and-accounting-basics-for-startups): vesting, repurchase, triggers
- [How Much Equity to Give Your Cofounder (Seibel)](https://www.youtube.com/watch?v=9NhEBVPlJs4); [Co-Founder Mistakes That Kill Companies (Seibel, Caldwell)](https://www.youtube.com/watch?v=dlfjs_eEEzs): motivation, extra share
- [The Founder's Dilemmas (Noam Wasserman)](https://www.youtube.com/watch?v=qhmvwOevsSo): conditional agreements
- [Vinod Khosla on How to Build the Future (Khosla Ventures)](https://www.ycombinator.com/library/6N-vinod-khosla-on-how-to-build-the-future); [Renew Your Co-Founder Vows (Rachel Lockett, executive coach)](https://review.firstround.com/five-practices-to-strengthen-your-co-founder-relationship/); [The Founder Dating Playbook (Gloria Lin, Siteline founder, first PM at Stripe)](https://review.firstround.com/the-founder-dating-playbook-heres-the-process-i-used-to-find-my-co-founder/): Khosla example, renegotiation, gaps
