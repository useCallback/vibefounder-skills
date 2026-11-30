---
name: ranking-customer-segments
description: Ranks existing customer segments from real numbers to find the hottest core, and produces a focus list, stop list and the trigger for adding another segment. Use when a founder says "we have customers in nine industries, where do we double down", "find the fanatics in this data", "when may we add a segment" or "which first customers should we pick". Includes ranking steps with sensitivity. Not for prototypes with no customers (narrowing-icp).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Ranking customer segments

With customers everywhere, each gets a little of the product and none gets enough. Find the group whose numbers are already different.

## Light path

Three segments and three numbers each (retention, referrals, cost to win). Rank by hand, name the winner and the customers to stop chasing.

## Ask

- Per segment: customers, cost to win (CAC), retention, price, volume, sale speed, ratings, mentions, referrals.
- Counts. A percentage with no count is not used.
- The larger vision, and cuts the founders would accept.
- No customers yet: cost of the problem, frequency, budget authority.

## Procedure

1. Gather the numbers. Do not change the product yet.
2. Cluster by role, occasion, size and behaviour, not only industry. Look for outliers.
3. Rank the segments with [references/calculation.md](references/calculation.md). Check whether the top stays when a metric is removed.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Subdivide the top until the metrics stop improving or samples get too small.
5. Ask who could not transact before. People with only upside are candidates.
6. Check that they are connected to each other, not merely similar.
7. Check growth and fit with the vision.
8. Commit features, copy and sales. Write the cuts.
9. Connect users: shared channel, public examples, showcased experts.
10. **Expansion trigger:** the core holds, and the next customer in it asks for the same feature (Clay). Then take the next-best segment in the data.

**Checkpoint:** does the website, today, speak to the chosen segment only? If not, focus is a claim.

## Decision rules

- NFX saw about 500 of 10,000 drive a marketplace's liquidity. An illustration of how small a core can be.
- A few years with no hot cluster: rethink the company.
- First customers with no data: rank by cost of problem, frequency and budget authority. Prefer desperate to impressive; check that you can solve it, reach them, and that they will pay (Seibel, Migicovsky).
- Let go of exploitative customers politely. Friends and investors rarely have the problem (Seibel).
- Frequency matters: car buyers return about every seven years, dealers daily.

**Disagreement, kept apart: narrow or broad?**

Airtable and Canva credit breadth. Clay says not choosing slowed it. Gusto refused "startups only" but limited itself to California companies with salaried staff only. Branch: breadth can survive with strong self-serve use and patience; narrow if use fades after the first wow. The slice may be a constraint instead of an industry.

## Mistakes to check for

- Expanding when the core is only warm.
- Taking the first use case that appears.
- Over-specialising a horizontal product.
- A ranking decided by one metric: read the sensitivity lines.
- Fake third-party discounts with a made-up expiry. A source tells this story; it is deceptive. Use only true deadlines.
- Demand with no supply (Poppy: on-demand infant sitters).

## Examples, not benchmarks

Honeybook stayed with wedding planners for over two years before photographers. Triple Whale spent 18 months on similar Shopify shops. Poshmark's core opened the app over seven times a day. Clay's Slack grew from around 200 to 11,000+.

## International founders

Expansion state by state can be a template for country by country (house rule). Channels differ: one China B2B team could not rely on email or LinkedIn outreach.

## Output

Ranking with counts, sensitivity and excluded small segments | named core group | focus list | stop list | copy change | community step | expansion trigger.

## Stop and limits

Rank sums order segments; they do not measure how much better one is. Under five customers a segment is not ranked by default. Do not cancel customers for the founder; draft the message.

## Sources

- [Finding the White Hot Center (James Currier, NFX)](https://nfx.com/post/finding-white-hot-center): method
- [Clay's Path to PMF (Kareem Amin, CEO)](https://review.firstround.com/clays-path-to-product-market-fit/): narrowing, community, expansion sign
- [Airtable's Path to PMF (Andrew Ofstad)](https://review.firstround.com/airtables-path-to-product-market-fit-lessons-for-building-horizontal-products/), [Canva's Path to PMF (Cameron Adams)](https://review.firstround.com/canvas-path-to-product-market-fit-2/): breadth
- [Gusto's Path to PMF (Tomer London, CPO)](https://review.firstround.com/gustos-path-to-product-market-fit/): constraint slice
- [How to Talk to Users (Eric Migicovsky, YC, Pebble)](https://www.youtube.com/watch?v=MT4Ig2uqjTc), [Building Product (Michael Seibel)](https://www.youtube.com/watch?v=C27RVio2rOs): choosing first customers
