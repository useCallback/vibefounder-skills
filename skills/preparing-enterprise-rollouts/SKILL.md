---
name: preparing-enterprise-rollouts
description: Builds the admin and security readiness matrix, integration plan, workshop and a shared onboarding roadmap with owners and a first-value date for a large customer. Use when a founder asks what will a 10,000-person customer require, when do we need SOC 2, make a 30-day onboarding plan, customers sign but do not use it. Not for winning the signature (planning-enterprise-close).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Preparing enterprise rollouts

Signed customers who never start are future churn. Optimizely found six-figure customers with no test run after a year.

## Light path

One customer: name the first-value event, its date, the two people needed on their side, and the top blocker.

## Ask

- Users, teams, tools to connect, IT and security requirements, signed date.
- Owners on both sides, engineers available at the customer, current usage numbers.
- What you support today. Mark unknown; never claim a control that is not live.

## Procedure

1. Start before signing. Map power user, manager chain, IT or security lead, end users.
2. Fill a matrix of need / have / gap / date: role-based access, SAML and SCIM (company login and automatic user setup), audit logs, own API keys, hosting or region, data export, usage oversight.
3. Win IT before any pilot that needs connections.
4. Define first value: one observable act by a real user.
5. List the work for each customer team with owners on both sides.
6. Do imports and setup yourself where possible.
7. Compress to early value; check in often. Treat it as an internal priority with one owner.
8. Run a "magic wand" workshop (Gumloop): each person says what they would automate, then build several in the room.
9. Live where people work, in shared channels so that peers see it. Supply templates and real cases.
10. Track teams, connections, repeat use. Usage is the finish line.
11. Escalate blocks to the champion with one clear request.

Checkpoint: no first value by the agreed date, then a call that week with champion and owner.

## Decision rules

- **Plan before contract.** Optimizely later refused contracts without a signed implementation plan. Use it when success needs customer work.
- **Intensity.** Vanta: an intense two weeks beats a year-long promise.
- **Build a large customer's request?** Gumloop builds most; Blacksmith refuses one-offs to stay small. Test: would other customers want it, and can the team carry it? See `screening-bad-revenue`.
- **Hand over to customer success at once, or keep the seller?** Expansion models keep the seller; technically complex products add success staff immediately (a16z, Vanta). Choose by whether growth inside the account depends on selling or on setup.
- **Security certificates.** Aleph spent about $10K of $100K cash on SOC 2 (a control report) at three people. One firm; price and need vary: verify. Do it when real buyers are blocked by it.
- **Free consulting** can hide product gaps (Segment). Log hours by gap.
- **"Do anything" tools** need examples; blank screens fail.
- **A great champion** may teach you enterprise selling; Gumloop hired theirs.

## Mistakes to check for

- Demo before permissions.
- Assuming the customer will implement, or has engineers.
- Assuming one buying pattern for all large firms.
- Hidden depth under each "simple" feature.
- Counting logins instead of repeat work.

## Examples

Gumloop opened to 4,000 or 8,000 Shopify staff in a day (speakers differ). Aleph staff checked early reports by hand. Recall.ai sees selling as helping buyers through their own process.

## International founders

Gumloop contrasts a rigid European health firm's IT with Shopify. Expect region hosting and works-council or privacy questions in some countries: verify.

## Output

1. Stakeholder map. 2. Readiness matrix with gaps and dates. 3. Shared roadmap: task, their owner, our owner, date, status. 4. First-value event. 5. Workshop agenda. 6. Dashboard: time to first value, contracted versus implemented revenue, teams, connections, repeat use. 7. Renewal risks.

## Stop

- Security, privacy and health-data duties need qualified advisers; not reviewed by a lawyer.
- Do not promise dates for gaps the team has not scheduled.
- Draft only; contact nobody.

## Sources

- [Pete Koomen, Optimizely](https://www.ycombinator.com/library/LF-enterprise-sales-for-founders) - implementation plan rule; [Stevie Case, Vanta CRO](https://review.firstround.com/executive-function-stevie-case-cro-vanta/) - two weeks; [Joe Morrissey, a16z: Getting Ready to Move Upmarket](https://a16z.com/getting-ready-to-move-upmarket/) - Segment service gaps
- [a16z: Adding Top Down Sales](https://a16z.com/the-20m-to-500m-question-adding-top-down-sales/) - seller versus success; [Stripe Atlas: first 10 customers](https://stripe.com/guides/atlas/starting-sales) - do setup yourself; [Tom Blomfield, YC](https://www.ycombinator.com/library/Mo-the-sales-playbook-for-founders) - implemented versus signed
- [Gumloop founders (YC)](https://www.ycombinator.com/library/bI-building-ai-agents-for-everyone) - workshop, permissions; [Aleph founders (YC)](https://www.ycombinator.com/library/d1-aleph-the-ai-platform-for-modern-finance) - SOC 2, manual checks
- [Blacksmith founders (YC)](https://www.ycombinator.com/library/kL-the-1b-company-fixing-ai-s-software-bottleneck) - refusing one-offs; [Recall.ai founders (YC)](https://www.ycombinator.com/library/d8-recall-ai-unlocking-the-world-s-conversations) - helping the buyer's process
