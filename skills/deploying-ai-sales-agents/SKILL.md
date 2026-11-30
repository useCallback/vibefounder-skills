---
name: deploying-ai-sales-agents
description: Plans the rollout of an AI agent for one sales workflow, with human baseline, training set, review queue, segment ownership, build-or-buy choice and go-live gate. Use when a founder asks should an AI agent handle inbound leads, our AI outbound emails are bad, build or buy an AI SDR, how many people to review agents. Not for writing one email (writing-cold-emails) or support bots in general.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Deploying AI sales agents

An untrained agent sends bad work faster. Automate a workflow that works by hand, keep a human in review, and move people only when results match.

## Light path

Pick one job, write the human steps, name the owner and baseline. If any is missing, answer not yet.

## Ask

- Workflow, volume, who does it best, current conversion, touches, response time.
- Data sources and permissions, CRM quality, countries of recipients, engineering hours.
- Vendor offers as written. Do not invent performance.

## Procedure

1. Test your site as a stranger (`testing-buying-journey`); list jobs nobody does today.
2. Choose one: prefer inbound qualification, support, or leads sellers dropped.
3. Shadow the best human. Write each tab, lookup and decision.
4. Record baseline: lead to opportunity, touches to convert, response time.
5. Name one owner with reserved daily hours.
6. Load best messages, site, docs. Answer the agent's questions.
7. Draft mode: agent decides and writes, human reviews and sends. Log every reject and edit with reason.
8. Correct daily for about 30 days.
9. Gate: conversion at least equal to baseline, error types under the limit, no duplicate contact.
10. Assign database segments to each agent before adding a second.
11. Compute net benefit = old labour - (reviewer + build + run + vendor), counted only if baseline holds. Review load = drafts a day x minutes each.
12. Monitor reject rate, duplicates, conversion, complaints weekly.

Checkpoint: cannot write the workflow down, do not automate it.

## Decision rules

- **Gate (Vercel, company numbers, verify):** conversion flat with fewer touches; 10 inbound staff became 1 reviewer and 9 moved to outbound; one engineer at 25-30% time for 6 weeks; about $1,000 a year to run.
- **SaaStr (Lemkin):** 8-10 people became 1.2 humans and 20 agents with similar, not better, output; 1-2 hours daily correction in month one, then 10-15 hours weekly for 20 agents.
- **Build or buy?** Grosser: your context is the value and building is cheap. Lemkin: buy unless you have a strong, eager engineer. Separator: engineering capacity and how special the workflow is. Choose the vendor whose named person will train it with you. He quotes about $50k entry plus $25k help (verify).
- **Outbound by agent?** Lemkin: a trained agent beats average sellers. Degnan and Peets: AI outreach is embarrassing, use phones. Separator: high-volume or untouched leads versus relationship and critical sales.
- **Volume:** hand-write for about 50 named high-value accounts; agents at about 5,000.
- **Order:** legible, repeatable work first; deep enterprise prospecting last.
- **Disclosure:** Lemkin saw no response difference when AI was disclosed. That is not legal clearance. House rule: disclose the agent, never pose as a person.

## Mistakes to check for

- Switching on untrained and leaving it; delegating to an agency.
- Training on a mediocre human.
- Two agents contacting one person.
- Wrong facts: SaaStr's agent gave wrong event dates.
- Counting labour saved while conversion falls.
- Ignoring call and SMS consent.

## Examples

Reactivating ignored leads got a claimed 70% response. A general content bot led to a $70k sponsorship. Stripe's 2017 version failed on false positives. Single cases.

## International founders

Lemkin expects AI calling to be slower in Europe. Consent, automated-decision and AI-disclosure rules differ: verify for each recipient country.

## Output

1. Chosen job and why. 2. Written workflow. 3. Baseline table. 4. Training set list and owner calendar. 5. Review log: draft, decision, reason, fix. 6. Segment ownership map. 7. Build-or-buy table. 8. Go-live gate and rollback trigger. 9. Net-benefit sheet.

## Stop

- Plan and drafts only; do not switch on, send or call.
- Law check: CAN-SPAM, GDPR/ePrivacy, TCPA (US calls and texts), local AI and recording rules: verify. Not reviewed by a lawyer.
- Roll back on any wrong price, promise or duplicate contact until fixed (house rule).
- Staff changes need employment advice.

## Sources

- [Jason Lemkin, SaaStr](https://www.youtube.com/watch?v=I-R1bc1rlFs) - training loop, SaaStr numbers, vendor choice
- [Jeanne DeWitt Grosser, Vercel COO (promotes Vercel)](https://www.youtube.com/watch?v=RmnWHz8HD74) - shadowing, gate, build case
- [Chad Peets and Chris Degnan (they sell team-building services)](https://www.youtube.com/watch?v=vRPBhik_AXU) - dissent on AI outreach
