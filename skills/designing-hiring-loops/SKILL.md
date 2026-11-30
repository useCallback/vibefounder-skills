---
name: designing-hiring-loops
description: Produces a structured hiring loop with competencies, one focus area per interviewer, four-level rubrics, a paid or short work sample, reference script, candidate prep guide and evidence check on scorecards. Use when a founder says "design an interview loop", "turn these questions into a rubric", "score my interview notes", "write a reference call script" or "test AI skill fairly". Not for executives (hiring-executives), PMs (interviewing-product-managers) or long trials (designing-work-trials).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Designing hiring loops

Prevents decisions from charm, overlapping interviews and unscored opinions.

## Light path

Three must-have skills, one realistic task, the same five questions for all, written scores before discussion, two reference calls.

## Ask

- What the team is blocked on; first-year result; level.
- Past hires that failed or left, and why.
- Interviewers, time, work location, tools allowed.
- Adjustments offered and local rules on questions, tests, records and AI tools.

## Procedure

1. Write 4 to 6 competencies from real work. Mark must-haves. Reject any that cannot be tied to a task.
2. Give each interviewer one area. Include someone outside the function for behaviour values.
3. For each, write the goal, the same prompts for all, and four observable levels (`references/rubrics.md`).
4. Choose work: pair on an old bug, edit a design, sell to a founder acting as buyer, run a mock one-to-one.
5. In problem solving, once an answer works add a constraint. Score method, not poise.
6. For builders: allow AI, then ask for changes and an explanation. Tell candidates the rule first.
7. Send a prep guide: format, people, tools, pay for long tasks, how to ask for an adjustment.
8. Score in writing straight after, with evidence, 1 to 4, no neutral. Pass open questions to the next interviewer.
9. Discuss only after all scores are in. Use `references/calculation.md` to find gaps, splits and missing evidence. It does not rank.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
10. Call references with consent. A named person decides and writes the reason.
11. Reply to every candidate. Measure days and pass rate per stage; review the loop every 6 to 9 months (Stripe).

## Decision rules

- A must-have below 3 is not averaged away (house rule). Two-point disagreement means gather more evidence, not vote.
- First-time interviewers: a one or two day project beats an interview (Altman). Pay for it and offer a shorter equal option (house rule).
- Hightouch engineering: one 90-minute architecture problem, no code, no prep.
- Juicebox: AE sells for 30 minutes, then a mock demo and founders; engineers one-hour build, then about a six-hour onsite.
- Altman: never accept mediocre among the first five. Microsoft in a 2006 account: "just ok" is a no.
- Stripe's private poll: 12 to 20% of onsites ended in acceptance (dated, verify), so most visitors leave with your reputation.
- **Speed:** Artemis offers about two days after start; Airbnb took about five months for hire one; Pomel (Datadog) corrects fast. Branch: unfamiliar, reversible role and a tested loop allow speed; culture-setting first hires deserve care.
- **Seniority:** EvolutionIQ pays about 30% more for senior; Altman prefers aptitude early; Palantir favoured early-career for field roles. Branch: foundational systems, novel open problems, or managing teams. Judge shown ability, never age.
- References: Artemis found near-perfect correlation (small sample); Payne calls hiring noisy. Use references as evidence with examples, not a veto by rumour.
- Motivation: ask what links the roles they are considering; do not punish an unfamiliar path.

## Mistakes to check

- Likeability tests (long car ride, "want to be around them", meals) used as scores. Replace with observed collaboration.
- Questions on family, health, age, faith, origin, pregnancy or, in some places, pay history.
- Unauthorised calls to a current employer.
- Brain teasers; live product work for free.
- Employer bans on AI read as lack of curiosity.
- Remote identity checks applied to only some people. Apply the same rule to all.

## International founders

Legal limits on questions, tests, references, record keeping and automated screening vary. Accent and small grammar errors are not poor communication (Cagan); score clarity needed for the work.

## Output

1. Loop table: stage, minutes, competency, interviewer, pass rule.
2. Rubrics, question bank, task brief and paid-time rule.
3. Prep guide, scorecard, reference script with consent line.
4. Evidence report and decision note: facts, gaps, decider, date.

## Limits

Do not decide hires, infer protected traits or analyse faces, voices or social media. Not reviewed by a lawyer or CPA. Ask employment counsel before automated screening or rejecting over a legal criterion.

## Sources

- [Scaling engineering organizations (Stripe)](https://stripe.com/guides/atlas/scaling-eng); [Microsoft's Advantage (Marty Cagan)](https://www.svpg.com/microsofts-advantage/): rubrics, review, constraints
- [Team and execution (Sam Altman, YC)](https://www.ycombinator.com/library/dR-how-to-start-a-startup-team-and-execution); [Recruiting, hiring, and managing talent (Elad Gil)](https://stripe.com/guides/atlas/recruiting-hiring-and-managing-talent); [Recruiting outside of your personal network (Stripe)](https://stripe.com/guides/atlas/recruiting): role, projects, references
- [Hiring your first engineers and AEs (David Paffenholz, Juicebox; Harj Taggar)](https://www.ycombinator.com/library/N5-the-startup-playbook-for-hiring-your-first-engineers-and-aes); [Hightouch founders](https://www.ycombinator.com/library/dI-hightouch-revolutionizing-personalized-marketing-with-the-first-agentic-marketer); [Inside Artemis (Shachar Hirshberg, Dan Shiebler)](https://review.firstround.com/inside-artemis-ai-vs-ai-war-shachar-hirshberg-dan-shiebler-co-founders-artemis/); [Why two IIT engineers turned down jobs (Giga founders, YC)](https://www.ycombinator.com/library/be-why-two-iit-engineers-turned-down-550k-jobs-to-build-a-startup): loop examples
- [Building company culture, part I (Brian Chesky, Alfred Lin)](https://www.ycombinator.com/library/JN-how-to-start-a-startup-building-company-culture-part-i); [What Top AI Labs Are Really Doing With Observability (Olivier Pomel, Datadog CEO)](https://www.ycombinator.com/library/au-what-top-ai-labs-are-really-doing-with-observability); [EvolutionIQ path to PMF (Vykruta, Saltzman, Lewin)](https://review.firstround.com/evolutioniq-path-to-pmf/); [So You Want to Hire a Forward Deployed Engineer (Balaji, Honsa, Stauch, Bien, Tabb, Siu)](https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/): speed and seniority
- [Why Plaid's COO cold-calls new hires (Eric Sager)](https://review.firstround.com/executive-function-eric-sager-coo-plaid/); [The most politically dangerous role (Katie Burke, COO Harvey)](https://review.firstround.com/the-most-politically-dangerous-role-in-the-c-suite-katie-burke-coo-harvey/); [Scaling DoorDash (Christopher Payne)](https://review.firstround.com/scaling-doordash-to-market-dominance-christopher-payne-former-coo-doordash/): motivation, flags, noise
- [Seed, Feed and Weed (Marty Abbott)](https://www.svpg.com/seed-feed-and-weed-to-succeed/); [Alex, AI recruiting (YC)](https://www.ycombinator.com/library/d4-alex-your-ai-recruiting-partner); [Recruiting Product Managers (Marty Cagan)](https://www.svpg.com/recruiting-product-managers/): references, remote checks, accents
