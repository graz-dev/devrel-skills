#!/usr/bin/env python3
"""List accepted sessions from a Linux Foundation schedule page (KubeCon etc.).

Usage: lf_schedule.py <url | saved.html> [--match a,b] [--track X] [--stats] [--titles]
The page embeds its Sessionize data as JSON. Standard library only.
"""
import argparse
import json
import re
import statistics
import sys
import urllib.request
from html import unescape
from pathlib import Path

NOT_TALKS = re.compile(r"Project|Contribfest|Keynote|Breaks|Registration|Showcase|Co-located|"
                       r"Maintainer|Theater|Experiences|Inclusion|Poster|Tutorial|Sponsor|Lightning Talks$")
SIGNALS = {
    "contains a number": lambda t: bool(re.search(r"\b\d", re.sub(r"\bv?\d+\.\d+\S*|\b20\d\d\b", "", t))),
    "states a takeaway": lambda t: bool(re.search(
        r"attendees|you(?:'|’)?ll (leave|learn|walk)|you will (leave|learn|walk)|"
        r"(leave|walk away|walk out) with|takeaway", t, re.I)),
    "failure, limits, trade-offs": lambda t: bool(re.search(
        r"\bfail|broke|mistake|wrong|lesson|trade-?off|outage|incident|surpris|limits", t, re.I)),
    "mentions a demo": lambda t: bool(re.search(r"\bdemo(s|nstrat\w*)?\b", t, re.I)),
    "first person": lambda t: bool(re.search(r"\b(we|our|I|my|I'll|we'll)\b", t)),
}


def text(h):
    h = re.sub(r"</p>|<br\s*/?>", "\n", h or "")
    return re.sub(r"[ \t]+", " ", unescape(re.sub(r"<[^>]+>", "", h))).strip()


def load(src):
    if re.match(r"https?://", src):
        req = urllib.request.Request(src, headers={"User-Agent": "cfp-writer"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                page = r.read().decode("utf-8", "replace")
        except OSError as e:
            sys.exit(f"error: can't fetch the page ({e}). Open it in a browser tool instead.")
    else:
        page = Path(src).read_text(encoding="utf-8")
    for m in re.finditer(r"<script[^>]*application/json[^>]*>(.*?)</script>", page, re.S):
        try:
            data = json.loads(m[1])
        except ValueError:
            continue
        if isinstance(data, dict) and "sessions" in data.get("all", {}):
            return data["all"]
    sys.exit("error: no embedded session data. The programme may be published elsewhere.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("source")
    p.add_argument("--match", help="comma-separated terms, in title or abstract")
    p.add_argument("--track", help="keep tracks or co-located events containing this text")
    p.add_argument("--stats", action="store_true", help="aggregate signals instead of listing")
    p.add_argument("--titles", action="store_true", help="omit abstracts")
    p.add_argument("--all-types", action="store_true", help="include keynotes, maintainer track, posters...")
    a = p.parse_args()
    d = load(a.source)
    cat = {i["id"]: (c["title"], i["name"]) for c in d["categories"] for i in c["items"]}
    rx = a.match and re.compile("|".join(rf"\b{re.escape(t.strip())}" for t in a.match.split(",") if t.strip()), re.I)
    out = []
    for s in d["sessions"]:
        cs = [cat[i] for i in s.get("categoryItems", []) if i in cat]
        track = next((n for c, n in cs if c == "All Sessions"), "")
        level = next((n for c, n in cs if "Level" in c), "")
        body = text(s.get("description"))
        if len(body) < 200 or not track or (not a.all_types and NOT_TALKS.search(track)):
            continue
        if a.track and a.track.lower() not in track.lower():
            continue
        if rx and not rx.search(s["title"] + " " + body):
            continue
        out.append((s["title"], track, level, len(s.get("speakers", [])),
                    any(n == "End User Talk" for _, n in cs), body))
    print(f"{len(out)} sessions")
    if a.stats and out:
        print(f"median words: {statistics.median(len(o[5].split()) for o in out):.0f}")
        print(f"median title words: {statistics.median(len(o[0].split()) for o in out):.0f}")
        for k, f in SIGNALS.items():
            print(f"{k}: {100 * sum(f(o[5]) for o in out) / len(out):.0f}%")
        print(f"two or more speakers: {100 * sum(o[3] > 1 for o in out) / len(out):.0f}%")
        print(f"end user talks: {100 * sum(o[4] for o in out) / len(out):.0f}%")
        return
    for t, tr, lv, n, eu, body in out:
        print(f"\n## {t}\n{tr} | {lv or 'no level'} | {n} speaker(s){' | end user' if eu else ''}")
        if not a.titles:
            print(body)


if __name__ == "__main__":
    main()
