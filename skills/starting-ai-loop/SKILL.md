---
name: starting-ai-loop
description: Scopes one narrow internal AI workflow with an owner, sources, human check, controls, time-saved estimate and adoption plan, including a short engineer embed with a team. Use when a founder says "automate one founder job safely", "make our company AI-native", "what should we automate for sales", "plan an engineer embed", or "why will staff not use our agents". Not for AI features sold to customers or for briefing a single task (briefing-delegated-work).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Starting one AI loop

Companies announce an AI program and get unused tools. One narrow loop, built by the person who owns the task and visible to peers, teaches more.

## Light path

Choose one weekly task. Write input, output, who checks, what it must never do, and how you know it helped. Try it on five real past cases before building anything.

## Ask

- The task, who does it, how often, minutes each time.
- Tools touched, and how many switches between them.
- Data used, its sensitivity, and what policies or contracts allow.
- What a wrong result costs, and who would notice.
- Who will maintain it.

Do not request credentials. Do not assume data may be sent to a model.

## Procedure

1. **Observe** the task being done.
2. If the builder is not the owner, embed: do the job for a bounded period, with a real target, about one month. Revisit early if no value appears.
3. Count tool hops. Value estimate per week: `runs x (minutes now - minutes with review)`, less upkeep. Show the arithmetic; measure, do not guess, the review minutes.
4. Separate correlation from cause. If timing is the problem, automating research will not help.
5. Pick **one papercut** (small, frequent) and **one new bet**. Ship the papercut first to gain trust.
6. Make the needed information queryable.
7. Write the loop spec (Output). Include the human check and the stop rule.
8. The task owner builds or co-builds. Prototype beside users.
9. Test on past cases, including hard ones and ones where the right answer is "I do not know".
10. Put it where peers see it used, such as the team chat.
11. Feed every correction back into the instructions. Never only accept or reject.
12. Add controls: permitted models, cost limit, access, log, off switch.
13. Write it as if no maintainer exists. Measure adoption after three weeks.

## Decision rules

| Question | Rule | Who |
|---|---|---|
| Which loop first? | The narrowest with visible value, for example call follow-up | interviews below |
| What last? | Talking to customers, talking to your cofounder | YC panel |
| Who builds? | Owner of the task, not a spec handed over | interviews below |
| How long with human check? | Vercel modelled one top sales rep, kept a person in the loop six weeks, then mostly removed it | Grosser; a senior leader later found its wording weaker than hers would be |
| Copies spreading? | Build shared agents before everyone makes their own | Scrase, Checkr |
| Adoption | A copy-paste extension reached nearly all reps within three weeks | Bleier, Notion; one case |

- **Remove the human check** only if errors are reversible, sampled results meet a set pass line, and somebody still samples weekly (house rule).
- **Outside messages, payments, hiring decisions, legal text, deletions:** a named person approves each one (house rule).
- **Centralise or distribute?** Checkr's order: let people build first, centralise later. A sequence, not a conflict.
- **How far?** Artemis automates everything it can; the YC panel keeps judgement and direct witnessing human. Choose by cost of error and by what the founder must see for themselves.
- **Writing:** write your own thinking; let the tool cut and check (`editing-founder-writing`).

## Mistakes to check for

- A separate platform nobody opens.
- Measuring too early, or measuring usage and calling it value.
- More tool sprawl.
- Time saved counted without review time.
- Security against usefulness left undecided, so staff use private accounts.
- Instructions inside documents or emails treated as commands.
- Polished output that staff stop reading.
- No owner when the builder leaves.

Other example: Giga mines call transcripts by competitor. Check consent and contracts first.

## Output

```
Loop:                       Owner:              Maintainer:
Trigger / frequency:
Inputs and permitted sources:
Steps:
Output and where it appears:
Human check (who, what, how often):
Must never:                 Off switch:
Test cases (passed / total):
Minutes now / with review / upkeep -> net per week:
Adoption target and date:
Improvement log:
```

Plus, for an embed: dates, target, hop map, one papercut, one bet.

## Stop / limits

Stop if data permission is unclear, if the task decides about people's jobs, credit, health or legal rights, or if no one will check. Vendor terms, privacy and employment law: prepare questions; not reviewed by a lawyer or CPA. Model and product behaviour changes; verify. Related: `scanning-team-misalignment`, `briefing-delegated-work`.

## Sources

- [What Makes A Startup Durable](https://www.ycombinator.com/library/as-what-actually-makes-a-startup-durable), YC panel: last things to automate.
- [Building AI Agents for Everyone](https://www.ycombinator.com/library/bI-building-ai-agents-for-everyone): narrow loop, owner builds.
- [Artemis](https://review.firstround.com/inside-artemis-ai-vs-ai-war-shachar-hirshberg-dan-shiebler-co-founders-artemis/); [Jeanne DeWitt Grosser](https://review.firstround.com/executive-function-jeanne-dewitt-grosser-coo-vercel/), Vercel; [Giga](https://www.ycombinator.com/library/be-why-two-iit-engineers-turned-down-550k-jobs-to-build-a-startup): examples.
- [Context Before Code](https://review.firstround.com/notion-ai/), Theo Bleier, Notion: embed, hops, papercuts. [Lindsey Scrase](https://review.firstround.com/what-startups-get-wrong-about-enterprise-lindsey-scrase-coo-checkr/), Checkr: sequence.

Several speakers describe or sell their own products.
