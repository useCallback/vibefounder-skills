# Contributing

Most useful: corrections with a source, real results from using a skill, professional review, and non-US experience.

## Change a skill

1. Edit `skills/<name>/SKILL.md`. Keep it under about 150 lines, in plain English.
2. Keep: use/not-use description, light path, inputs, procedure, decision rules with conditions, mistakes, output, stop rules, sources.
3. Write in your own words. Attribute opinions and company numbers. Show disagreements.
4. Write calculations as steps in `references/calculation.md`, with a worked example. No code files inside `skills/`.
5. New skills: add the name to `packs.json` and `.claude-plugin/marketplace.json`.
6. Run:

```bash
python scripts/validate.py
python -m unittest discover -s tests
```

## Rules

- Draft only: no sending, signing, paying, posting or filing.
- No deceptive, manipulative or discriminatory tactics.
- No network calls or secrets in scripts.
- Do not include private, paywalled or copied material.
- Lawyers and CPAs: say what you reviewed, jurisdiction and date, so the skill can show it.
