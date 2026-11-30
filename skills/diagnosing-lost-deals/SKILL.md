---
name: diagnosing-lost-deals
description: Compares the logged reason for lost deals with evidence in emails, notes and consented transcripts, ranks real causes by value, and runs the same warnings on open deals. Use when a founder says why did we really lose these, turn our calls into weekly fixes, everyone says price, do a win-loss review. Not for churn of paying customers or forecast totals (inspecting-sales-forecasts).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Diagnosing lost deals

"Price" is the easiest reason to log and often wrong. Find what the record actually shows and turn it into fixes.

## Light path

Three largest losses: logged reason, strongest evidence, likely cause, confidence. One fix.

## Ask

- Lost and open deals with value, dates, CRM reason.
- Emails, chats, notes, transcripts that may lawfully be used; who consented.
- Conversations that happened offline. Never fill gaps with guesses.

## Procedure

1. Take the largest losses first, plus a few wins for contrast (house rule).
2. Copy the logged reason into its own column before reading anything.
3. Tag independently: economic buyer reached (the person who controls money), pain shown, value math believed, champion active, next step dated, competition, product gap.
4. For each tag cite date and source, or write unknown.
5. State the evidenced cause and confidence: low, medium, high.
6. Compare with the log. Mismatch rate = mismatches / reviewed.
7. Have a person who was in the deal check it.
8. Route each cause: product, marketing proof, sales skill, qualification.
9. Run the same tags on open deals and raise warnings.
10. Treat repeated failed objections like bugs: change discovery, proof or demo, recheck next week.

Checkpoint: do not name a top cause until it appears in at least three deals (house rule); before that call it a hypothesis.

## Decision rules

- **Warn** when a deal is late in its process with no economic buyer, or the buyer reacted badly to the value math (Vercel practice).
- **Recording tradeoff.** Abel: do not record an intro call, executives become careful. Grosser: analyse every interaction. Separator: written notes on sensitive first calls, consented recordings later.
- **Price** counts as cause only if the buyer believed the value and the amount still failed (house rule).
- **Asking the buyer:** one short neutral message after the decision, from someone not selling (house rule). Accept silence.
- **Late loss** with no champion: cause is qualification, not closing.

| Evidence pattern | Likely cause | First fix |
|---|---|---|
| No owner of money met | Qualification | Entry level, `writing-cold-emails` two-level plan |
| Value math rejected | Proof | `building-business-cases` with their numbers |
| Good test, no movement | No event or champion | `inspecting-sales-forecasts` questions |
| Same objection often | Discovery, proof or demo | `running-sales-demos` change and recheck |
| Missing must-have in several | Product | Roadmap decision with lost value |

(Table is a house rule.)

## Mistakes to check for

- Accepting "price" or "timing".
- Inferring cause from one call.
- Missing offline talks, then calling the owner careless.
- Using the review to blame a seller.
- Counting value of deals that were never qualified.

## Example

At Vercel the largest quarterly loss was logged as price. Evidence showed no real contact with the economic buyer and cost math that did not convince. The first version of the tool took about two days (company claim, verify).

## Output

1. Table: deal, value, logged reason, evidenced cause, confidence, sources.
2. Lost value by verified cause, mismatch rate, sample size, unknown share.
3. Open-deal warnings with the evidence.
4. Fix list for the week: owner, change, how it will be checked.
5. Questions for the team where the record is silent.

## Stop

- Recording and employee-monitoring rules vary; consent must be verified. Not reviewed by a lawyer.
- Remove personal data not needed for the review. Do not upload transcripts to other services.
- Draft only. If under five losses exist, say trends cannot be seen.

## Sources

- [Jeanne DeWitt Grosser, Vercel COO (promotes Vercel)](https://www.youtube.com/watch?v=RmnWHz8HD74) - loss review, warnings, Vercel case
- [Jen Abel, enterprise sales](https://www.youtube.com/watch?v=YS9In813jJ0) - caution on recording first calls
