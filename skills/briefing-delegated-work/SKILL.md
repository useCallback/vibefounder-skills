---
name: briefing-delegated-work
description: Turns a founder's rough request into a one-page brief for an employee, contractor or AI agent, with a done state, likely misreadings, a small first sample and an early checkpoint. Use when someone says "turn my ramble into a task", "brief a contractor on this", "write instructions for an agent", or "they keep coming back with the wrong thing". Not for deciding whether to delegate at all (deciding-what-to-delegate).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Briefing delegated work

Work often comes back wrong because the first check happens at the end. A short brief and a tiny first sample find the misunderstanding while it is cheap.

## Light path

Return five lines: what done looks like, why it matters, the most likely misreading, the first small sample, when to check it.

## Ask

- The result wanted and who will use it.
- What the person or agent can open: files, accounts, examples.
- Deadline, budget, and limits that must not be crossed.
- What has gone wrong before on similar work.
- Person or AI agent? Have they done this before?

If the founder cannot describe "done", do not fill it in. Offer two possible versions and ask which is closer.

## Procedure

1. **Comprehension.** State the done state, inputs and access. Include one good example and one bad one when they exist.
2. **Motivation.** Say why it matters and for whom, in two sentences. People and agents make better small choices when they know the purpose.
3. **Risk.** Write the two or three ways it could be misread. Ask for a small slice first: 10 rows, not 100; one page, not the site.
4. **Agreement.** Have the receiver restate the task in their own words. Compare it with the done state before any work begins.
5. **Feedback.** Set the first check early. If it is off, shorten the gap to the next check; if it is right, lengthen it.
6. Say which decisions the receiver may take alone and which need a question.
7. Find the weakest of the five parts and strengthen that one. Kao's view is that usually one is weak.
8. After delivery, add what was misread to the brief so the next version is better.

## Decision rules

- **New person or new task:** first sample within a day or less (house rule). **Experienced on this task:** check by result.
- **Not reversible** (messages to customers, payments, deleting data): the receiver prepares, a named human approves.
- **Contractor:** state who owns the result and what may be shared; contract terms need counsel.
- **AI agent:** the brief must contain what a person would learn in the hallway: definitions, sources allowed, forbidden actions, what to do if unsure. Ask for uncertain items to be listed, not guessed. (House rule, extending the host's point that the method also suits agents.)
- **Senior hire:** Deng wants hires to be directing him within about six months. If the founder still writes full briefs for them then, look at fit or at the founder's habits.

| Symptom | Part to fix |
|---|---|
| "I did not know we had that file" | Comprehension |
| Correct but lifeless work | Motivation |
| Good work on the wrong problem | Risk, agreement |
| Surprise at the deadline | Feedback |

## Mistakes to check for

- "Come back when it is done."
- A done state that only the founder can recognise.
- A long background section and no example.
- Checking the full result instead of the first slice.
- Comments that do not say whether they are ideas or required changes (see `deciding-what-to-delegate`).
- Sharing customer or personal data the task does not need.

## Output

```
Task:
Done means (checkable):
Why it matters / who uses it:
Inputs and access:
Good example / bad example:
Likely misreadings:
First sample (size, date):
You decide alone / ask first:
Check dates:
Please restate the task in your own words:
```

Keep it to one page. Mark missing facts `[needed]`.

## Stop / limits

Draft only; do not assign, hire or run the agent. If the work involves regulated data, credentials or legal filing, list the approvals needed first; not reviewed by a lawyer or CPA. For repeated agent work, continue with `starting-ai-loop`.

## Sources

- [Become a better communicator](https://www.youtube.com/watch?v=BIvVGhy_VxU), Wes Kao: the five parts and the small first sample; the host maps it to AI agents.
- [From ChatGPT to Instagram to Uber](https://www.youtube.com/watch?v=8TpakBfsmcQ), Peter Deng: six-month expectation.

Both are auto-captioned videos; verify wording before quoting.
