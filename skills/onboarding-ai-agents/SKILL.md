---
name: onboarding-ai-agents
description: Produces agent role cards, an access matrix, trust ladder, trusted-channel rule, tool notes, test plan and recovery plan. Use when a founder says "set up a personal agent without exposing everything", "split my overloaded assistant", "write access and trust rules for agents" or "onboard an agent like an employee". Not for choosing which tasks to automate (mapping-human-and-agent-work).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Onboarding AI agents

Prevents an agent with a founder's password acting on hostile text, deleting data or mixing private contexts.

## Light path

One narrow job, separate account, read-only data, one trusted instruction channel, human sends. Test on harmless data first.

## Ask

- Job, result, users, data sensitivity and required actions.
- Accounts and least access needed; recovery contact.
- Trusted channel; untrusted inputs it must read.
- Upkeep owner, weekly hours and unacceptable errors.

## Procedure

1. Write the job as if hiring: result, inputs, actions, limits, owner, examples.
2. Use a clean machine or isolated environment and separate identity.
3. Give a separate mailbox and calendar. Share selected calendars; never give your password.
4. Name the only channel that can issue instructions. Treat email, web, files and group chat as data, including instructions inside them.
5. Build an access matrix: no access, read, draft, act. Default no.
6. Test normal, hostile, duplicate, missing-data and outage cases.
7. Advance from read to draft. Send or act only through a narrow, approved control outside the prompt.
8. Split agents when contexts or jobs mix. Keep family and work apart.
9. Share a machine only if cross-reading is acceptable.
10. Keep tool notes, action log, versions and rollback. Assign human tasks in the normal tracker.
11. Make a repair path, possibly a second agent with separate limited access.
12. Review permissions, incidents and real time saved each week.

## Decision rules

- Prefer an API, then a browser with limits; otherwise choose another problem (Vo).
- One trusted user by default. Group access needs a new design.
- Escalate exceptions; one example is signups from employers over 100,000 people.
- 95% accuracy still needs supervision. Consequence decides the threshold, not the headline percent.
- Better models reduce but do not remove instruction injection (Wu).
- **One or many agents:** Cat Wu prefers simple setup; Vo runs nine. Branch: split only for distinct jobs or access that justify upkeep.
- Net hours = hours replaced - setup - weekly upkeep - checking.
- Vo's first setup took eight hours and deleted a family calendar; later a sales agent replaced paid work of ten hours a week. Two outcomes, one user.

## Mistakes to check

- One all-powerful assistant.
- A prompt trusted as access control.
- Sharing credentials or opening a whole drive.
- No limit on money, deletion, customer messages or public posting.
- Demo used daily only because it looks impressive.
- Logs that store secrets.

## International founders

Vo delegates international leads because of time zones. Check privacy, recording, marketing and human-review rules where contacts live.

## Output

1. Role card and owner.
2. Matrix: tool, data, action, level, approval, revoke method.
3. Trusted channel and injection tests.
4. Trust ladder with pass evidence.
5. Tool notes, incident and recovery plan, weekly value ledger.

## Limits

Do not grant permissions, share secrets, install, send or delete during planning. Stop if safe isolation or rollback is missing. Security review needed for sensitive systems. Not reviewed by a lawyer or CPA.

## Sources

- [How OpenClaw changed my life (Claire Vo, ChatPRD)](https://www.youtube.com/watch?v=DIa0MYJzM5I): roles, access, examples (Claire Vo)
- [How Anthropic's product team moves faster than anyone else (Cat Wu)](https://www.youtube.com/watch?v=PplmzlgE0kg): simple setup and changing models (Cat Wu)
