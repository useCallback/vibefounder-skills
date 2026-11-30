#!/usr/bin/env python3
"""Validate every skill against the Agent Skills format and this repo's rules. No dependencies."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main():
    problems, names = [], set()
    for p in sorted((ROOT / "skills").glob("*/SKILL.md")):
        s = p.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n(.*)", s, re.S)
        if not m:
            problems.append(f"{p}: missing frontmatter")
            continue
        fm, body = m.groups()
        name = (re.search(r"^name:\s*(\S+)", fm, re.M) or [0, ""])[1]
        d = re.search(r"^description:\s*(.+?)(?=^\S+:|\Z)", fm, re.M | re.S)
        desc = re.sub(r"\s+", " ", d.group(1)).strip(" >|\"'") if d else ""
        names.add(name)
        if name != p.parent.name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            problems.append(f"{p}: name must match folder, lowercase-hyphen, 64 max")
        if not 40 <= len(desc) <= 1024:
            problems.append(f"{p}: description must be 40-1024 characters")
        if body.count("\n") > 500:
            problems.append(f"{p}: body over 500 lines")
        for ref in set(re.findall(r"\b((?:scripts|references|assets)/[\w./-]+\.\w+)", body)):
            if not (p.parent / ref).exists():
                problems.append(f"{p}: missing {ref}")
    for f in (ROOT / "skills").rglob("*"):
        if f.is_file() and f.suffix != ".md":
            problems.append(f"{f}: only Markdown is allowed in skills (no code file)")
    packs = json.loads((ROOT / "packs.json").read_text(encoding="utf-8"))
    listed = [s for i in packs.values() for s in i["skills"]]
    if sorted(listed) != sorted(names):
        problems.append(f"packs.json differs from skills/: {sorted(set(listed) ^ names)}")
    print(f"{len(names)} skills, {len(problems)} problems")
    print("\n".join(problems))
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
