#!/usr/bin/env python3
"""Install VibeFounder into an AI agent. Python 3.10+, no dependencies, no network.

  python install.py --list
  python install.py --agent claude                         # all skills
  python install.py --agent hermes --pack fundraising      # one pack (repeatable)
  python install.py --agent openclaw --skill modeling-dilution
  python install.py --dir ./my-project/.claude/skills --pack sales
  python install.py --agent claude --uninstall

Existing folders are never overwritten unless you pass --force.
"""
import argparse
import json
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent
HOME = pathlib.Path.home()
AGENTS = {
    "claude": HOME / ".claude/skills",
    "codex": HOME / ".agents/skills",
    "hermes": HOME / ".hermes/skills",
    "openclaw": HOME / ".openclaw/skills",
    "cursor": HOME / ".cursor/skills",
    "gemini": HOME / ".gemini/skills",
    "opencode": HOME / ".config/opencode/skills",
}
MARK = ".vibefounder"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--agent", choices=sorted(AGENTS))
    ap.add_argument("--dir", help="any skills folder")
    ap.add_argument("--pack", action="append", default=[])
    ap.add_argument("--skill", action="append", default=[])
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--uninstall", action="store_true")
    ap.add_argument("--force", action="store_true", help="replace folders with the same name")
    a = ap.parse_args()
    packs = json.loads((ROOT / "packs.json").read_text(encoding="utf-8"))
    if a.list:
        for p, info in packs.items():
            print(f"\n{p}: {info['description']}")
            for s in info["skills"]:
                print("  ", s)
        return
    if bool(a.agent) == bool(a.dir):
        sys.exit("Choose exactly one of --agent or --dir (or use --list).")
    bad = [p for p in a.pack if p not in packs]
    everything = [s for i in packs.values() for s in i["skills"]]
    bad += [s for s in a.skill if s not in everything]
    if bad:
        sys.exit("Unknown pack or skill: " + ", ".join(bad) + "\nRun with --list to see names.")
    wanted = sorted({s for p in a.pack for s in packs[p]["skills"]} | set(a.skill)) or everything
    target = pathlib.Path(a.dir).expanduser() if a.dir else AGENTS[a.agent]
    done, skipped = 0, []
    if not a.uninstall:
        target.mkdir(parents=True, exist_ok=True)
    for s in wanted:
        dst = target / s
        ours = (dst / MARK).exists()
        if a.uninstall:
            if ours and not dst.is_symlink():
                shutil.rmtree(dst)
                done += 1
            continue
        if dst.is_symlink() or (dst.exists() and not ours and not a.force):
            skipped.append(s)
            continue
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(ROOT / "skills" / s, dst, ignore=shutil.ignore_patterns("__pycache__"))
        (dst / MARK).write_text("installed by vibefounder\n", encoding="utf-8")
        done += 1
    print(f"{'Removed' if a.uninstall else 'Installed'} {done} skills {'from' if a.uninstall else 'in'} {target}")
    if skipped:
        print("Skipped, a different folder with this name exists (use --force to replace):", ", ".join(skipped))
    if not a.uninstall:
        print("Restart your agent or start a new session to load them.")


if __name__ == "__main__":
    main()
