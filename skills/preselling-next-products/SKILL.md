---
name: preselling-next-products
description: Decides whether to build a second product by finding a repeated need among current customers and preselling it on 20 unchanged calls, with adjacency evidence, a script with price and ask, a revenue range and go or no-go. Use when a founder asks "should we build product two", "make a 20-call presale plan", "which adjacent problem is real" or "customers keep asking for this too". Includes range steps. Not for first-product ideas (preselling-competing-ideas).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Preselling next products

Asking happy customers "would this be useful?" gets a polite yes. Asking them to commit at a price does not.

## Light path

Name the workaround several customers built without being asked. Call five with a price. Count commitments. Report the count, not a forecast.

## Ask

- Core product health: retention, growth, support load, who would move to the new work.
- Best customers and workarounds they use today.
- Data you hold that makes a new job possible.
- Proposed price and what "commit" means.

## Procedure

1. Find a common workaround among the best customers. Visit about five and ask what happens after they use your product.
2. List adjacent tasks enabled by data you already hold.
3. Keep the audience fixed and move only the product (Segment's lesson).
4. Write one script: plan, price, date, signup ask. Do not change it between calls.
5. Call 20 customers who fit, chosen by rule and not by friendliness.
6. Count commitments. Compute the range from signed, called, eligible and price with [references/calculation.md](references/calculation.md).
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
7. Check that the core can spare strong people.
8. Build a thin version for those who committed; check that business metrics move.

**Checkpoint:** a commitment is an action (signature, order, setup booked). "Definitely interested" is zero.

## Decision rules

- Five of five Segment customers described the same workaround unprompted: enough for that team to build.
- Gusto got 17 of 20 on a benefits presale. An example, not a pass mark.
- Write your own pass mark before call one (house rule).
- Use the low end of the range for hiring decisions (house rule).
- A new tier shown to a buyer who cannot buy it proves nothing (Canva's unclear launch).

**Disagreement, kept apart**

Applied Intuition built product two within a year. Gusto waited for core health. Branch: go early if the first build already contains two products that customers would pay for separately; otherwise wait until the core holds.

## Mistakes to check for

- Changing pitch or price between calls.
- Calling only fans, then applying the rate to everyone. The calculation cannot correct this.
- Changing the audience and the product together.
- Moving the best people while the core is leaking.
- Discounting until the answer becomes yes.

## Example, not a benchmark

Zum found that 10 to 20% of school routes did not suit buses, and that gap became the adjacent market.

## Output

1. Adjacency evidence: workaround | customers who showed it | prompted or not.
2. Call script.
3. Results: committed / called, reasons for no.
4. Revenue range with low, observed, high.
5. Go or no-go, thin version scope, metric that must move.

## Stop and limits

Draft the script; do not call or take orders. If you collect money before delivery, ask counsel about terms and refunds; not reviewed by a lawyer. Regulated add-ons (insurance, lending, payroll) need mapping-regulated-markets first.

## Sources

- [Gusto's Path to PMF (Tomer London, CPO)](https://review.firstround.com/gustos-path-to-product-market-fit/): 20-call presale, waiting for core health
- [Finding Product-Market Fit (Peter Reinhardt, Segment)](https://www.ycombinator.com/library/86-how-to-start-a-startup-finding-product-market-fit): repeated workaround, fixed audience
- [Applied Intuition's Path to PMF (Qasar Younis, CEO)](https://review.firstround.com/applied-intuitions-path-to-product-market-fit/): early second product
- [Canva's Path to PMF (Cameron Adams)](https://review.firstround.com/canvas-path-to-product-market-fit-2/): wrong buyer
- [Zum's Path to PMF (Ritu Narayan, CEO)](https://review.firstround.com/zums-path-to-product-market-fit/): adjacent market
