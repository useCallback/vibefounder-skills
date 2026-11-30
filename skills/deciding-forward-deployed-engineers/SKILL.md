---
name: deciding-forward-deployed-engineers
description: Decides whether to use forward deployed engineers, implementation staff or neither, with unit economics, pod roles, interview kit and stop rules. Use when a founder asks do we need FDEs, are we a consultancy, which customers get field engineers, write our FDE hiring plan. Not for general engineering hiring or for small custom requests (screening-bad-revenue).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Deciding forward deployed engineers

FDEs (engineers who build inside a customer's operation) can find a product or hide a missing one. Most startups should first try a repeatable product.

## Light path

Run the three-feature check and the deal margin. Answer FDE / implementation lead / neither, with one reason.

## Ask

- Customers, contract sizes, what differs between them, hours spent per account.
- What triggered the idea, a real week's work, success measure.
- Margins, reused parts, who owns maintenance. No guessed contract values.

## Procedure

1. Try to prove a repeatable product works. If yes, stop: no FDE.
2. Check: big customers, product that does not prescribe one way, hard problems that vary by customer, knowledge only visible from inside.
3. Identify role: quota or demos = sales; repeated go-lives of the same product = implementation; better signal only = product manager or customer-facing engineer.
4. Find one of the customer CEO's top five problems and a senior sponsor.
5. Price labour per account by quarter: contract, value, hours, gross margin, reused components.
6. Staff a pod: **Echo** (domain rebel, analyst, account owner) and **Delta** (fast prototyper).
7. Map every approver, including IT, above all for on-premise.
8. Book an executive review months ahead and build toward it.
9. Price the solved outcome with a ramp as use grows.
10. Feed repeats to product; name the maintenance owner and an end date.
11. After proof, deploy widely, then take the next larger problem.

Checkpoint: the second similar customer must be easier. If hours follow revenue and reuse stays flat, stop and review.

## Decision rules

- **Do it?** McGrew tells most founders not to; his hosts are enthusiastic, citing over 100 YC startups hiring FDEs (verify). He grants the consultancy criticism is a real risk.
- **What is an FDE?** Balaji: invents beyond any roadmap, not implementation. Stauch: ordinary product engineers close to customers. Honsa: deployment plus coding for some segments only. Separator: how fixed the product is.
- **Good or bad sign?** Lemkin: agents fail without deployment help. Degnan: glorified services. Separator: go-live gain versus gross margin. Abel: fine if it removes buyer work, bad if the product is too hard.
- **Economics:** a full-time person on a $100k deal breaks it (Abel). Normal path: less work per customer at steady price. FDE path: work may stay level if contract value rises, with margin from negative to positive in one to several years (McGrew).
- **Where:** an upmarket motion, not self-serve (Honsa). Serval: about 20% of time with customers, accounts over 1,000 employees (Stauch). Onsite with the largest accounts.
- **End** work that iterates endlessly with capped software value.
- **Interview:** a real unsolved customer problem, "teach us how you used technology on a problem", plus the normal coding bar. Look for no fixed playbook, grit, compulsive building, business curiosity. Balaji saw rigid habits from a decade in one large firm as a warning; judge the person, not the employer.

## Mistakes to check for

- One person for all roles. FDE title as fashion.
- Building what the sponsor asks, not what solves the problem.
- A perfectionist in Delta; a status-quo loyalist in Echo.
- No product team to receive learning; abandoned field code.
- Features no one else needs; serving every customer.

## Examples

Serval's FDEs built 60+ integrations and an SLA system. Ironclad kept legal engineers for high-value accounts. Castle ramped payment on successful calls. HappyRobot sells logistics agents to firms such as DHL. A $3M AI deal was reportedly won by the field engineer. The Looker account in one source gives figures that do not multiply; use your own numbers. Job posts up 800% Jan-Sep 2025: verify.

## International founders

A Palantir engineer spent weeks in a small German town and found floor reality unlike the contract. Plan travel, language and work permits: verify.

## Output

Verdict; three-feature check; role choice; account table by quarter with alarm; pod and sponsor; scope with end date and owner; contract ramp outline; interview kit.

## Stop

- Employment, visa and contract terms go to advisers; not reviewed by a lawyer. Draft only.
- No maintenance owner, no field build.

## Sources

- [Bob McGrew, ex Palantir and OpenAI (YC)](https://www.ycombinator.com/library/Mt-the-fde-playbook-for-ai-startups-with-bob-mcgrew) - model, pods, pricing, warning
- [Balaji, Honsa, Stauch, Bien, Tabb, Siu on FDEs](https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/) - fit, role confusion, interview, Serval, Ironclad
- [Jen Abel, enterprise sales](https://www.youtube.com/watch?v=YS9In813jJ0), [Jason Lemkin, SaaStr](https://www.youtube.com/watch?v=I-R1bc1rlFs), [Chad Peets and Chris Degnan (they sell team-building services)](https://www.youtube.com/watch?v=vRPBhik_AXU) - margin and services dispute
