---
name: writing-job-posts
description: Produces a short, honest job post with a sell section, few job-related requirements, explicit trade-offs and working conditions, and lints it for sell share, vague phrases and exclusionary wording. Use when a founder says "write a JD", "rewrite this job description", "why do only weak applicants apply" or "state our trade-offs honestly". Not for outreach (sourcing-candidates) or interview design (designing-hiring-loops).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Writing job posts

Prevents generic posts that attract many unsuited applicants and hide conditions that later cause refusals.

## Light path

Rewrite the post in under 350 words (house rule): why here, what you will do, three to five requirements, one trade-off, pay and place.

## Ask

- What the team is blocked on and the first-year result.
- True reasons to join, with proof the founder can share.
- Pay range, equity range, location, hours, travel, visa support.
- Hard conditions people dislike.
- Who may apply by law, if there is a genuine legal limit.

## Procedure

1. Describe a typical day and quarter. Can one person do it, and would doing it perfectly matter?
2. Justify every requirement by a task. Delete the rest. Say what matters less.
3. Give at least 30% of the words to why this is a good place to work.
4. Write trade-offs: "we choose X, so you may dislike Y".
5. State the conditions plainly, including pay and the hiring steps.
6. Invite anyone needing an adjustment to ask, without giving medical details.
7. Check the post with `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
8. Fix issues. Review each wording flag; a flag is a prompt, not a finding of illegality.
9. Read it as the target person: would you apply?

## Decision rules

- Sell share 30% or more; few bullets; optimise for interested, suitable people, not count (Paffenholz). He could not recall a post that was too opinionated.
- Self-selection must be about work: office days, travel, ambiguity, pace. Applied's five office days is an example.
- Advertised intensity must match reality.
- Requirement test: would you reject an otherwise excellent person for lacking it? If no, remove it (house rule).
- Replace years of experience with evidence of the task where possible (house rule).
- **Broad or opinionated:** the source prefers opinionated because conversion beats volume. Use broader wording when the requirement list, not the taste, is the filter.

## Mistakes to check

- Values any company could claim.
- "Rockstar", "young team", "native speaker", "culture fit".
- A degree or citizenship demanded without a job or legal reason.
- Saying "unlimited intensity" to discourage carers or people with health needs. State real hours instead.
- Hiding salary where the law requires it.

## International founders

Pay-transparency, work-authorisation questions and protected groups differ by country and state. US practice is not a safe template elsewhere, and the reverse. Verify locally.

## Output

1. The post in six parts: sell, role, requirements, trade-offs, conditions, process.
2. Table: requirement, task that needs it, must-have or removable.
3. Lint result and what was changed.
4. Open questions for counsel.

## Limits

No invented perks, pay, funding or traction. Do not post. Not reviewed by a lawyer or CPA. The check cannot find every discriminatory requirement. Next: see `designing-hiring-loops`.

## Sources

- [Hiring your first engineers and AEs (David Paffenholz, Juicebox; Harj Taggar)](https://www.ycombinator.com/library/N5-the-startup-playbook-for-hiring-your-first-engineers-and-aes): sell share and trade-offs (speaker runs a recruiting product)
- [Recruiting, hiring, and managing talent (Elad Gil)](https://stripe.com/guides/atlas/recruiting-hiring-and-managing-talent); [Team and execution (Sam Altman, YC)](https://www.ycombinator.com/library/dR-how-to-start-a-startup-team-and-execution): criteria and role definition
- [Firsthand: Applied Intuition (Malhar Patel, Deputy CTO)](https://review.firstround.com/firsthand-applied-intuition/): stated conditions as self-selection
- [Recruiting outside of your personal network (Stripe)](https://stripe.com/guides/atlas/recruiting): role description
