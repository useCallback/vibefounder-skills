#!/usr/bin/env python3
"""Extract headings, emphasis and calls to action from static HTML; check colour contrast. Standard library only.

Usage: python page_check.py page.html [--contrast "#777777,#ffffff"]...
       python page_check.py --contrast "#777777,#ffffff"
"""
import argparse
import re
import sys
from collections import Counter
from html.parser import HTMLParser

CTA = re.compile(r"\b(get started|start|sign ?up|try|buy|book|demo|join|subscribe|download|contact|request|waitlist)\b", re.I)
HEADS = {"h1", "h2", "h3", "h4", "h5", "h6"}
TRACK = HEADS | {"a", "button", "b", "strong"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.headings, self.bold, self.actions, self.skip = [], [], [], [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        if tag in TRACK:
            self.stack.append([tag, ""])
        if tag == "input":
            a = dict(attrs)
            if (a.get("type") or "").lower() == "submit":
                self.actions.append(a.get("value") or "Submit")

    def handle_data(self, data):
        if not self.skip:
            for s in self.stack:
                s[1] += data + " "

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)
        idx = next((i for i in range(len(self.stack) - 1, -1, -1) if self.stack[i][0] == tag), None)
        if idx is None:
            return
        text = " ".join(self.stack.pop(idx)[1].split())
        if not text:
            return
        if tag in HEADS:
            self.headings.append((tag, text))
        elif tag in ("b", "strong"):
            self.bold.append(text)
        elif tag == "button" or CTA.search(text) and len(text.split()) <= 6:
            self.actions.append(text)


def check(html):
    p = Page()
    p.feed(html)
    counts = Counter(a.lower() for a in p.actions)
    return {"headings": p.headings, "h1_count": sum(t == "h1" for t, _ in p.headings), "bold": p.bold,
            "actions": dict(counts), "repeated": sorted(a for a, c in counts.items() if c > 2)}


def _lum(hexcode):
    h = hexcode.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"bad colour {hexcode!r}; use #rrggbb")
    ch = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in ch)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg, bg):
    a, b = sorted((_lum(fg), _lum(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html", nargs="?"); ap.add_argument("--contrast", action="append", default=[])
    n = ap.parse_args()
    if not n.html and not n.contrast:
        ap.error("give an HTML file, --contrast, or both")
    try:
        if n.html:
            with open(n.html, encoding="utf-8", errors="replace") as f:
                r = check(f.read())
            print("HEADINGS IN ORDER"); [print(f"  {t}: {x}") for t, x in r["headings"]]
            print(f"h1 count: {r['h1_count']}")
            print("BOLD:", r["bold"])
            print("CALLS TO ACTION (text: count):", r["actions"])
            print("Used more than twice:", r["repeated"])
            print("Static HTML only: text drawn by JavaScript is not seen.")
        for pair in n.contrast:
            parts = pair.split(",")
            if len(parts) != 2:
                raise ValueError("--contrast needs text,background")
            c = contrast(*parts)
            print(f"{pair}: {c:.2f}:1 normal text {'pass' if c >= 4.5 else 'FAIL'}, large text {'pass' if c >= 3 else 'FAIL'} (WCAG AA)")
    except (ValueError, OSError) as e:
        sys.exit(f"Input error: {e}")
