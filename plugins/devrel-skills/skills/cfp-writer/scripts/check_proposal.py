#!/usr/bin/env python3
"""Mechanical checks on a proposal draft. Signals to look at, not a score.

Usage: check_proposal.py draft.md [--max-chars N] [--max-words N] [--max-title-chars N]
The draft is Markdown: '# Title', then the abstract (optionally under '## Abstract').
Other '## ' sections are ignored. Standard library only.
"""
import argparse
import re
import sys
from pathlib import Path

CLICHES = ["in today's", "landscape", "unlock", "seamless", "game-chang", "journey", "deep dive",
           "delve", "leverage", "harness the", "ever-evolving", "cutting-edge", "revolutioni",
           "empower", "navigate the", "join us", "buckle up", "it's not just"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("draft")
    for n in ("--max-chars", "--max-words", "--max-title-chars"):
        p.add_argument(n, type=int)
    a = p.parse_args()
    raw = Path(a.draft).read_text(encoding="utf-8").strip()
    m = re.match(r"# (.+)\n", raw + "\n")
    title = m[1].strip() if m else ""
    rest = raw[m.end():] if m else raw
    s = re.search(r"^## Abstract[^\n]*\n(.*?)(?=^## |\Z)", rest, re.S | re.M | re.I)
    body = (s[1] if s else re.split(r"^## ", rest, maxsplit=1, flags=re.M)[0]).strip()
    if not body:
        sys.exit("error: no abstract found")
    fail, look = [], []
    n = len(body.split())
    print(f"Title: {len(title.split())} words, {len(title)} chars\nAbstract: {n} words, {len(body)} chars")
    for name, val, cap in (("abstract chars", len(body), a.max_chars), ("abstract words", n, a.max_words),
                           ("title chars", len(title), a.max_title_chars)):
        if cap and val > cap:
            fail.append(f"{name}: {val}, limit {cap}")
    if not title:
        fail.append("no '# Title' line")
    if "—" in title + body:
        fail.append("em dash")
    todo = re.findall(r"\[TODO[^\]]*\]", raw)
    if todo:
        fail.append("open items: " + "; ".join(todo))
    if ":" in title:
        look.append("colon in the title")
    hits = [c for c in CLICHES if c in (title + " " + body).lower().replace("’", "'")]
    if hits:
        look.append("stock phrases: " + ", ".join(hits))
    if not a.max_words and not a.max_chars and not 90 <= n <= 200:
        look.append("length is unusual for an abstract (most are 130-150 words)")
    if not re.search(r"attendees|you(?:'|’)?ll|you will|(leave|walk away) with|takeaway|"
                     r"\b(how to|open source|run (it|them)|reuse)\b", body, re.I):
        look.append("no visible takeaway")
    if not re.search(r"fail|broke|wrong|trade-?off|limit|cost|doesn(?:'|’)?t|miss|surpris|lesson", body, re.I):
        look.append("no failure, limit or trade-off mentioned")
    if re.search(r"in production", body, re.I):
        look.append("'in production': is that true, or part of an invented scenario?")
    nums = re.findall(r"\b\d[\d,.:]*\d\b%?|\b\d\b%?", body)
    if nums:
        look.append("numbers, check each is real or clearly scenery: " + ", ".join(nums))
    for label, items in (("FIX", fail), ("LOOK AT", look)):
        for i in items:
            print(f"{label}: {i}")
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
