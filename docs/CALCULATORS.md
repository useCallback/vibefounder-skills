# Optional calculators

You do not need these. Every skill works without them.

`calculators/` holds 83 small Python scripts that do the same math as the written steps. They are for people who want to check a result with tested code. They use Python 3.10+, the standard library, and no network. Skills never install them.

Read a script before you run it:

```bash
python calculators/modeling-runway/scripts/runway.py input.json
```

The input format is at the top of each file. Tests: `python -m unittest discover -s tests`.
