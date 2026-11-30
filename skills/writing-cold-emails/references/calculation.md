# Cold email check by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".
Work through the list in order and write the count you found. The check does not judge truth, research quality or law.

## Split the draft
1. First line starting with "Subject:" (any capitals) is the subject; it is removed from the body. Otherwise there is no subject.
2. The first line that contains only `--` starts the footer (signature, address, opt-out). Body = everything before it.
3. Empty body: stop, nothing to check.
4. Links = text starting with http://, https:// or www. up to the next space. For counting, replace each link with the one word LINK.
5. Paragraphs are separated by blank lines. If there are 2 or more and the first ends with a comma and has 4 words or fewer, it is a greeting. It counts as words but not as a sentence, question or opening.

## Count
- Words: pieces separated by spaces or line breaks in the body, greeting included, footer and subject excluded. A number is a word.
- Sentences: split each non-greeting paragraph after . ! or ? followed by a space or line break. Count pieces that contain a letter or digit. A paragraph with no end mark is one sentence.
- Questions: number of ? marks outside the greeting and outside links.
- Links in the body.
Limits: 75 words and 8 sentences unless the founder sets others (whole numbers, 1 or more). Exactly at the limit passes.

## Report as issues
- [ ] No subject line.
- [ ] Subject starts with Re:, Fw: or Fwd: (any capitals): misleading on a first message.
- [ ] Words above the limit. Sentences above the limit.
- [ ] More than 1 question: keep one ask. No question: check that there is one clear ask.
- [ ] More than 1 link: keep at most one.
- [ ] HTML in the body: a < directly followed by a letter or /, then a > later. Use plain text.
- [ ] Unfilled placeholder in subject or body: {text} or {{text}}, [letters, spaces or underscores], <<text>>.
- [ ] First word after the greeting is the capital letter I, including I'm and I've: open with the reader.
- [ ] Stock phrase in the body, any capitals, also inside longer words: synergy, leverage, cutting-edge, best-in-class, revolutionary, game-changing, seamless, world-class, next-generation, hope this email finds you, touch base, circle back.
- [ ] Pressure phrase in the body (only if true, usually cut): act now, last chance, expires today, limited time, only a few spots.
- [ ] No way to opt out: body and footer contain none of unsubscribe, opt out, opt-out, not hear from, stop emailing.
- [ ] No digit in the footer: no postal address found below `--`. Check the law that applies.

Nothing found: "no rule broken (this does not check truth, research quality or law)".

## Worked example, clean
    Subject: Ana, night dispatch

    Hi Ana,

    Your team runs 40 trucks overnight. We cut check calls for two fleets like yours. Open to 15 minutes on Tuesday?

    --
    Mina, founder, 1 Example Street
    Reply stop to opt out.
- Words 2 + 6 + 9 + 6 = 23. Sentences 3. Questions 1. Links 0. "opt out" found; footer has a digit. No issues.

## Worked example, bad
Subject "Re: our call"; body `I love {{company}}. Free? Tuesday? https://a.com https://b.com <b>x</b>`; no footer.
- Words: I, love, {{company}}., Free?, Tuesday?, LINK, LINK, <b>x</b> = 8. Sentences 4. Questions 2. Links 2.
- Issues: Re/Fwd subject; 2 questions; 2 links; HTML; placeholder; opens with "I"; no opt-out; no postal address.
Length edge: 75 words passes, 76 does not.

## Self-check
- Count words twice, once per sentence and once in total; the totals must agree.
- Point to the exact text for every issue. Search the draft for each listed phrase, do not skim.
