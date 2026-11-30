# Delaware franchise tax by hand

Rules checked 2026-11-30. `rules_stale` = today is after 2027-06-30; then say so before any figure and verify at the state's calculator, linked in SKILL.md.

## Inputs
- Each share class: authorized shares (whole, above zero) and par value per share. Par blank or 0 means no-par.
- Issued shares in total (including treasury shares) and total gross assets in USD (Schedule L). Issued above total authorized, or negative assets, is an error.

## Authorized Shares method
T = total authorized shares of all classes.
1. T ≤ 5,000: $175. 2. T from 5,001 to 10,000: $250.
3. Above 10,000: units = (T − 10,000) ÷ 10,000, **rounded up**. Tax = 250 + units × 85, at most $200,000.

## Assumed Par Value Capital method
Skip it (report only the first method) if any class is no-par, or if issued shares or gross assets are missing or issued is 0. Say why, and that only one method was compared.
1. Assumed par = gross assets ÷ issued shares, rounded half up to 6 decimals. Use this rounded figure.
2. For each class: authorized shares × the **larger** of its par and the assumed par. Add up = capital.
3. Units: capital ≥ 1,000,000 → capital ÷ 1,000,000 rounded **up**. Below that → capital ÷ 1,000,000, not rounded.
4. Tax = units × 400, to cents (half up), at least $400, at most $200,000.

## Result
- Lower tax = the smaller method (or the only one).
- Total with report = lower tax + 50.
- Estimated payments may apply if lower tax ≥ 5,000.

## Worked example 1: typical startup
10,000,000 authorized at 0.00001 par, 8,000,000 issued, gross assets 100,000.
- Authorized: (10,000,000 − 10,000) ÷ 10,000 = 999 units; 999 × 85 = 84,915; + 250 = **85,165**.
- Assumed par 100,000 ÷ 8,000,000 = 0.012500. Larger than 0.00001. Capital 10,000,000 × 0.0125 = 125,000. Units 0.125; × 400 = 50 → minimum **400**.
- Lower 400. With report 450. No estimated payments.

## Worked example 2: state example, two classes
1,000,000 at $1 par and 250,000 at $5 par; 485,000 issued; assets 1,000,000.
- Authorized: T 1,250,000; 1,240,000 ÷ 10,000 = 124; 124 × 85 = 10,540; + 250 = 10,790.
- Assumed par 1,000,000 ÷ 485,000 = 2.061856. Class 1: 1,000,000 × 2.061856 = 2,061,856. Class 2: larger is 5: 1,250,000. Capital 3,311,856.
- Round up to 4 units: 4 × 400 = 1,600. Lower 1,600; with report 1,650.

Boundaries: 5,000 → 175; 5,001 → 250; 10,000 → 250; 10,001 and 10,005 → 335; 100,000 → 1,015.

## Self-check
- Authorized method: (tax − 250) ÷ 85 is a whole number (unless capped).
- Assumed par × issued ≈ gross assets.
- Result is from 175 to 200,000, and the second method is never below 400.
- The founder confirms on Delaware's own calculator before paying. If it differs, the state's figure wins.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
