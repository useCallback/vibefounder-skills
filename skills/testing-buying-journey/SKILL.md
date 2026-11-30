---
name: testing-buying-journey
description: Runs a timed test of signup, contact sales, support and a purchase question as an outsider, and returns an evidence log with the single worst failure to fix. Use when a founder says test our buying journey, find what loses prospects, why do leads never hear back, mystery shop our site. Not for usability studies, SEO audits or testing a competitor with false identity.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Testing buying journey

Teams never use their own front door. Jason Lemkin tried to buy a $10k product with two questions and waited three days to be passed to someone else.

## Light path

Test one path now, usually contact sales. Report time to first human answer and the fix.

## Ask

- Site, the paths to test, languages and hours, owner's permission for the test.
- A fresh test email the founder controls. Which facts are correct (price, plans, hours).
- Access limits: what the agent may click. No payment.

## Procedure

1. Confirm it is the founder's own company and that this test is allowed.
2. Use a private browser and a fresh address. No staff account, no insider help.
3. Write five tasks: sign up, contact sales, newsletter, support question, purchase question.
4. Write the expected result and time limit before starting.
5. For each step log time, screen, what happened, broken link, wrong fact.
6. The founder submits forms or messages; the agent prepares text and records.
7. Wait and record first reply, useful reply, resolution.
8. Repeat on a phone and outside office hours.
9. Compute response time, completion rate, broken steps.
10. Choose the worst failure with the rule below.
11. Assign owner and date. Rerun the same test after the fix.

Checkpoint: if staff know of the test, mark the result as optimistic.

## Decision rules

- **Frequency:** at least yearly, ideally quarterly (Lemkin). After a change in site, team or tool, run the affected path.
- **Priority:** first, jobs with zero response today (Lemkin).
- **Then** (house rule): buying blocked, wrong fact, slow answer, confusion, cosmetic. Within a class, choose the path with the most people.
- **Automate or fix?** Define the failure before buying a tool. If nobody owns the job, name an owner; if volume is the limit, see `deploying-ai-sales-agents`.
- **One failure at a time.** Others go in a list without owner until the first is closed.
- **Fair sample:** test each message path at least twice on different days before judging people (house rule).

| Path | Measure | Starting limit (house rule, adjust) |
|---|---|---|
| Sign up | Minutes to first useful screen | 5 minutes |
| Contact sales | Hours to human answer | 1 working day |
| Support | Hours to useful answer | 1 working day |
| Price or security question | Correct answer found or sent | yes / no |
| Newsletter | Confirmation and unsubscribe work | yes / no |

## Mistakes to check for

- Staff account or known name.
- Asking a colleague to help.
- Buying automation before defining the failure.
- Auto-reply counted as an answer.
- Testing only on a fast laptop in the home language.
- Using the log to punish one person.

## International founders

Test local hours, currency, phone formats, address forms and languages. Check whether a visitor outside your country can pay or book.

## Output

1. Scope, date, tester, whether staff knew.
2. Log: path, step, start, end, expected, actual, evidence, class.
3. Metrics: response time, completion rate, broken steps.
4. Worst failure: evidence, customer effect, fix, owner, date.
5. Remaining list.
6. Rerun script with identical tasks.

## Stop

- Own company only, with the founder's consent. Do not deceive third parties or test rivals under a false identity.
- No payment, no contract, no real customer data. The agent does not submit messages; the founder does.
- Privacy or accessibility defects: flag for advisers; not reviewed by a lawyer.

## Sources

- [Jason Lemkin, SaaStr](https://www.youtube.com/watch?v=I-R1bc1rlFs) - stranger test, frequency, priority, the three-day example
