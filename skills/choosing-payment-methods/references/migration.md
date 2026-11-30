# Processor migration runbook

Source: [Five steps to data migration](https://stripe.com/guides/five-steps-to-accelerate-your-data-migration-to-stripe), Stripe (vendor, about moving to Stripe). Verify with both processors. Items marked house rule are ours.

## Ask

Number of saved cards and subscriptions, countries, debit mandates, current contract and notice period, how ids are stored, who can approve a cutover.

## Steps

1. Build the new integration. Send new customers there first.
2. Request an encrypted transfer from processor to processor. Card data must never pass through your own systems or email.
3. Review data issues and the import summary. Sample 50 records by hand (house rule).
4. Capture gap: cards updated between export and import must be saved in the new system too.
5. Remap customer and card ids. Keep the old id on the record.
6. Move subscriptions in cohorts, smallest first. Create the new one with the correct next billing date, then cancel the old one. Never let both be active on a billing date.
7. Compare approval rates and decline codes per cohort with the old processor.
8. Send clean traffic for about 30 days. A normal dip can occur at ramp.
9. Keep the old account open for refunds and disputes until those windows close (house rule).

## Checkpoints

| Before | Must be true |
|---|---|
| Import | Transfer terms agreed in writing; complete cardholder data |
| First cohort | Double-billing check passes on test subscriptions |
| Next cohort | Approval rate within the agreed range; no duplicate charges |
| Close old | Open disputes zero or owned; exports stored |

Label later renewals as off-session (customer not present).

## Numbers

Stripe quotes about 10 business days from valid data (verify). Sonar moved 360,900+ subscriptions in under eight weeks; FreshBooks used cohorts (vendor cases). Bank-debit mandates (BECS, SEPA, Bacs, PADs) have their own transfer rules.

Approval change by cohort = approved ÷ attempted after − approved ÷ attempted before, same country and card mix.

## Failures to watch

Double billing; lost card updates; mandates that cannot move; receipts with a new company name that customers do not recognise and dispute. Draft the customer notice; do not send it.

Not reviewed by a lawyer. Contract exit and card-data security obligations need the providers' written answers.
