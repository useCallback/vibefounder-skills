---
name: ranking-bets
description: Ranks projects or strategic bets by upside first, shows value ranges instead of false precision, checks whether a failure is affordable, and breaks a large vision into survivable three-to-six-month steps. Use when a founder says "rank these bets without killing long shots", "stack rank our options", "what leaves if we say yes", "break our huge vision into survivable bets", "is this a smart or dumb failure", or "replace our annual plan". Not for running A and B at once (running-parallel-bets).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Ranking bets

Asking "will it work?" first removes every large idea before its size is considered. Asking only "how big?" risks the company. Do both, in that order.

## Light path

For two or three options, write: how big if it works, rough chance, cost of failure as a share of the burn, what stops if you say yes. Recommend one and name the deciding unknown.

## Ask

- Options, with low and high estimates of payoff and probability.
- Cash and expected burn (net spending) for the next three to six months.
- Who decides. What capacity is already committed.
- The long-term vision in one sentence.

Do not supply payoff estimates for the founder. If they have none, rank by 0-10 scores and say value was not computed.

## Procedure

1. Score **potential** 0-10 for every option before any talk of probability.
2. Give a probability range. Then score **care/proximity** and **unique advantage**.
3. Follow `references/calculation.md`: sort by potential, show value ranges, list overlaps and check the failure gate.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. If two ranges overlap, say the numbers cannot separate them. Use learning speed, advantage or timing.
5. Change the top two assumptions and see whether the order moves.
6. For each yes, name what stops.
7. A human decides. Record the factors and their order.

**For a large vision (base camps):**

8. Write the vision. Pick the nearest stable position that gives learning or resources.
9. Check that this position lies **on the path**. Break-even that leads away is a detour.
10. List assumptions, including the ones that feel certain. Test each cheaply.
11. Cap the cost of failure, replan every three to six months, and invite trusted critics to argue other views.

## Decision rules

- **Failure cost:** about 10-20% of burn and another try left; 80% is a bad failure (Khosla). He does not define the period; the calculation uses burn over the plan period (house rule).
- **Upside:** 10x to 100x of the cost (Khosla). The calculation passes a bet at 10x its low estimate, says "range" if only the high one passes.
- **Ruin:** no expected value justifies a bet whose failure uses all the cash (house rule).
- **Default answer:** no. Adding something requires a removal (Shah).
- **Factors matter more than weights.** Shah thinks listing the factors is most of the benefit, around 80%; weights may be unnecessary.
- **Passion is not a veto.** It can grow with progress (Shah).
- **Vision stubborn, tactics flexible** (Khosla).

| Situation | Rank by |
|---|---|
| Before product-market fit, or a jump is needed | What resolves the biggest unknown (Rusenko) |
| Proven core with many known improvements | Value against cost |
| Undecidable and cheap | Run both, see `running-parallel-bets` |

The split by stage in this table is a house rule; Rusenko argues against impact/effort scoring for discontinuous jumps.

Disagreements: Arora advises bold moves, but he means a new CEO's career risk; Khosla limits company risk. A bet can be better on average and still wrong for a founder who needs stability: 10% of $100M beats 50% of $10M on expectation, not on certainty.

## Mistakes to check for

- Probability scored first.
- One total score hiding a fatal weakness.
- Numbers with two decimals from guesses.
- A large round raising confidence in an untested plan (Khosla).
- A board that freezes the plan, or a founder who believes the slogan.
- Tactics mistaken for the need: Khosla's GO example sold the pen when users wanted mobility.
- Hiring for a famous resume for a task that needs startup instincts (his Dynabook example).

## Output

| Bet | Potential | Probability range | Value range | Failure % of burn | Gate | What stops |
|---|---|---|---|---|---|---|

Then: recommendation, the decider, the one assumption that would change the order, and for a vision plan: vision, next base camp, assumption tests, failure cap, replan date.

## Stop / limits

This is planning arithmetic, not investment, securities or tax advice; not reviewed by a lawyer or CPA. If cash is uncertain, run `modeling-runway` first. Related: `setting-stretch-goals`, `clearing-decision-debt`.

## Sources

- [Zigging vs. zagging](https://www.youtube.com/watch?v=dpw9Ue1HU48), Dharmesh Shah: potential first, factors, default no.
- [Don't Be Afraid to Fail](https://www.youtube.com/watch?v=y5TUBhGp7Y8), Vinod Khosla: base camps, failure cap. He is an investor who gains from large outcomes.
- [How To Find Product Market Fit](https://www.youtube.com/watch?v=0LNQxT9LvM0), David Rusenko: biggest unknown.
- [Nikesh Arora](https://www.youtube.com/watch?v=yco9JP0PyLM): bold moves by a new CEO.

All are auto-captioned videos; verify numbers.
