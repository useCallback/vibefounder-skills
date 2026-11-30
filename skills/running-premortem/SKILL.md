---
name: running-premortem
description: Runs an evidence-based failure audit of a startup against 18 classic mistakes, separates real dangers from scary but survivable events, and gives the top three risks with observable signals and actions. Use when a founder says "run a premortem", "what are we ignoring", "which fear is imaginary", or "what could kill us". Not for picking this week's bottleneck (finding-the-bottleneck) or for legal or security risk review.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Running a premortem

Founders fear visible disasters and miss quiet ones. A score against a fixed list, with evidence, shows where the real risk is.

## Light path

Ask: "It is 18 months from now and we failed. Give three reasons." For each, ask what evidence exists today and what signal would appear first. Return the top one with an action.

## Ask

- What the company does, for which specific user, and since when.
- Founders, their commitment, and any private doubts.
- Last user conversations and what users do, not say.
- Cash, burn, investors.
- Fears at 3am; things nobody wants to discuss.

Ask cofounders separately if they agree. Do not reveal one to the other.

## Procedure

1. Score each item 0 (no sign), 1 (some sign), 2 (strong sign), U (unknown), **with evidence**:

| People | Market and product | Money and behaviour |
|---|---|---|
| Single founder | Marginal niche | Too little money |
| Location far from users, talent, help | Derivative idea | Spending too much |
| Founder fights | No specific user | Too much money raised |
| Half effort | Obstinacy about the plan | Poor investor handling |
| Weak programmers | Wrong platform | Sacrificing users for revenue |
| Avoiding dirty work (sales, support) | Slow launch | Launching too early |

2. For each 2, trace it toward one root: not making something people want. Note where the chain breaks.
3. Sort fears into two groups:
   - **quiet and dangerous:** internal disputes, inertia, ignored users;
   - **scary, usually survivable:** a patent letter, a name change, one lost deal, a big company entering.
4. Check phase bias (below).
5. Mark any **fatal** item. A fatal item stays at the top whatever the total.
6. For the rest, likelihood (1-3) x impact (1-3). Never average away a fatal one.
7. Choose three. Each gets an observable signal, an owner, an action and a date.
8. Say what was **not** examined.

## Decision rules

- **Evidence or U.** An unknown on "specific user" or "cash" counts as a risk until checked (house rule).
- **Phase bias (Cahn):** teams prepare for one part of the game. He sees hot AI teams built for the opening, vertical software for the middle, deep tech for the end. Ask which phase you are weak in.
- **Founder departure:** Graham estimated about 20% of funded startups had a founder leave (2006, dated). Suppressed misgivings are the sign; a regular cofounder check-in helps.
- **Platform:** a choice that looks responsible to outsiders can be wrong. PayPal nearly moved to Windows.
- **Competition:** fear the startups you cannot see more than the big names (Graham).
- **Legal letters:** normal for startups in Graham's view, but never ignored. Give them to counsel with the date received.

Disagreements:

- **Location.** Graham's 2006 essay counts place as a mistake; RevenueCat and Supabase built distributed. Judge access to users, talent and help.
- **Too early or too late launch.** Both are on the list. Ask whether another week of building changes what users can tell you.
- **Single founder.** It is a risk flag, not a verdict; list what a second person would cover.

## Mistakes to check for

- Scoring from optimism, with no evidence column.
- A long register with 18 actions. Three only.
- Treating the total as a probability.
- Debating survivable events because they are more interesting.
- Using a founder's private doubt in front of others.
- Forgetting actions from the last audit.

## International founders

The location advice is US-centric. Replace it with three checks: weekly contact with real users, ability to hire the key skill, and one person who has done this before.

## Output

| Risk | Evidence | Score | Fatal? | First visible signal | Owner | Action and date |
|---|---|---|---|---|---|---|

Then: scary but survivable list with one line each, unknowns to check this week, phase weakness, and the date for the next audit.

## Stop / limits

Legal, security, safety or tax exposure: list facts and refer; not reviewed by a lawyer or CPA. If fewer than three months of cash remain (house rule), use `modeling-runway` first. If the talk becomes personal distress, use `planning-founder-support`.

## Sources

- [The 18 mistakes](https://www.ycombinator.com/library/8t-the-18-mistakes-that-kill-startups) and [The hardest lessons](https://www.ycombinator.com/library/8w-the-hardest-lessons-for-startups-to-learn), Paul Graham, 2006: list and fears.
- [Opening, Midgame and Endgame](https://sequoiacap.com/article/the-opening-midgame-and-endgame-in-startups), David Cahn, Sequoia: phase bias.
- [RevenueCat](https://www.ycombinator.com/library/d3-revenuecat-powering-subscriptions-for-the-app-economy), [Supabase](https://review.firstround.com/how-supabase-became-the-essential-infrastructure-for-the-ai-era-paul-copplestone-co-founder-ceo/): distributed counterexamples.
