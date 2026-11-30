#!/usr/bin/env python3
"""Pass rate per version, split and step, with regressions between two versions. Standard library only.

Usage: python eval_report.py results.csv [--old v1 --new v2]
CSV columns: version,split,step,case,passed (passed: 1/0, true/false, yes/no, pass/fail).
"""
import argparse
import csv
import sys
from collections import defaultdict

YES, NO = {"1", "true", "yes", "pass"}, {"0", "false", "no", "fail"}
COLS = ("version", "split", "step", "case")


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        if not {*COLS, "passed"} <= set(r.fieldnames or []):
            raise ValueError("CSV needs columns version,split,step,case,passed")
        return list(r)


def parse(rows):
    out = {}
    for n, x in enumerate(rows, 2):
        v = (x["passed"] or "").strip().lower()
        if v not in YES | NO:
            raise ValueError(f"line {n}: passed must be 1/0, true/false, yes/no or pass/fail")
        key = tuple((x[c] or "").strip() for c in COLS)
        if not all(key):
            raise ValueError(f"line {n}: blank field")
        if key in out:
            raise ValueError(f"line {n}: duplicate result for {key}")
        out[key] = v in YES
    if not out:
        raise ValueError("no results")
    return out


def rates(res):
    g = defaultdict(list)
    for (ver, split, step, _), ok in res.items():
        g[(ver, split, step)].append(ok)
    return {k: (sum(v), len(v)) for k, v in sorted(g.items())}


def compare(res, old, new):
    pick = lambda name: {k[1:]: ok for k, ok in res.items() if k[0] == name}
    a, b = pick(old), pick(new)
    if not a or not b:
        raise ValueError("--old and --new must both appear in the version column")
    both = a.keys() & b.keys()
    return {"regressed": sorted(k for k in both if a[k] and not b[k]),
            "fixed": sorted(k for k in both if not a[k] and b[k]),
            "shared": len(both), "only_one_side": len(a.keys() ^ b.keys())}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv"); ap.add_argument("--old"); ap.add_argument("--new")
    n = ap.parse_args()
    try:
        if bool(n.old) != bool(n.new):
            raise ValueError("give both --old and --new")
        res = parse(read(n.csv))
        for (ver, split, step), (p, t) in rates(res).items():
            print(f"{ver} | {split} | {step}: {p}/{t} = {p / t:.1%}")
        if n.old:
            c = compare(res, n.old, n.new)
            print(f"Compared on {c['shared']} shared cases; {c['only_one_side']} results exist on one side only.")
            print("REGRESSED:", c["regressed"])
            print("Fixed:", c["fixed"])
    except (ValueError, OSError) as e:
        sys.exit(f"Input error: {e}")
