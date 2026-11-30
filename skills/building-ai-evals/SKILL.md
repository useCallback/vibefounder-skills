---
name: building-ai-evals
description: Turns an expert's process into code and prompt steps with an eval set, holdout, pass-rate report and beta gate. Use when a founder says "our demo is right 60% of the time, get it to production", "design evals for our agent", "who defines a good answer?" or "what should we automate first?". Not for phone agents, see testing-voice-agents, or model upgrades, see refreshing-ai-products.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Building AI evals

Prevents a good demo with no tests reaching customers, where each prompt change breaks something unseen. An eval is a test case with a known good result.

## Light path

Write a dozen realistic cases with an objective pass rule each. Run the current version and group the failures.

## Ask

- The task, the best human expert, the cost of one wrong answer.
- Real inputs (with permission, personal data removed), including messy ones.
- Who may define "good", and who uses the result?

## Procedure

1. Ask how the best expert would do it with unlimited time and help. Write every step.
2. Fixed steps become code; judgement steps become prompts. Same path each time: plain workflow. Path depends on the case: agent.
3. With an expert or target users, define good for the whole task and for each step.
4. Make grades objective: true/false or an exact 0-7. For look or feel, have target users supply prompt, output and 1-4 scores for design and function (Figma's approach).
5. Group uses and failures. Expect several quality bars.
6. Start with about 12 cases, then 50, then 100 per prompt and 100 end to end. Keep a holdout nobody tunes on.
7. Split tests: model and context in a rough setup with experts; interface and workflow with users. Then recombine.
8. Follow [references/calculation.md](references/calculation.md) (columns `version,split,step,case,passed`). It reports pass rate per step and cases that passed before and now fail.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
9. Fix by failure pattern, up to two intense weeks (Heller).
10. Release as a stated beta. Turn each complaint into a test. Rerun on every prompt or model change.

## Decision rules

- 60-70% is demo level. About 97%, with misses that are explainable judgement calls, is workable in Heller's account; he sets the beta near 99 of 100. In finance, medicine and law single points matter.
- Set the launch bar per use before testing (Nika), with rollback and worst case written.
- Automate high-confidence cases; send others to people with the AI's findings (Reggio, Brex). Do not make 100% automation the goal.
- **Human review cost?** Warren notes it slows margin; it protects consistency. Track the review reduction.
- **Do customers care about accuracy?** Coval's founder found early buyers of small features indifferent; high-stakes users cared. Condition: cost of error.
- Users accept automation when they see what it did. Xero reports 97% on reconciliation (self-reported, verify).

## Mistakes to check for

- Tuning to the visible set. Tidy lab inputs.
- Engineers as the only judges. Quitting at 61%.
- Framework where a script would do; rebuilding the interface for each prompt change.
- One average hiding a severe failure.

## Output

1. Step map: step | code or prompt | expert's test.
2. Eval set table: case | input type | expected | grade rule | split.
3. Pass-rate report: per step, end to end, holdout, regressions.
4. Failure patterns and fixes, routing rule by confidence.
5. Beta gate, rollback and who decides.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not claim safety from small sets; show counts. Medical, legal, credit or hiring uses need qualified review (not reviewed by a lawyer or CPA). Never use customer data without permission.

## Sources

- [Heller, legal AI founder (YC)](https://www.ycombinator.com/library/c1-from-idea-to-650m-exit-lessons-in-building-ai-startups): method and gates. [Diya Jolly, Xero (First Round)](https://review.firstround.com/why-great-product-leaders-should-stop-obsessing-over-the-roadmap-diya-jolly-cpo-cto-of-xero/): showing the work. [Hopkins, Coval (YC)](https://www.ycombinator.com/library/ba-what-it-actually-takes-to-deploy-a-voice-agent-to-a-fortune-500): buyer attitudes.
- [First Round, 30 pieces of advice, 2025](https://review.firstround.com/the-30-best-pieces-of-company-building-advice-we-heard-in-2025/): Kossnick (Figma), Reggio (Brex), Tikmani (Carta). [Charlie Warren (YC)](https://www.ycombinator.com/library/Rk-how-to-build-an-ai-native-services-company): human review. [Marily Nika, AI and product management](https://www.youtube.com/watch?v=qNPPoj1qUG0): launch bar.
