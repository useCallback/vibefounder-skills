---
name: reviewing-landing-pages
description: Reviews a homepage and returns ranked fixes, a headline-only read, contrast and call-to-action checks, and a new hero. Use when a founder says "tear down our homepage", "why don't people click?", "rewrite our hero" or "is this page readable on a phone?". Not for converting an investor deck, see translating-deck-to-website, or fixing the launch funnel, see diagnosing-weak-launches.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Reviewing landing pages

Prevents polishing decoration while visitors still cannot say what the product is.

## Light path

Read only the first screen. Answer: what is it, who is it for, why care? Give three fixes.

## Ask

- URL text, HTML file or screenshots. Who visits, from where, what promise did they see?
- Company stage and the one wanted action. What happens after the click?
- Proof the founder may use.

## Procedure

1. Write the visitor, arrival promise and wanted action in one line each.
2. First-screen test: within 20 seconds, what, for whom, why care.
3. Use [references/calculation.md](references/calculation.md) to list headings in order, count calls to action, find repeated ones and check colour pairs.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Read only headings and bold text. Do they tell the story, or do they highlight the negatives?
5. Replace generic terms with user words.
6. For each element, ask what it adds. Cut repeated trust lines, looping motion, scroll tricks and glow.
7. Product shots: readable, right persona, video thumbnail clear without a click.
8. Call-to-action order, and the steps before and after the click.
9. Trust: honest claims, logos with permission, consistent capitals, contrast.
10. Shrink to phone width.
11. Watch a few target users think aloud, then reorder the fixes. Their evidence outranks this review.

## Decision rules

- Contrast below 4.5:1 for normal text or 3:1 for large text fails the WCAG AA accessibility threshold; the calculation applies these.
- Early sites should be specific and filter people out; keep the ambitious description for investors (Saarinen).
- Homepage is a front page; put depth on use-case, segment or security pages. Enterprise demand rarely comes from button changes.
- Nothing to buy yet: collect emails.
- **Screenshot or mystery?** Linear faded its screenshot while it had only a waitlist; Dill wants useful product shots. Condition: can people try it now?
- **Hero button?** YC removed its own because inspiration was the goal; most software reviewers want a clear action. Condition: is there one action to take?
- **Features or people?** Feature-led for technical buyers; people and proof for non-technical.
- **Fun tone** works until it hurts reading.

## Mistakes to check for

- Looking mature too early, which sets false expectations.
- Open-ended demo prompt that visitors cannot use.
- Floating widget that looks like a cookie banner.
- Superlatives that are not true. Low-contrast yellow buttons.
- Crowding the hero because buyers fear missing features (Dropback's coaches did assume unseen meant unsupported; check your own users).

## Output

1. Top five fixes: problem | evidence | change | effort.
2. Headline-only read, then proposed headline sequence.
3. New hero: line, sub-line, action; `[proof needed]` where facts are missing.
4. Checklist results: headings, calls to action, contrast.
5. Phone and trust checklist; questions for user watching.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Draft only; do not edit the live site. The checklist sees static HTML, not styles or code, so it misses text drawn by JavaScript. Accessibility beyond contrast needs a proper audit.

## Sources

- [Karri Saarinen, Linear brand design (YC)](https://www.ycombinator.com/library/Mk-brand-design-tips-from-linear-founder-karri-saarinen): stage and brand. [Katie Dill, Stripe (YC)](https://www.ycombinator.com/library/Lf-stripe-head-of-design-katie-dill-reviews-startup-websites): details and journey. [Epstein and Bouffard, YC redesign](https://www.ycombinator.com/library/bx-how-we-redesigned-our-website): redesign process.
- Contrast thresholds: [WCAG 2.2, contrast minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
