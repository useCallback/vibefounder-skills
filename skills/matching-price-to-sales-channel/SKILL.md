---
name: matching-price-to-sales-channel
description: Checks whether a price can pay for the way a product is sold, using a worked calculation for payback, deals per rep and customers needed, and proposes one move. Use when a founder says "we charge $75 a month, can we afford reps", "sales take six months for $5k deals", "are we in the SMB dead zone" or "how many customers for $100M". Not for setting the price itself (pricing-b2b-deals) or testing an ad channel (testing-growth-channels).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Matching price to sales channel

A long sale for a small contract loses money on every customer, and more sales make it worse. Check the fit before hiring anyone. ACV is revenue per customer per year.

## Light path

Founder gives monthly price and how they sell. Convert to yearly, find the band, say fit or mismatch, and name one move. No further calculation needed.

## Ask

- Price and billing period. Convert everything to a year.
- How the sale happens now: self-serve, calls, demos, procurement. Days from first contact to cash.
- Hours per sale by each person, including founders, with a real hourly cost.
- Gross margin and yearly churn.
- Planned rep pay, and the revenue goal being tested.

## Procedure

1. Compute full CAC: ads, tools, wages, commission, founder hours, divided by new customers. Include lost deals' cost.
2. Calculate with `references/calculation.md`: yearly price, CAC, gross margin, rep pay.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
3. Read band, payback, deals per rep and customers for the goal.
4. Ask if the deals per rep are humanly possible with this cycle and lead flow. Count selling days and demos per close.
5. Ask if that many customers exist. Compare with a counted list, not a market report.
6. Label: fit, mismatch, or unknown because the cycle was not measured.
7. Propose exactly one move: raise price, cut sales cost, change segment, or move to self-serve.
8. Re-run with the move. Write what must be true, and how to test it in 30 days.

## Decision rules

| Yearly price | Way to sell | Cycle |
|---|---|---|
| $2k or less | self-serve, inbound, minimal support | same day |
| $2k-10k | inside sales with demos | 1-3 months |
| above $25k | enterprise | 6-12 months |

Kevin Hale (YC). He says nothing for $10k-25k, and his period is implied to be yearly. High complexity with low price is the danger zone, often small business.

- David Rusenko (Weebly): about $25 a month at most for self-serve, $200-300 a month or more before reps. Dated.
- Stripe Atlas: below $500 a month suits low touch; above about $5,000 a year needs high touch. On a low-touch call, ask for the order on that call.
- Tom Blomfield: new yearly revenue per rep about five times total pay. $100k pay means $500k: 20 deals at $25k, or about 42 a month at $1k.
- The bands disagree in unit and level. Computed payback decides.
- Payback ignores churn. If yearly churn is above about 30%, require payback inside half the average life (house rule).

Example, not a benchmark: Weebly Pro began at $4 a month, and its first week's revenue was ten times below the lowest internal guess.

## Moves and their tests

| Move | When | 30-day test |
|---|---|---|
| Raise price | value is clear, few price losses | quote the next 8 pitches higher |
| Cut sales cost | many calls per sale | one-call close, recorded demo, card payment |
| Change segment | same effort would sell ten times more | 10 pitches to larger buyers |
| Self-serve | buyers finish setup alone | remove the call for half of signups |
| Add a partner | buyers trust an adviser | one partner paid on conversion |

## Mistakes to check for

- Founder time counted as free. It is the largest cost early.
- Monthly price compared with yearly bands.
- Commission left out of CAC, or lost deals left out.
- A single large deal used as the typical one.
- A rep hired to fix a price problem.
- Both self-serve and enterprise built for the same small price.

## International

Wage levels change the bands. A $3k deal may support inside sales where salaries are lower and buyers are near, and not elsewhere. Small-business habits such as paying by invoice or in person also differ. Use local rep pay.

## Output

1. Inputs with source, each yearly.
2. Calculation result.
3. Verdict in one sentence.
4. One move, the re-run numbers, the 30-day test and the number that would prove it wrong.
5. Customers needed for the goal against customers that can be listed.

## Stop

If CAC or cycle is unknown, output the measurement plan first. This is not hiring advice: for a first seller see the sales pack (first sales hire). For a pay plan, ask local employment counsel; not reviewed by a lawyer.

## Sources

- [Startup pricing 101](https://www.youtube.com/watch?v=jwXlo9gy_k4), Kevin Hale, YC: bands, customers for $100M.
- [Finding fit](https://www.youtube.com/watch?v=0LNQxT9LvM0), David Rusenko, Weebly: levels, example.
- [PMF framework](https://www.youtube.com/watch?v=yc1Uwhfxacs), Todd Jackson, First Round: warning on long cycles for small deals.
- [Your first 10 customers](https://stripe.com/guides/atlas/starting-sales), Stripe Atlas: touch levels.
- [Price for B2B](https://www.ycombinator.com/library/LI-how-to-price-for-b2b), Tom Blomfield: rep ratio.
- Churn rule, move table and tests are house rules.
