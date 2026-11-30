---
name: finding-underserved-outcomes
description: Builds a list of customer outcomes, an importance and satisfaction survey, and a gap ranking by segment. Use when a founder says "find an underserved segment in a crowded market", "build an importance vs satisfaction survey" or "where can we differentiate?". Not for testing demand with sales, or checking survey wording, see linting-surveys.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Finding underserved outcomes

Prevents building a feature because it seems clever, in a market where everyone is already content.

## Light path

List ten outcomes in user words and ask three target people to rate importance and satisfaction by conversation. Flag the top gap as a guess.

## Ask

- Market, user role, and whether strangers in the segment can be reached.
- Existing interviews or support notes, for outcome wording.
- Segment fields: size, role, stage.

## Procedure

1. Choose a broad market and one user role.
2. Collect 20-40 outcomes in user terms: "know X before Y", with no solution in the sentence.
3. Survey importance and satisfaction with today's solution, both on 1-5, per outcome. Lint it with `linting-surveys`.
4. Compute the gaps with [references/calculation.md](references/calculation.md). Columns: `respondent,segment,outcome,importance,satisfaction`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Read the top gaps by segment. Find where the gap is largest and how many people support it.
6. Identify who decides with the result and what format they want.
7. Cold-contact strangers in that segment (the founder sends). Show mockups weekly against the outcome list.
8. Build only the part you cannot do by hand.

## Decision rules

- Gap = importance - satisfaction. Glasgow gives the two dimensions; the subtraction is a house rule. Treat it as a ranking, not a measurement.
- Customers say which outcomes matter; founders invent how (Glasgow).
- Time from strangers is a stronger signal than praise in business sales. A PM at Hotwire gave about an hour weekly for 12 weeks.
- **Is the 40% "very disappointed" survey useful?** Glasgow calls it validation, unsuited to searching, yet uses it later. It needs real users of a working product.
- Finding fit differs from proving it.
- Sprig's gap was in high-growth and at-scale companies; early customers had at least 500,000 monthly users. Yours may differ.
- The calculation marks groups under 5 answers as weak (house rule).

## Mistakes to check for

- Outcomes written as features ("has a dashboard").
- Averaging across segments.
- Recruiting friends.
- Long builds on intuition. A former employer of Glasgow spent four people for 18 months on a feature nobody clicked.
- Treating a gap as proof people will pay.

## Output

1. Outcome list with source quotes marked by role.
2. Survey and recruiting note draft.
3. Gap table: segment | outcome | importance | satisfaction | gap | n.
4. Positioning thesis: for <segment>, when <situation>, they cannot <outcome>.
5. Next test that could disprove the thesis.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not send surveys. Under 5 answers in a group, report no ranking for it. Draft only.

## Sources

- [Ryan Glasgow, Sprig (First Round)](https://review.firstround.com/8-product-hurdles-every-founder-must-clear-this-pm-turned-founder-shares-his-playbooks/): framework, citing Anthony Ulwick, and the Sprig case.
