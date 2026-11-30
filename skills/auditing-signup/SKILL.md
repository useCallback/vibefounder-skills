---
name: auditing-signup
description: Audits signup and sign-in, with field keep or defer choices, login methods, step conversion by segment and account-linking cases. Use when a founder asks "why do 45% abandon signup?", "which login methods should we support?" or "review our auth flow". Not for activation after signup, see designing-onboarding, or for security certification.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Auditing signup

Prevents tuning a form when the real issue is the wrong funnel, and prevents people locking themselves out with duplicate accounts.

## Light path

Ask for the fields and login options. Return keep, defer or remove for each field and two test cases.

## Ask

- Started and completed counts, by channel, device and browser if available.
- Fields, login methods, session length, sales-approved or self-serve.
- Who is the customer, and which accounts do they have?

## Procedure

1. Decide where signup belongs. Sales-approved products may not need self-serve.
2. Look at 5-10 industry peers for the common pattern.
3. Field table: keep if the product or contact needs it now; defer to moment of use; loosen; remove.
4. Offer Google plus at least one alternative.
5. Compute completion with [references/calculation.md](references/calculation.md) (columns `segment,started,completed`). It flags completion below 70%.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
6. If regularly below 70%, watch 5-10 people or recordings (with consent).
7. Optimise sign-in for speed alone.
8. Test paths: password then social, social then email, forgotten password. No duplicates, no dead ends.
9. Set session length by security risk.
10. Change one thing, remeasure.

## Decision rules

- Above 70% completion is no alarm, but traffic mix moves it (Clerk).
- Clerk data (vendor, verify): Google chosen by over 65%, converts 2.3x faster than email and password; other social such as Facebook under 5%; over 30% changed method. Speed order: social, SAML (company login), password, email code, SMS code, magic link.
- Session length: the Clerk guide notes Facebook keeps sessions while most banks end after 10 idle minutes. Choose by harm, not comfort.
- **Friction: cut or keep?** Cutting steps is not always right. Keep questions that filter bad customers or drive a recommendation (Amol). Split five or six fields over two screens and test at volume. Reuse the answers later.
- Follow familiar signup patterns; save originality for the product.

## Mistakes to check for

- Google-only. Linear's Google login blocked non-Workspace prospects.
- Asking birthday before the feature that needs it.
- Comparing two segments with tiny counts; the calculation warns under 30 started (house rule).
- Tuning signup when the promise is wrong; see `diagnosing-weak-launches`.

## Output

1. Placement decision: self-serve or approved.
2. Field table: field | keep, defer, loosen, remove | reason.
3. Conversion table with counts, rates and flags.
4. Login method list and account-linking test cases with expected results.
5. One change, metric, date.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Not a security review. For health, banking or minors' data, stop and refer to a qualified reviewer (not reviewed by a lawyer or CPA). Do not change live authentication.

## Sources

- [Clerk with Stripe Atlas (vendor)](https://stripe.com/guides/atlas/optimize-your-customer-sign-up-and-sign-in-experience): numbers and checklist (vendor-sourced, promotional).
- [Karri Saarinen, Linear (First Round)](https://review.firstround.com/linears-path-to-product-market-fit/): Google-only blocker.
- [Amol, Head of Growth, Anthropic](https://www.youtube.com/watch?v=k-H4nsOTuxU): useful questions and split screens.
