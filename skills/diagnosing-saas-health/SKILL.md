---
name: diagnosing-saas-health
description: Scores a subscription software business against thresholds that fit its sales model (low-touch or high-touch) and returns a diagnosis with the next three fixes. Use when a founder asks "are our SaaS numbers any good", "is 6% monthly churn bad", "should the trial need a credit card", "is our churn fixable", or "what is our net revenue retention". Not for failed cards (recovering-failed-payments), AI margins (choosing-ai-pricing) or usage cohorts (diagnosing-retention).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Diagnosing SaaS health

A number that is fine for a $30 self-serve tool can be fatal for a $30,000 contract. Classify first, then judge.

## Light path

One number, one question: ask for price, how it is sold and the period (monthly or yearly). Find the row below, say where the number falls, name the source and that the benchmark is undated. Stop.

## Ask

- Price, yearly contract value (ACV), human effort per sale.
- Trial type: card or no card; starts and conversions by month.
- Customers and recurring revenue at period start; lost, reduced and expanded revenue during it.
- Failed-payment losses, separate from decisions to leave.
- Variable cost per customer at cash prices, not credits.
- Acquisition cost by segment.

## Procedure

1. Classify: low-touch (buys alone), high-touch (a person sells), or a mismatch of price and effort. For a mismatch use matching-price-to-sales-channel.
2. Compute, with period and denominator written beside each:
   - logo churn = customers lost ÷ customers at start;
   - gross revenue retention = (start − lost − reduced) ÷ start;
   - NDR, net dollar retention = (start − lost − reduced + expanded) ÷ start. Example: (100 − 20 + 30) ÷ 100 = 110%;
   - gross margin, trial conversion, payback (testing-growth-channels).
3. Show NDR and gross retention together. Good expansion can hide heavy loss.
4. Draw revenue by cohort as a layer cake. Do the layers flatten?
5. Compare with the table. Mark each: weak, baseline, strong, or not comparable.
6. Compute the plateau: new customers per period ÷ churn.
7. Split churn into chosen and failed payment.
8. Find the segment with higher conversion, lower churn and higher ACV. Draft a message change aimed at it.
9. Order fixes: retention before acquisition; losing money per customer before scale.

## Decision rules (Stripe Atlas and Tom Blomfield, YC; undated, verify)

| Metric | Weak | Normal | Strong |
|---|---|---|---|
| Trial, no card | far below 1% | about 1% | 2% or more |
| Trial, card required | far below 40% | 40% | 60% |
| Low-touch monthly churn | 7% concern, 10%+ existential | about 5% at start | 2% sticky |
| High-touch yearly churn | well above 10% | about 10% early | 7% |
| NDR, early B2B | below 100%, fix first | - | 125-150% |
| NDR, mature | below 100% | 110-120% | - |
| Gross margin, software | - | 80-90% aim | - |

- Low-touch prices: near $10 for consumers, $20-500 a month for business (ACV about $100-5,000). High-touch: small business ACV $6k-15k; enterprise six figures.
- **Card for trial?** Atlas finds that requiring it usually gives more paying customers until activation is good. Test on new visitors; judge paying customers after 60 days, not trials (house rule).
- **Raise price?** Atlas reports a 25% rise can cut churn about 20% because it changes who buys. Test on new customers.
- **LTV:CAC** (lifetime value to acquisition cost): Adam Guild (Owner) wants well above 3:1 for local small business. Hubert Palan (Productboard) also uses 3x. Early companies should rely on payback instead.
- **Does margin matter?** Atlas treats it as nearly ignorable in SaaS; YC calls it crucial for AI. Condition: material variable cost per use.

## Mistakes to check for

- Low-touch and high-touch run together too early; one usually starves.
- Visitor-to-trial rate read as quality. Better marketers bring more visitors and can convert lower.
- NDR quoted without gross retention.
- Model credits treated as free.
- Yearly and monthly churn compared directly. 5% a month is about 46% a year.
- Scaling first and fixing unit loss later. Monzo did this, then earned £30-40 per customer; Blomfield does not recommend it.
- Benchmarks used on 12 customers. Below about 30, list every loss with its reason (house rule).

## International

Cases come from the US and UK. Card failure rates and annual-plan habits differ by country; split by country before judging churn.

## Output

1. Sales model and why.
2. Scorecard: metric, value, period, denominator, benchmark and source, verdict.
3. Diagnosis in three sentences.
4. Next three fixes in order, each with the number that should move and by when.
5. Missing data.

## Stop

If two or more core inputs are missing, output the tracking list instead of a verdict (see defining-startup-metrics). No accounting or valuation opinion.

## Sources

- [SaaS business](https://stripe.com/guides/atlas/business-of-saas), Stripe Atlas: benchmarks, plateau.
- [Low-touch pricing](https://stripe.com/guides/atlas/saas-pricing), Stripe Atlas: card requirement.
- [Key metrics](https://www.ycombinator.com/library/KR-key-startup-metrics), Tom Blomfield, YC: NDR, margin.
- [Efficient growth](https://a16z.com/saas-businesses-weather-hard-times-by-focusing-on-efficient-growth/), Shen and Tan, a16z: gross against net retention.
- [Owner's pivots](https://review.firstround.com/owners-path-to-product-market-fit/), Adam Guild; [Productboard's path](https://review.firstround.com/productboards-path-to-product-market-fit/), Hubert Palan: LTV:CAC.
