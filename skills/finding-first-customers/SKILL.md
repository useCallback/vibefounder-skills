---
name: finding-first-customers
description: Builds a plan for customers 1 to 10 (where the buyer is reachable, channel by customer number, warm-intro notes) and the outreach volume needed, or judges whether results so far mean anything. Use when a founder says how do I get my first customers, how many emails for 5 customers, I sent 100 emails and got nothing, is outbound dead, or which funnel step is broken. Not for email wording (writing-cold-emails) or for finding a problem worth solving.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Finding first customers

Two errors this prevents: using email because it is comfortable when the buyer lives elsewhere, and declaring a channel dead from a sample too small to show anything.

## Light path

"How many must I send?" or "is this dead?": do the math in `references/calculation.md` only, label guessed rates, give the verdict and one next action.

## Ask

- Who the buyer is (role, kind of company) and the problem; what was already tried, with counts per stage.
- Goal: number of customers and date. Hours per week available. Country of the recipients.
- Who the founder already knows. Never invent leads, contacts, or conversion rates.

## Procedure

1. **Buyer habitat.** Fill in: normal day, how often they read email, phone use, events, online groups, newsletters, whom they ask for advice. Many blanks: stop and have the founder talk to buyers first (house rule: half or more blank).
2. **Filter for easy first buyers** (Stripe Atlas): has bought something similar, visible online, one decider with own budget, reachable by profession. Extra good sign: already a public reference for a similar young, non-competing company.
3. **Customers 1 to 3: network.** List first-degree contacts, then second-degree. For each, write a forwardable note: who you are, what problem, why this person might care.
4. **Customers 4 to 10: pick two unscalable channels** from visits, small industry events (`planning-event-sales`), dinners, public complaint threads (say who you are), free working sessions.
5. **Give before asking.** About 20 minutes of specific work for that person earns a 30-minute meeting better than a pitch (Kolysh).
6. **Compute volume** per channel with part 1 of `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
   Rates are stage to stage. Use the founder's own; otherwise write "placeholder" beside each.
7. **Judge results** after each batch with part 2 of the same file, from the counts per stage.
   If the rate you need is still below the upper bound, answer "too little data", not "broken".
8. Fix one stage, the earliest that is clearly bad, then send the next batch. Log every touch.
9. After 10 to 20 good customers, consider tools and sequences (Kolysh: 10 to 50).

Checkpoint before volume: can you name 20 real people, with a source for each name? If not, return to step 1.

## Decision rules

- **Placeholder rates, not benchmarks.** Epstein's illustration (50% open, 10% reply, 25% demo, 10% close) needs 800 sends per customer. Alstromer's uses 500 sends for about 2 customers; his stage numbers do not multiply exactly, so treat as rough. 100 sends at such rates is expected to produce nothing.
- **Plan for 3 expected customers, not 1** (house rule): at an expected 1, the chance of zero is about 37%.
- **Where the denominator differs.** Efti (cold, list in good shape): opens 20-30% minimum, 30-40% healthy, under 15% fix the subject first; replies 10-20% *of openers*; calls answered 15%, moved to a next step 15%. Gabrisko (Databricks): bulk 1-2%, customised 6-10% *of sends*. Do not mix them. Open tracking is unreliable now: verify.
- **Warm lists are another population.** A Techstars post reports 52% open and 21% reply on 87 investor contacts after a demo day; never compare that with cold buyers. Epstein says warm intros convert 2-3 times better. Zip avoided them on purpose, to test real demand.
- **Easy customers or real ones?** Alstromer: begin with the easiest, often startups. Koomen: that can mean choosing people who talk easily but do not need it. Charley Ma (First Round): an enterprise-only problem justifies enterprise first. Separator: does the problem, with budget, exist at the easy customer?
- **Follow-up.** YC: 3-4 times over two weeks. Efti: keep going once or twice a week until a real answer. A clear no or opt-out ends it in every case. See `closing-first-deals`.
- **Solo decision test** (price about $50 to $50,000, Stripe Atlas): ask directly whether they can decide alone. A hedge means not now.
- **Paid research.** Cost per customer = hourly payment / share of those interviews that become customers. One founder paid lawyers $100-200 an hour and about 30% accepted. Say openly that it may lead to a product pitch; some employers forbid payment.

## Mistakes to check for

- Buying lead lists before any conversation.
- Selling bottom-up a product that needs several teams to agree.
- Asking for "advice" when the aim is a sale. Use a research framing only if you would be glad to learn and not sell.
- Posting in a community without reading its rules or saying you are the founder.
- Opens inflated by trick subjects.

## International founders

Yubico's founder moved the family from Sweden to California to win five platform companies, beginning with Google: being near the first few buyers can matter more than scale. For remote sellers, check rules of the *recipient's* country.

## Output

1. Habitat profile with blanks marked. 2. Ranked channels for customers 1-3, 4-10. 3. List of named leads with source, or "to be found". 4. Forwardable intro notes. 5. Volume table with each rate marked own or placeholder. 6. Verdict: too little data, stage X weak, or continue. 7. Actions for this week.

## Stop

- Draft only. Never send, call, post or scrape behind a login.
- **Anti-spam and privacy law:** before any outbound email check CAN-SPAM (US), GDPR and ePrivacy (EU and UK, with national differences for business email), CASL (Canada) and others that apply: verify. Keep an opt-out list. Not reviewed by a lawyer.
- If 20 real conversations show no need, stop adding volume and revisit the problem (house rule).

## Sources

- [Max Kolysh, YC](https://www.ycombinator.com/library/SF-how-to-get-your-first-10-customers) - stages, unscalable channels, give first
- [Stripe Atlas: first 10 customers](https://stripe.com/guides/atlas/starting-sales) - buyer filter; [YC Founder FAQ: first customer](https://www.ycombinator.com/library/JE-founder-faq-how-did-you-get-your-first-customer) - first-customer cases
- [Gustaf Alstromer, YC](https://www.ycombinator.com/library/Ip-how-to-get-your-first-customers) - funnel illustration; [Aaron Epstein, YC](https://www.ycombinator.com/library/LZ-how-to-convert-customers-with-cold-emails) - 800-send illustration; [Rujul Zaparde, Zip](https://www.ycombinator.com/library/M1-building-a-2-billion-saas-company-lessons-from-a-two-time-founder) - avoiding warm intros
- [Steli Efti, Close CEO (Stripe Atlas)](https://stripe.com/guides/atlas/ama-steli-efti) - floors and persistence; [Ron Gabrisko, Databricks CRO (SaaStr)](https://www.saastr.com/top-10-learnings-from-databricks-cro-ron-gabrisko-on-scaling-sales-from-under-1m-to-a-200b-company/) - bulk versus customised; [Techstars, HubSpot and ChatGPT outreach (sponsor-flavoured)](https://www.techstars.com/blog/founder-advice/how-to-use-hubspot-chatgpt-to-automate-outreach) - warm list numbers
- [Pete Koomen, Optimizely](https://www.ycombinator.com/library/LF-enterprise-sales-for-founders) - easy-talker error; [a16z enterprise startup advice (Yubico, CrowdStrike, Ma, Parrish and others)](https://a16z.com/enterprise-startups-advice-on-hiring-firing-scaling-and-selling/) - Yubico; [Meka Asonye and others, First Round GTM lessons](https://review.firstround.com/this-gtm-leader-turned-investor-crowdsources-early-lessons-from-stripe-figma-and-more/) - enterprise first (Ma)
