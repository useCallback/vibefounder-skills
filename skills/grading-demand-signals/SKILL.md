---
name: grading-demand-signals
description: Grades customer calls, emails, signups and pilots as pull, polite, reject or untested, computes the pull rate among unconnected people, and returns a verdict with one test that could disprove it. Use when a founder says "here are notes from 14 calls, am I fooling myself", "people love it but nobody signs", "score this call", "is this waitlist real" or "they keep taking meetings". Includes calculation steps. Not for deciding fit of a live product with retention data (judging-product-market-fit).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Grading demand signals

Founders read kindness as demand. Grading what people did, one event at a time, removes most of that error.

## Light path

One call: list what the person did that cost them money, data, time or reputation. Nothing? Grade it POLITE or UNTESTED and give the one question to ask next time.

## Ask

- Raw notes or events, with who the person is and how you know them.
- What you asked of them: payment, data, introduction, trial.
- What happened afterwards, including use the day after.

## Procedure

1. Split notes into events: call, chat, signup, email, pilot, payment, referral. Remove your interpretation.
2. Code each:
   - **PULL:** asks price or date unprompted; books other teams during the call; installs unproven software; files feature requests; pays; refers peers; begs for access; complains of not being billed.
   - **POLITE:** "makes sense"; more meetings with no contract; wants updates; a favour trial.
   - **REJECT:** strong negative emotion or a clear no.
   - **UNTESTED:** nothing was asked of them.
3. Mark influence: friends, batchmates, investor network, brand-name advisers.
4. Check use the day after the "wow" and again later.
5. Compute the pull rate with [references/calculation.md](references/calculation.md). Report counts and interval.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
6. List what the PULL people share, and whether they want the same thing. Scattered uses are not one market.
7. Read every REJECT: is the customer, product or pitch wrong?
8. Give the verdict and one test that could disprove it.

**Checkpoint:** could a stranger with your notes reach the same codes? If not, the notes contain interpretation.

## Decision rules

- POLITE counts as zero, not half.
- Interest enough for meetings and not a contract: not a priority (London, Gusto).
- London estimates about 90% of talks sit in an uninformative middle. His opinion, not data.
- Two of ten instant yeses is good **if** you can describe the two and find ten like them (London).
- Buying and waiting for missing features is stronger than "one more thing and I will buy". Building the extra item hides whether need exists (Amin, Clay).
- Later signs: self-styled experts and agencies, users carrying it to new jobs, bugs reported at once (Clay); a sale to a company the founders did not recognise (Encord); success despite mistakes (Grinich).

**Disagreement, kept apart: will you know?**

Reinhardt: fit is sudden, and if you must ask, assume no. Encord: it compounded daily and was visible in hindsight. Airtable: S-curves for years. Branch (house rule): an urgent existing job with self-serve use can spike; long integration, horizontal tools and early markets compound, so look for repeat use and referrals.

## Mistakes to check for

- Agreement to a trial counted as use of it.
- Website chats, press or a funding round read as traction.
- A hired executive or famous adviser as validation.
- Paying customers in the wrong use case.
- One customer's edge case read as a broad gap.

## Examples, not benchmarks

Segment pitched five ideas: four got courtesy; for the fifth, the architect arranged three other teams. Its library landing page drew about 300 Hacker News votes and thousands of stars, where an earlier idea drew vague interest. Binti's users named neighbouring counties.

## International founders

London's earlier Israeli startup had endless meetings with a major airline and no contract. A large local logo's interest is not evidence.

## Output

1. Event table: event | person | connected? | what they did | code | cost to them.
2. Counts, pull rate, interval, costly pulls.
3. What pullers share; what rejecters say.
4. Verdict: pull, unclear, none, untested. With under ten tested strangers, say "too few to conclude".
5. One disproving test with date.

## Stop and limits

Never upgrade a code to please the founder, and never invent an event. Customer notes are private: use initials. If most events are UNTESTED, stop grading and design an ask (writing-pull-hypotheses).

## Sources

- [Finding Product-Market Fit (Peter Reinhardt, Segment)](https://www.ycombinator.com/library/86-how-to-start-a-startup-finding-product-market-fit): true and false signals, sudden fit
- [Gusto's Path to PMF (Tomer London, CPO)](https://review.firstround.com/gustos-path-to-product-market-fit/): emotional tails, two in ten, airline story
- [Clay's Path to PMF (Kareem Amin, CEO)](https://review.firstround.com/clays-path-to-product-market-fit/): masked need, later signs
- [To Learn a New Market, Start by Building (Othman Laraki, Color)](https://review.firstround.com/to-learn-a-new-market-start-by-building-your-product/): influence
- [Binti's Path to PMF (Felicia Curcuru, CEO)](https://review.firstround.com/bintis-path-to-product-market-fit---8212--lessons-in-immersive-user-research/), [Kubecost's Path to PMF (Webb Brown, CEO)](https://review.firstround.com/kubecosts-path-to-product-market-fit-how-the-co-founders-validated-their-idea-with-100-customer-conversations/): referrals; install and pay
- [WorkOS's Path to PMF (Michael Grinich, CEO)](https://review.firstround.com/workos-path-to-product-market-fit/), [Why Physical AI Is the Next Platform Shift (Eric Landau, Encord)](https://www.ycombinator.com/library/cM-why-physical-ai-is-the-next-platform-shift), [Airtable's Path to PMF (Andrew Ofstad)](https://review.firstround.com/airtables-path-to-product-market-fit-lessons-for-building-horizontal-products/): pull despite flaws; slow compounding
