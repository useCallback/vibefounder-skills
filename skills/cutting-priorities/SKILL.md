---
name: cutting-priorities
description: Cuts a company's list of work to two or three goals, gives each person one hard problem, pairs each metric with a counter-metric, and specifies a small company dashboard. Use when a founder says "cut our priorities", "which counter-metric stops gaming", "spec our company dashboard", "a big customer wants a feature mid-quarter", or "everything is urgent". Not for auditing personal hours (auditing-founder-time) or writing OKRs (planning-okrs).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Cutting priorities

Lists grow because adding is easy and nobody says what leaves. Single metrics then get gamed. This skill makes every yes cost something and every metric answer to its opposite.

## Light path

For one new request: show the ranked list, name the item it bumps, and ask the founder to say yes to both or no to both.

## Ask

- Every current project, in any order.
- What success means this year and the few inputs that cause it.
- Existing metrics and who looks at them daily.
- The new request, who asks and by when.

Do not invent metric values or baselines.

## Procedure

1. The founder draws success and its key inputs on a whiteboard. Do not hand this to a data team first.
2. Cap company goals at two or three. Repeat them weekly.
3. Stack rank ten items. Beside each, write the cost of **not** doing it.
4. Apply the bump rule: a new request pushes out the bottom item; a large one pushes out three.
5. Give each person **one** hard problem, the kind they would otherwise avoid.
6. Pair each metric with its opposite (table below).
7. Specify the dashboard: five or so numbers, outputs before inputs, owner for each.
8. Measure the share of staff who open it daily.
9. Weekly review: numbers first, then an anomaly hunt. For every odd number, ask what users are doing.
10. Log what was bumped. If it returns three times, argue it again (house rule).

## Decision rules

| Metric | Pair with |
|---|---|
| Fraud loss | Good customers wrongly blocked |
| Interviews held | Quality of people hired |
| Signups | Users still active after a set time (house rule) |
| Support speed | Reopened cases (house rule) |
| Sales bookings | Early cancellation (house rule) |

The first two pairs are Rabois's examples.

- **Dashboard use** should be near 100% of staff (Rabois). Low use means the wrong numbers or no trust.
- **Outputs over inputs.** Reward the result, then look at inputs to explain it.
- **Mid-quarter customer request:** price the bump. If the customer is worth more than the item pushed out, swap openly; otherwise give a date or a no.
- **Growth pause:** be suspicious of any reason to stop focusing on growth (Altman).
- **Lost momentum:** small wins bring it back, not speeches (Altman).
- **Team deadlock:** ask users (Altman).
- **Competitors:** ignore until a shipped product beats you (Altman).
- **Grouping:** about 80% no-brainers and 20% bets (Behrens Wu, his habit).
- **Referral loop:** a viral coefficient of 0.99 fades and 1.01 grows. Small differences around 1 matter; treat measured values near 1 as uncertain.

Disagreement: Thiel gave each person strictly one thing; Rabois allows up to three and suggests at least following the idea. Use one when the person keeps finishing easy work; up to three when the role covers live operations (condition is a house rule).

## Mistakes to check for

- Solving the B+ problem because it can be solved today.
- Adding without removing.
- Press mentions counted as progress.
- Removing strange users before understanding them. PayPal found 54 eBay power sellers hand-writing payment requests; that became the market.
- Averages that hide odd behaviour. LinkedIn saw 25-30% of homepage clicks going to the user's own profile and learned about vanity.
- A dashboard for the board that no employee uses.
- A pair where both numbers are owned by people who never talk.

## Output

1. Two or three company goals, in plain words.
2. Ranked list of ten with cost of not doing, and a line under what fits.
3. Bump log.

| Person | One hard problem | Done means |
|---|---|---|

| Metric | Opposite | Owner | Where it comes from | Looked at by |
|---|---|---|---|---|

4. Anomalies to investigate (use `sampling-ground-truth`).
5. Messages to people whose item was cut, as drafts.

## Stop / limits

Draft only. If a cut breaks a signed contract or a legal duty, stop and prepare questions for counsel; not reviewed by a lawyer or CPA. If nothing on the list reaches a customer, go to `finding-the-bottleneck`.

## Sources

- [How to Operate](https://www.ycombinator.com/library/dY-how-to-start-a-startup-how-to-operate), Keith Rabois: simplify, one problem, paired metrics, dashboard, anomalies.
- [Team and Execution](https://www.ycombinator.com/library/dR-how-to-start-a-startup-team-and-execution), Sam Altman: focus, growth, deadlock, competitors.
- [23 Tactical Company Building Lessons](https://review.firstround.com/23-tactical-company-building-lessons-learned-from-scaling-stripe-and-notion/), Cristina Cordova: requests and bump discipline.
- [30 Tips for New Startup Employees](https://review.firstround.com/30-tips-for-new-startup-employees/), various operators including Behrens Wu: 80/20 grouping.
