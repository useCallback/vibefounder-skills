---
name: scoping-mvp
description: Turns an idea or long spec into a small version people can use, with a manual-work map and triggers for later automation. Use when a founder says "cut this spec to two weeks", "what can we do by hand?", "what should the MVP include?" or "when do we build tooling?". Not for validating demand, choosing a tech stack in depth, or deciding the launch date.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Scoping an MVP

Prevents months of building steps that a person, spreadsheet or rented tool could have done, and prevents a tiny release that does nothing useful. MVP means minimum viable product: the smallest thing that creates real commitment.

## Light path

Ask for the one user, the one job and the deadline. Reply with three lists: must work, do by hand, not now.

## Ask

- Who is the first user and what problem do they have, in two sentences?
- What must be true for them to pay, switch or return?
- Who builds, how much time, and what exists already?
- Any legal, safety or money-handling limits?

## Procedure

1. Name the stage. Prototype: days, to show. MVP: weeks for most software, to get commitment, ideally payment. After launch: improve. Do not judge one stage by another's goal (Hu).
2. Storyboard the customer from discovery to review. Mark the single step where value arrives.
3. Serve one person by hand first. Describe their ideal experience, deliver it, and note every manual minute (Chesky).
4. Slice the first version by geography, data type, user type, device and situation until one slice fits the deadline.
5. For every step choose manual, third-party or code. Write code only for what a person cannot do.
6. Set the deadline, write the spec, then cut, including parts that feel important (Seibel).
7. List what is knowingly broken, who it affects and why that is acceptable.
8. Checkpoint: can one real user finish the valuable step this week? If not, cut again.
9. Run it. Track each order in a spreadsheet.
10. Scale in order: founders, contractors, a coordinator, then tools. Move to the next only when the current one breaks.

## Decision rules

- **Plan for the next size only.** Build for 10 to 100 users, not a million (Hu). Dessaigne says to assume about 90% of early code is discarded.
- **What to keep or throw away.** Cagan favours disposable prototypes; Graham favours refining the prototype into the product. House rule: refine when the same people continue working code; discard cheap tests of a risky idea.
- **Bad and quick, or lovable?** Seibel: quick, when the problem is unproven. Verna: minimum lovable, when the category is crowded and building is cheap.
- **Heavy MVP** (regulated, biotech): start with a site that explains the offer (Seibel).
- **AI idea:** a person may stand in for the model in a test (Nika). House rule: tell the user a person is involved.
- **Depth or breadth?** Chesky: perfect it for one, then scale separately. NFX: run many experiments. House rule: depth finds the service, breadth tests variants.
- **Automate when** repeated manual steps are stable. Homejoy accepted 3-5% of cleaners by hand before it knew which questions mattered for an online form.
- **If it fails:** keep customer and problem, change the solution. Changing the customer or problem is a pivot (Seibel).

## Mistakes to check for

- Automating screening before knowing what predicts quality.
- Charging hourly for custom work until you are a consultancy (Graham).
- Minimum without viable: the user cannot finish the job.
- Breaking rules or misleading third parties to be scrappy. FlightCar's hidden use of a transit lot drew police.
- Hardware: use renders or hand assembly before tooling (Pebble hand-assembled its first several hundred).

## Output

1. Stage and one success event.
2. Storyboard table: step | manual, third-party or code | minutes by hand | owner.
3. In, out, and knowingly broken lists.
4. Automation triggers: "when step X repeats N times unchanged, then ...". The founder sets N.
5. Deadline and first user by role, not an invented name.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Stop if the manual version needs a licence, handles medical or financial risk, or could harm someone; list questions for a qualified adviser (not reviewed by a lawyer or CPA). Draft only. Next: `deciding-launch-timing`, `running-usability-tests`.

## Sources

- [Diana Hu, YC](https://www.ycombinator.com/library/Is-tips-for-technical-startup-founders): stages and next-size building.
- [Paul Graham, Do Things that Don't Scale](https://www.ycombinator.com/library/96-do-things-that-don-t-scale): manual work, consulting risk, hardware.
- [Adora Cheung, Homejoy (YC)](https://www.ycombinator.com/library/dS-how-to-start-a-startup-building-product-talking-to-users-and-growing): storyboard and Homejoy.
- [Brian Chesky, building company culture (YC)](https://www.ycombinator.com/library/JN-how-to-start-a-startup-building-company-culture-part-i): one-person service and staged scaling.
- [NFX, next mental state](https://nfx.com/post/next-mental-state-for-founders): breadth contrast. [Two-time founder talk (YC)](https://www.ycombinator.com/library/M1-building-a-2-billion-saas-company-lessons-from-a-two-time-founder): caution.
- [How to Plan an MVP (Michael Seibel, YC)](https://www.youtube.com/watch?v=1hHMwLxN6EM); [Michael Seibel, How to Get and Test Startup Ideas](https://www.youtube.com/watch?v=vDXkpJw16os): deadline, cutting, pivot distinction.
- [Nicolas Dessaigne, Algolia and YC](https://www.ycombinator.com/library/Lu-how-to-start-a-dev-tools-company): discarded code. [Paul Graham, Design and Research](https://paulgraham.com/desres.html): refined prototype.
- [Elena Verna, Lovable](https://www.youtube.com/watch?v=6qAB6aUMIeA): lovable view. [Marily Nika, AI and product management](https://www.youtube.com/watch?v=qNPPoj1qUG0): standing in for the model. [Ryan Glasgow, Sprig (First Round)](https://review.firstround.com/8-product-hurdles-every-founder-must-clear-this-pm-turned-founder-shares-his-playbooks/): build only the non-manual part.
