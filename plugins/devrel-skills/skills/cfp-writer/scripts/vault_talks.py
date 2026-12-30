#!/usr/bin/env python3
"""Read talks, CFP submissions and outcomes from an Obsidian vault. Never writes.

Usage: vault_talks.py --vault PATH {stats,event,topic,talk,similar,open} [...]
Standard library only.
"""
import argparse
import collections
import datetime
import math
import os
import re
import signal
import sys
import unicodedata
from pathlib import Path

# Rejections are rarely communicated, so the vault never records them. Without an
# acceptance this close to the event (or after it), count the talk as not accepted.
DECIDED_DAYS = 30

STOP = set("""a an and are as at be but by for from has have how in into is it its of on or
that the their then there they this to was we what when which who why will with you your
our not can more most than them these those talk session""".split())


def norm(s):
    return unicodedata.normalize("NFC", str(s)).strip()


def scalar(v):
    v = v.strip()
    if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'":
        v = v[1:-1].replace('\\"', '"')
    return {"true": True, "false": False, "": None, "[]": []}.get(v, v)


def parse_note(path):
    """Frontmatter (scalars and flat lists, all this vault uses) and body."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n(.*))?$", text, re.S)
    if not m:
        return {}, text
    meta, key = {}, None
    for line in m[1].splitlines():
        item = re.match(r"\s*-\s+(.*)$", line)
        if item and key:
            if not isinstance(meta[key], list):
                meta[key] = []
            meta[key].append(scalar(item[1]))
            continue
        kv = re.match(r"([\w-]+):\s*(.*)$", line)
        if kv:
            key = kv[1]
            meta[key] = scalar(kv[2])
    return meta, m[2] or ""


def link(s):
    """'[[work/talks/x|label]]' -> 'x'"""
    return norm(re.sub(r"^\[\[|\]\]$", "", str(s)).split("|")[0].split("#")[0].split("/")[-1])


def aslist(v):
    return v if isinstance(v, list) else [v] if v else []


def section(body, name):
    m = re.search(rf"^## {name}[^\n]*\n(.*?)(?=^## |\Z)", body, re.S | re.M | re.I)
    return m[1].strip() if m else ""


class Vault:
    def __init__(self, root, today):
        root = Path(root).expanduser()
        cfp, talks = root / "work/cfp", root / "work/talks"
        if not cfp.is_dir() or not talks.is_dir():
            sys.exit(f"error: {root} has no work/cfp and work/talks folders")
        self.talks, self.events = {}, []
        self.cutoff = (datetime.date.fromisoformat(today)
                       + datetime.timedelta(days=DECIDED_DAYS)).isoformat()
        for p in sorted(talks.glob("*.md")):
            d, b = parse_note(p)
            self.talks[norm(p.stem)] = dict(
                title=norm(d.get("title") or p.stem), status=d.get("status") or "?",
                co=[norm(x) for x in aslist(d.get("co_speakers"))],
                abstract=section(b, "Abstract"), benefit=section(b, "Ecosystem benefit"))
        for p in sorted(cfp.glob("*/*.md")):
            d, _ = parse_note(p)
            acc = [link(x) for x in aslist(d.get("talks_accepted"))]
            app = [link(x) for x in aslist(d.get("talks_applied"))]
            self.events.append(dict(
                name=norm(d.get("name") or p.stem), stem=norm(p.stem),
                date=str(d.get("event_date") or ""), deadline=str(d.get("cfp_deadline") or ""),
                where=d.get("location") or "", url=d.get("cfp_url") or "",
                applied=d.get("applied") is True, accepted=d.get("accepted") is True,
                skipped=d.get("not_delivered") is True,
                app=app + [x for x in acc if x not in app], acc=acc))
        self.events.sort(key=lambda e: e["date"])

    def outcome(self, e, talk):
        if talk in e["acc"]:
            return "accepted" + (" (not delivered)" if e["skipped"] else "")
        return "open" if not e["date"] or e["date"] >= self.cutoff else "not accepted"

    def subs(self, talk=None):
        return [(e, t, self.outcome(e, t)) for e in self.events for t in e["app"]
                if talk in (None, t)]

    def title(self, t):
        return self.talks[t]["title"] if t in self.talks else f"{t} [no talk note]"


def tally(rows):
    c = collections.Counter(o.split(" (")[0] for *_, o in rows)
    s = f"{c['accepted']} accepted / {c['accepted'] + c['not accepted']} decided"
    return s + (f", {c['open']} open" if c["open"] else "")


def words(s):
    return [w for w in re.findall(r"[a-z][a-z0-9+-]{2,}", s.lower()) if w not in STOP]


def terms_re(q):
    ts = [t.strip() for t in q.split(",") if t.strip()]
    if not ts:
        sys.exit("error: give at least one term")
    return re.compile("|".join(rf"\b{re.escape(t)}" for t in ts), re.I)


def cmd_stats(v, a):
    rows = [r for r in v.subs() if not a.year or r[0]["date"].startswith(a.year)]
    print(f"Submissions: {tally(rows)}")
    years = collections.defaultdict(list)
    per = collections.defaultdict(list)
    for r in rows:
        years[r[0]["date"][:4] or "?"].append(r)
        per[r[1]].append(r)
    for y in sorted(years):
        print(f"  {y}: {tally(years[y])}")
    print("\nBy talk:")
    key = lambda kv: (-sum(o.startswith("accepted") for *_, o in kv[1]), -len(kv[1]))
    for t, rs in sorted(per.items(), key=key):
        print(f"  {tally(rs)} | {v.title(t)}")
    empty = [e["name"] for e in v.events if e["applied"] and not e["app"]
             and (not a.year or e["date"].startswith(a.year))]
    if empty:
        print("\nApplied, but no talk linked (not counted): " + "; ".join(empty))


def cmd_event(v, a):
    q = words(a.query) or [a.query.lower()]
    q = [w for w in q if not w.isdigit()]
    hits = [e for e in v.events if all(w in f"{e['name']} {e['stem']}".lower() for w in q)]
    if not hits:
        print("No event matches. Try fewer words, or the organizer's name for it.")
    for e in hits:
        print(f"{e['name']} | {e['date']} | {e['where']} | deadline {e['deadline'] or '?'} | "
              f"{'applied' if e['applied'] else 'not applied'} | {e['url']}")
        for t in e["app"]:
            co = v.talks.get(t, {}).get("co")
            print(f"  - {v.outcome(e, t)}: {v.title(t)}" + (f" (with {', '.join(co)})" if co else ""))


def cmd_topic(v, a):
    rx = terms_re(a.query)
    found = [t for t, d in v.talks.items() if rx.search(d["title"] + " " + d["abstract"])]
    print(f"{len(found)} talks match")
    for t in found:
        d = v.talks[t]
        print(f"\n[{d['status']}] {d['title']}\n  {tally(v.subs(t))}")
        opening = re.split(r"(?<=[.!?])\s", " ".join(d["abstract"].split()))[0]
        if opening:
            print(f"  opens: {opening}")
        for e, _, o in v.subs(t):
            print(f"  - {o}: {e['name']} ({e['date']})")


def cmd_talk(v, a):
    hits = [t for t, d in v.talks.items() if a.query.lower() in (t + " " + d["title"]).lower()]
    if not hits:
        print("No talk matches.")
    for t in hits:
        d = v.talks[t]
        print(f"# {d['title']}\nstatus: {d['status']} | co-speakers: {', '.join(d['co']) or 'none'}")
        print(tally(v.subs(t)))
        for e, _, o in v.subs(t):
            print(f"  - {o}: {e['name']} ({e['date']})")
        print(f"\n## Abstract\n{d['abstract'] or '(none in the vault)'}")
        if d["benefit"]:
            print(f"\n## Ecosystem benefit\n{d['benefit']}")
        print()


def cmd_similar(v, a):
    raw = Path(a.query).read_text(encoding="utf-8")
    head = re.match(r"\s*# (.+)", raw)
    draft = (head[1] + " " if head else "") + (section(raw, "Abstract") or re.split(r"^## ", raw, flags=re.M)[0])
    docs = {t: collections.Counter(words(d["title"] + " " + d["abstract"]))
            for t, d in v.talks.items() if d["abstract"]}
    df = collections.Counter(w for c in docs.values() for w in c)
    vec = lambda c: {w: n * math.log((len(docs) + 1) / (df[w] + 1)) for w, n in c.items()}

    def cos(x, y):
        dot = sum(x[w] * y[w] for w in x.keys() & y.keys())
        size = math.sqrt(sum(i * i for i in x.values()) * sum(i * i for i in y.values()))
        return dot / size if size else 0.0

    dv = vec(collections.Counter(words(draft)))
    ranked = sorted(((cos(dv, vec(c)), t) for t, c in docs.items()), reverse=True)[:a.top]
    print("Closest talks by wording (read them before judging overlap):")
    for s, t in ranked:
        print(f"  {s:.2f} [{v.talks[t]['status']}] {v.title(t)}")
    n = sum(not d["abstract"] for d in v.talks.values())
    if n:
        print(f"{n} talks have no abstract in the vault and were not compared.")


def cmd_open(v, a):
    for e in v.events:
        rows = [t for t in e["app"] if v.outcome(e, t) == "open"]
        if rows:
            print(f"{e['name']} ({e['date']})")
            for t in rows:
                print(f"  - {v.title(t)}")


def main():
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # allow piping into head
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--vault", default=os.environ.get("CFP_WRITER_VAULT"))
    p.add_argument("--today", default=datetime.date.today().isoformat(), help=argparse.SUPPRESS)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("stats").add_argument("--year")
    for c in ("event", "topic", "talk", "similar"):
        s = sub.add_parser(c)
        s.add_argument("query")
        if c == "similar":
            s.add_argument("--top", type=int, default=5)
    sub.add_parser("open")
    a = p.parse_args()
    if not a.vault:
        sys.exit("error: pass --vault or set CFP_WRITER_VAULT")
    globals()["cmd_" + a.cmd](Vault(a.vault, a.today), a)


if __name__ == "__main__":
    main()
