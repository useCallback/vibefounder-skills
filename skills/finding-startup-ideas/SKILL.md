---
name: finding-startup-ideas
description: Interviews a founder or team and produces a ranked list of startup ideas, each with its origin, unfair advantage, first user, reason others avoid it, and a weekend test. Use when someone says "help me find startup ideas", "what unfair advantage does my team have", "turn my annoyances into ideas", "what painful jobs does my industry avoid" or "which ideas am I blind to". Not for scoring ideas already chosen (screening-startup-ideas) or finding bigger versions of one idea (expanding-small-ideas).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Finding startup ideas

Brainstormed ideas often sound plausible and have no one who needs them. This skill draws ideas from what the founders have lived through and from work other people avoid.

## Light path

Founder wants a quick start: ask for three past jobs or projects and, for each, "what did you build inside that others would buy?" Turn the answers into at most three ideas with a first named user. Stop there.

## Ask

- Each founder's jobs, internships, projects and fields they can reach people in.
- Frustrations noted in the last month, their own and other people's.
- Spaces they would work on for ten years even without success, and spaces they refuse.

Never fill a founder's history from guesses. If an answer is missing, leave the row empty.

## Procedure

1. **History.** For each job or project ask: what did you learn that outsiders do not know; what was broken; what in-house tool did you build, especially more than once; what by-product was useful elsewhere?
2. **Remove yourself** (Altman's and Graham's prompts): what do you wish someone else would solve? What would be great for the world but you would rather someone else built?
3. **Avoided work.** List tasks people skip from dread: regulators, banks, fraud, hardware, selling to a hard buyer. Graham calls this "schlep" (tedious, unpleasant work) blindness.
4. **New this year.** List what changed: technology, platform, regulation, a new problem. For AI, look for a service that used to be expensive and that your own team now does with a general AI tool; check that people inside really use it, then consider unbundling it (Shipper).
5. **Look outside.** Ask founders and people in the field for problems. Optional: with permission, spend about two weeks watching a mid-sized non-technical firm use its computers.
6. **Order the ideas** by source using the recipe below.
7. **Write the objection.** For each survivor: why do most people think it is bad, and why are they wrong?
8. **Checkpoint.** Keep only ideas with a desperate user you can name today. Pick one and design a weekend build or a pitch to five possible users.

## Decision rules

- Friedman's order, best to worst: team strengths; something you wish existed; a ten-year passion; a recent change; a variant of a new success; asking others; a broken industry. He says about half of YC's largest successes trace to the first (his count, verify).
- For the last recipe (broken industry), stay in industries you already know.
- If a conversation reaches "it would be cool if someone built X", plan the smallest X that week.
- Grinich wanted about a six-month lead: an idea that looks good to many people attracts rivals quickly.
- A hard company is about as hard to run as an easy one and may recruit better people (Altman). Apply only when someone needs the hard version now.
- No unpleasant task anywhere on the path? Suspect that you have not looked closely.

**Disagreements, kept apart**

- *Notice or generate?* Graham and Friedman prefer noticing. Altman thinks generating improves with practice, but recalls that YC's experiment of funding founders with no idea failed. Branch: you have months, keep a frustration log; you must start now, use the recipes.
- *Novel or copied?* Graham and Altman value novelty. Chaubard says copying is fine (Instacart was not first). Branch: copy where the customer problem is still badly served; clones with only cosmetic differences fail.

## Mistakes to check for

- Starting from a company name or technology instead of a problem.
- Choosing an obscure niche to dodge competition.
- Copying last year's winner with no view of who is still underserved.
- Asking people with no product experience for ideas. Other founders tend to spot them better (Friedman).

## Examples, not benchmarks

Mixpanel came from internal analytics, Lattice from a poor review tool, Snapdocs from ten years in mortgages, Blacksmith from slow software builds seen at every job. Thousands of developers knew payments were painful before Stripe; few tried to fix them.

## International founders

Scan your own country's new rules, not only US ones: one YC team found its idea in a regulatory change. If local culture discourages ambition, find idea-friendly peers online (Altman).

## Output

Table: idea | recipe | what we know that outsiders do not | first named user | avoided chore | why it looks bad | weekend test. Then one recommendation and the ideas dropped, with the reason.

## Stop and limits

Stop when one idea has a named user and a test date. Do not contact anyone; draft only. If an idea uses an employer's code, data or confidential knowledge, list the question for a lawyer; not reviewed by a lawyer. Next: screening-startup-ideas, then testing-riskiest-assumptions.

## Sources

- [How to Get Startup Ideas (Jared Friedman, YC)](https://www.ycombinator.com/library/8g-how-to-get-startup-ideas): recipes and their order
- [Schlep Blindness (Paul Graham)](https://paulgraham.com/schlep.html): avoided work
- [Idea Generation (Sam Altman)](https://blog.samaltman.com/idea-generation): prompts, idea-friendly peers
- [How to Get Ideas and Find What's Working (Stewart Butterfield, Adam D'Angelo)](https://www.ycombinator.com/library/8B-how-to-start-a-startup-how-to-get-ideas-and-find-what-s-working): logging frustrations
- [Is Your Startup Idea Any Good? (First Round, several founders)](https://review.firstround.com/unconventional-tactics-for-validating-your-startup-idea/): Grinich's lead-time criterion
- [10 Habits PhDs Must Unlearn (Francois Chaubard, YC)](https://www.ycombinator.com/library/ik-10-habits-phds-must-unlearn-to-build-a-startup): copying can be fine
- [How and Why to Start a Startup (Sam Altman, Dustin Moskovitz)](https://www.ycombinator.com/library/7e-how-and-why-to-start-a-startup): hard versus easy companies
- [The AI-native Startup (Dan Shipper, Every)](https://www.youtube.com/watch?v=crMrVozp_h8): unbundling an internal AI use
- [The $1B Company Fixing AI's Software Bottleneck (Blacksmith)](https://www.ycombinator.com/library/kL-the-1b-company-fixing-ai-s-software-bottleneck), [The 18 Mistakes That Kill Startups (Paul Graham)](https://www.ycombinator.com/library/8t-the-18-mistakes-that-kill-startups): examples and derivative-idea warnings
