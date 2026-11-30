# Pitch length and wording check by hand

## Inputs
The pitch text (English), the time limit in seconds (above 0), and speaking speed in words per minute: default 130, allowed 60 to 220. An empty pitch is an error.

## Counting rules
- **Word:** a piece of text between spaces or line breaks that has at least one letter or digit. "end-to-end" and "don't" are one word. A lone "-" or "&" is not a word.
- **Sentence:** ends at . ! or ? followed by a space or line break. "3.5" does not end a sentence. Ignore pieces with no letter or digit.
- **Number:** a run starting with a digit and continuing through digits, commas and points. It counts only if the character just before it is not a letter, digit, underscore, point or comma. "$3,000", "10%", "3pm" and "-5" are one each; "$5k/10x" is two; "v2" is none.

## Steps
1. Number the words in rows of ten and write the total W. Count again from the end; both must match.
2. Estimated seconds = W ÷ wpm × 60. Show it rounded to a whole second, but compare the unrounded value.
3. Fits = estimated seconds ≤ limit.
4. Allowed words = limit × wpm ÷ 60, rounded **down**. Words to cut = W − allowed, never below 0.
5. Write the first sentence and its word count, and the word count of the longest sentence.
6. Count numbers.
7. Look for each word below, ignoring capitals. A match must stand alone: not joined to a letter, digit, underscore or hyphen on either side ("platforms" does not match "platform"; "solution," does). List each found word once.

**Jargon:** platform, leverage, synergy, revolutionary, revolutionize, disrupt, disruptive, ecosystem, paradigm, next-generation, cutting-edge, seamless, end-to-end, holistic, game-changing, world-class, ai-powered, best-in-class, turnkey, empower, unlock, solution.

**Hedges:** kind of, sort of, basically, i think, we think, we hope, maybe, hopefully, a bit, um, uh, you know.

Both are house lists. Flags are prompts to look, not verdicts.

## Long texts
Over about 300 words, let the founder read the count from a word processor. It may differ by a few words; say the count is approximate. In a spreadsheet with the text in A1: `=COUNTA(SPLIT(REGEXREPLACE(A1,"\s+"," ")," "))` (Google Sheets) counts pieces, so subtract lone symbols.

## Worked example
Text: "We fix bikes for schools. We basically have a platform with 12 schools and $3,000 monthly sales." Limit 30 seconds, 130 wpm.
- Words: 5 + 12 = 17. Sentences 5 and 12; first "We fix bikes for schools."; longest 12.
- 17 ÷ 130 × 60 = 7.846 → shown as 8 seconds. 7.846 ≤ 30: fits.
- Allowed 30 × 130 ÷ 60 = 65. To cut: 0.
- Numbers: 12 and $3,000 = 2. Jargon: platform. Hedges: basically.
- With a 5-second limit: 5 × 130 ÷ 60 = 10.83 → 10 allowed; cut 17 − 10 = 7; does not fit.

Second check: 260 words at 130 wpm = 120 seconds; a 60-second limit allows 130 words, so cut 130.

## Self-check
- Sentence word counts add up to W.
- Allowed words ÷ wpm × 60 is at or below the limit.
- "Fits" is yes whenever words to cut is 0, and no whenever it is 1 or more.
- The founder reads it aloud with a timer. The timer beats the estimate.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
