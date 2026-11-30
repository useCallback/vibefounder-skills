# Calculation: page checklist and contrast

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

Page source (HTML), or page text with headings, bold text, buttons and links marked by the founder; and colour pairs as #rrggbb or #rgb (text, background). Colour names such as "red" are refused: ask for the code. Skip what is missing and say so. Text drawn by JavaScript is not in the source.

## Page checklist

Ignore text inside script and style blocks. Join spaces. Ignore empty items.

1. Headings: list h1 to h6 in page order, with all text inside them, including bold and links. Count the h1.
2. Bold: list text inside b and strong tags.
3. Calls to action: every button tag with text (any words); every submit input (its value, or "Submit" when it has none); every link with at most 6 words that contains one of, as whole words: *get started, start, signup, sign up, try, buy, book, demo, join, subscribe, download, contact, request, waitlist*. A button inside such a link counts twice.
4. Count equal calls to action, ignoring capitals.
5. Repeated = used more than twice (3 or more). List alphabetically.

Over about 30 elements, paste action texts into a spreadsheet: `=COUNTIF(A:A,A2)` (ignores capitals).

## Contrast

1. Expand #abc to #aabbcc. Split into red, green, blue; c = value 0-255 divided by 255 (hex pair: 16 x first digit + second; A-F = 10-15).
2. Linear value: c <= 0.04045: c / 12.92. Otherwise ((c + 0.055) / 1.055)^2.4.
3. Luminance L = 0.2126 R + 0.7152 G + 0.0722 B (linear values).
4. Ratio = (larger L + 0.05) / (smaller L + 0.05). Order of the colours does not matter. Show 2 decimals.
5. Judge the unrounded ratio. Normal text passes at 4.5 or more; large text at 3 or more (WCAG AA).

Linear values for repeated-digit pairs:

| 00 | 11 | 22 | 33 | 44 | 55 | 66 | 77 |
|---|---|---|---|---|---|---|---|
| 0.0000 | 0.0056 | 0.0160 | 0.0331 | 0.0578 | 0.0908 | 0.1329 | 0.1845 |

| 88 | 99 | AA | BB | CC | DD | EE | FF |
|---|---|---|---|---|---|---|---|
| 0.2462 | 0.3185 | 0.4020 | 0.4969 | 0.6038 | 0.7231 | 0.8550 | 1.0000 |

For other values, or a ratio within 0.05 of a threshold, use a spreadsheet. Column A as plain text, six digits without #:
- Red, B2 `=HEX2DEC(MID(A2,1,2))/255`; green, C2 with MID(A2,3,2); blue, D2 with MID(A2,5,2).
- Linear, E2 `=IF(B2<=0.04045,B2/12.92,((B2+0.055)/1.055)^2.4)`, filled to G2.
- L, H2 `=0.2126*E2+0.7152*F2+0.0722*G2`. Other colour in row 3. Ratio `=(MAX(H2:H3)+0.05)/(MIN(H2:H3)+0.05)`

## Worked examples

- #777777 on #ffffff: hex 77 = 119; c = 0.466667; (0.521667 / 1.055)^2.4 = 0.494471^2.4 = 0.184475. All three are equal, so L = 0.184475. White L = 1. Ratio 1.05 / 0.234475 = **4.48**: normal FAIL, large pass.
- #336699 on white: L = 0.2126 x 0.0331 + 0.7152 x 0.1329 + 0.0722 x 0.3185 = 0.0070 + 0.0950 + 0.0230 = 0.1251. Ratio 1.05 / 0.1751 = **6.00**: both pass.
- #767676 on white = 4.54, both pass. Black on white = 21.00.
- Page: h1 "Ship **fast**", h2 "Why", links "Sign up", "Sign Up", "sign up", "About", button "Go". Headings: h1 Ship fast; h2 Why. h1 count 1. Bold: fast. Actions: sign up 3, go 1 ("About" has no action word). Repeated: **sign up**.

## Self-check

- Every ratio lies in 1-21; swapping the colours gives the same ratio. L lies in 0-1.
- Grey colours: L equals the single linear value.
- Action counts add to the number of actions listed; recount from the bottom of the page.
