---
name: calculating-delaware-franchise-tax
description: Calculates Delaware corporate franchise tax under both methods and explains a surprisingly large bill. Use when a founder mentions a Delaware franchise tax notice, authorized or issued shares, assumed par value, the March 1 annual report, or a tax bill of tens of thousands of dollars for a small startup. Not for LLCs.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
  rules-checked-at: "2026-11-30"
---

# Calculating Delaware franchise tax

Delaware corporations may compute this tax two ways and pay the lower. State notices commonly show the Authorized Shares figure, so a small startup with 10 million authorized shares can see about $85,000 when the other method gives $400.

**Authorized** shares are the number the charter allows. **Issued** shares are the number people own. Founders new to the US often treat them as the same.

## Light path

If asked only why the bill is so high, explain the two methods and ask for inputs. Give no number until you have them.

## Inputs

For each share class: authorized shares and par value. Then total issued shares, including treasury shares; total gross assets, as on Form 1120 Schedule L for the fiscal year ending in the report year; the report year. Do not guess and do not request personal ID numbers.

## Procedure

1. Confirm it is a Delaware **stock corporation**. LLCs pay a flat $300 due June 1 and file no annual report: stop.
2. Ask whether shares or par value were amended during the year and whether the state calls it a Large Corporate Filer. If yes, stop; proration or a different amount applies.
3. List the inputs: authorized shares and par of each class, issued shares, gross assets.
4. Work both methods with `references/calculation.md`; show each step.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. If `rules_stale` applies (today is after 2027-06-30), say so before giving any figure.
6. Have the founder confirm on Delaware's calculator before paying.

Short rule summary: `references/rules.md`. Label the result unverified until step 6 is done.

## Output

- Both results, the lower one, and the $50 report fee.
- One sentence on why they differ.
- Due **March 1** for the prior calendar year. Late: $200 plus 1.5% per month.
- If the tax is $5,000 or more, estimated payments may apply: 40% by June 1, 20% by September 1, 20% by December 1, the rest by March 1.
- Filing is online and asks for the nature of the business. Transactions over $5,000 must use ACH debit (a US bank transfer), which can be a problem without a US account: raise it early.
- Assumptions, rule check date, and "not reviewed by a lawyer or CPA".

Notices go to the registered agent, usually in December, so a founder abroad may never see one: check that the agent has a working email. Official-looking private letters are a known scam; see `checking-official-letters`.

## Stop and refer

Short first year, mid-year share change, foreign corporation, missed filing, disputed share count, mixed par and no-par stock.

## Mistakes to check

- Using issued shares where authorized shares are needed.
- Using the bank balance instead of total assets on Schedule L.
- Typing non-English characters in the online report; the state warns they may make the record inaccurate.
- Believing zero revenue means no tax. The minimum still applies.

## Sources

[Calculation](https://corp.delaware.gov/frtaxcalc/) · [Dates and fees](https://corp.delaware.gov/paytaxes/)
