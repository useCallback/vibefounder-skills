---
name: planning-customer-research
description: Chooses a research method and decides whom to interview, producing a decision memo, a sampling grid (your users, rivals' users, users of nothing), recruiting routes, a goal per audience and a weighting rule. Use when a founder asks "who should I interview before building", "survey, focus group, analytics or visit", "we only have 8 interviews, pick the groups", "are my friends misleading me" or "power users want X but growth is flat". Not for interview questions (running-discovery-interviews).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Planning customer research

Founders interview whoever is easy to reach, then build for them. Choose the decision first, then the people.

## Light path

Ask which decision the research will change. Name one group whose answer could change it, one route to reach six of them, and stop.

## Ask

- The decision and its date.
- Everyone who uses, pays, approves, blocks or benefits.
- Current users, rivals, and who uses nothing.
- Contacts already available. Mark them as warm.
- Languages and countries.

## Procedure

1. Write the decision and the biggest unknown: desire, feasibility, roadmap or buyer politics.
2. **Pick the method:**

| Question | Method |
|---|---|
| Who are they? | Profiles, data, survey, visits |
| How do they use it? | Analytics, usability sessions, visits |
| Where do they get stuck? | Usability sessions, analytics |
| Why, what do they like or want changed? | Interviews, usability, visits; surveys and focus groups with care |
| A new product? | Deep need plus what is newly possible, shown as a prototype |

3. Find which party drives the outcome. Twitch viewers followed broadcasters, so broadcasters came first.
4. Build the grid: your users / rivals' users / users of nothing, by segment, plus small, medium and large extremes.
5. Choose the first cell by goal: quick growth, rivals' users; a larger market, non-users; retention, own users and people who left.
6. Give each audience its own goal (table in Decision rules).
7. Recruit the needed, not the reachable: message inside their platform, find a work email, meet at events and interview later.
8. Ask each for the next introduction; log chain depth.
9. Stop at about six to eight per similar group.
10. Return to the same people after shipping; they convert first. Redo the grid as the company changes.

**Checkpoint:** report empty cells, cells under six, and percent warm.

## Decision rules

| Audience | What they can tell you |
|---|---|
| Strangers in the role | Desire |
| Companies that already solved it | Roadmap: how, what mattered, what did not |
| Gatekeepers such as IT admins | Blockers: showstopper or nice to have |
| Failed and successful founders | Failure points |
| Specialist lawyers | Regulation |
| Investors | Fundability and introductions, not desire |
| Coworkers, if they are the target | Problems with an existing tool |

- Weight problems that stop use above complaints from people who keep using (Shear).
- Extract the goal under each request; Twitch built for goals.
- If nobody will talk unpaid, ask whether they care (Shear).
- In B2B, a stranger's repeated time beats words, since the money is the company's.
- Focus groups contaminate individual answers; usage data does not give reasons (Cagan).

**Disagreement, kept apart: people you know**

Glasgow excludes everyone he knows. Linear's founders relied on coworkers and friends. Altman starts with known people but charges them. Labelbox used warm introductions; Sierra insisted on strangers. Branch: warm contacts for mapping a problem, for an existing tool with no pitch, or when money changes hands; strangers to prove demand.

## Mistakes to check for

- Only your forum's loudest users, or only one side of a two-sided process. Binti spoke to families, while agencies held control.
- One campus called "saturated".
- Asking "do you like it?" or polling for the roadmap.
- Discarding a complaint because nobody asked for a fix: people assume some things are unfixable.

## Examples, not benchmarks

Mercury held about 90 conversations, some of the best four introductions deep. A Hotwire product manager gave Sprig over an hour a week for three months. WorkOS found that software founders hated the topic while IT admins felt it most.

## International founders

Fluent English speakers are not representative of other countries: use native-language research and state the limit. Korean professionals avoided streaming to protect strategy, which no US user would mention. Groww (India) used a WhatsApp group per new user, Quora and cinema crowds.

## Output

Decision memo | method and what it cannot tell | grid with counts and routes | per-audience goal | recruiting message drafts | weighting and stopping rules.

## Stop and limits

Drafts only; contact no one. Identify yourself truthfully when recruiting. Tracing emails and recording calls fall under privacy law: check locally; not reviewed by a lawyer.

## Sources

- [Talking to Users (Emmett Shear, Twitch)](https://www.ycombinator.com/library/JQ-how-to-start-a-startup-talking-to-users): grid, weighting, native language
- [Is Your Startup Idea Any Good? (First Round, several founders)](https://review.firstround.com/unconventional-tactics-for-validating-your-startup-idea/): audiences, strangers, chains
- [Market Research Capabilities and Limitations (Marty Cagan, 2006)](https://www.svpg.com/market-research-capabilities-and-limitations/): method map and limits
- [Dot Plots (David Lieb, YC)](https://www.ycombinator.com/library/Sn-dot-plots-how-to-actually-see-what-your-users-are-doing): individual usage patterns
- [How and Why to Start a Startup (Sam Altman, Dustin Moskovitz)](https://www.ycombinator.com/library/7e-how-and-why-to-start-a-startup): charging known people
- [Binti's Path to PMF (Felicia Curcuru, CEO)](https://review.firstround.com/bintis-path-to-product-market-fit---8212--lessons-in-immersive-user-research/): wrong side
- [Labelbox's Path to PMF (Manu Sharma, CEO)](https://review.firstround.com/labelboxs-path-to-pmf-founders-need-to-be-contrarian-and-right-heres-how/), [Sierra's Design Partner Strategy (Logan Randolph)](https://review.firstround.com/sierra-design-partnership/): warm versus strangers
- [Groww (Lalit Keshre, CEO)](https://www.ycombinator.com/library/bb-groww-if-your-customers-don-t-love-it-or-hate-it-you-ve-already-lost): India routes
