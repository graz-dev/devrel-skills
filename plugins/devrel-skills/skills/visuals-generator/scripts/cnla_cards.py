"""Cloud Native LA "Pods & Platform" social cards, from one JSON spec.

    python3 cnla_cards.py <spec.json> <out-dir> [--only event,square,speakers,logo]

Writes PNG + SVG for each card into <out-dir>:
  event-1200x627    LinkedIn / X link-style card: seal, title, date line, speakers
  event-1080x1080   square card: seal on top, title, date line, one column per speaker
  speaker-<slug>    one 1080x1080 card per speaker: big photo, name, role, event
  logo-360 / logo-1080   the seal on cream (360 is the series logo size; 1080 for print/slides)

Spec (see examples/cnla_gitops_in_2027.json):
{
  "series": "Pods & Platform",              # optional
  "title": "GitOps in 2027",
  "date": "2027-01-22",                     # ISO date, in "timezone"
  "time": "18:00",                          # 24h, in "timezone"
  "timezone": "Europe/Rome",                # IANA zone of the organiser
  "also_in": ["America/Los_Angeles"],       # extra zones on the date line (default: LA)
  "location": "Online",
  "speakers": [
    {"name": "Graziano Casto", "job_title": "Developer Advocate", "company": "Akuity",
     "photo": "photos/graziano.jpg", "focus": [0.5, 0.4]}      # photo/focus optional
  ]
}
Paths are relative to the spec. A speaker without "photo" gets an empty slot;
without job_title/company gets a visible [ROLE, COMPANY] placeholder: never
invent them. The weekday and the time-zone abbreviations (CET vs CEST, PST vs
PDT) are computed from the date, so they are always right.
"""
import json
import os
import re
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cnla_brand import *  # noqa: E402,F401,F403
import cnla_brand as B  # noqa: E402


# ------------------------------------------------------------------ data
def when(spec):
    tz = ZoneInfo(spec.get("timezone", "Europe/Rome"))
    dt = datetime.fromisoformat(f'{spec["date"]}T{spec.get("time", "18:00")}').replace(tzinfo=tz)

    def hm(d):
        return d.strftime("%I:%M %p").lstrip("0")

    date = dt.strftime("%a %d %b %Y").upper()
    times = [f"{hm(dt)} {dt.tzname()}"]
    for z in spec.get("also_in", ["America/Los_Angeles"]):
        o = dt.astimezone(ZoneInfo(z))
        t = f"{hm(o)} {o.tzname()}"
        if o.date() != dt.date():
            t += f" ({o.strftime('%a').upper()})"
        times.append(t)
    return date, " · ".join(times), dt


def role(sp):
    jt, co = sp.get("job_title", "").strip(), sp.get("company", "").strip()
    if jt and co:
        return f"{jt}, {co}"
    if jt or co:
        return jt or co
    print(f"[missing] role/company for {sp['name']}: placeholder used")
    return "[ROLE, COMPANY]"


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def names_text(speakers):
    n = [s["name"] for s in speakers]
    return n[0] if len(n) == 1 else ", ".join(n[:-1]) + " & " + n[-1]


# ------------------------------------------------------------------ helpers
def meta_line(c, x, y, items, size, anchor="start", fill=CN_CREAM):
    """Mono date line: items separated by red dots. y = baseline."""
    sp = size * 0.75
    dot = size * 0.22
    widths = [width(t, size, 500, "JetBrains Mono") for t in items]
    total = sum(widths) + (len(items) - 1) * (2 * sp + 2 * dot)
    xx = x - total / 2 if anchor == "middle" else x
    for i, (t, w) in enumerate(zip(items, widths)):
        mono(c, xx, y, t, size, fill)
        xx += w
        if i < len(items) - 1:
            c.add(f'<circle cx="{xx + sp + dot:.1f}" cy="{y - size * 0.33:.1f}" r="{dot:.1f}" fill="{CN_RED}"/>')
            xx += 2 * sp + 2 * dot
    return total


def big_text(c, x, y, lines, size, anchor="start", fill="#FFFFFF", lh=0.95):
    for i, l in enumerate(lines):
        c.add(f'<text x="{x:.1f}" y="{y + i * size * lh:.1f}" font-size="{size}" font-weight="800" '
              f'letter-spacing="{-0.035 * size:.2f}" fill="{fill}" text-anchor="{anchor}">{escape(l)}</text>')


def text(c, x, y, s, size, weight, fill, anchor="start"):
    c.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
          f'text-anchor="{anchor}">{escape(s)}</text>')


def check(label, bottom, limit):
    if bottom > limit:
        print(f"[overflow] {label}: content ends at {bottom:.0f}px, limit {limit}px: shorten the text")


# ------------------------------------------------------------------ cards
def event_wide(spec, base):
    W, H = 1200, 627
    c = Canvas(W, H)
    c.add(f'<rect width="{W}" height="{H}" fill="{CN_NAVY}"/>')
    bh = bands_bottom(c, W, H, (5, 6, 7, 8, 9), 3)
    seal(c, 64, (H - bh - 360) / 2, 360)
    X, MW = 488, W - 488 - 64
    date, times, _ = when(spec)
    sps = spec["speakers"]
    ts, tl = title_fit(spec["title"], MW, 86, 56, 2)
    av_r, step = 34, 52
    av_w = 2 * av_r + (len(sps) - 1) * step
    nl = wrap(names_text(sps), 20, MW - av_w - 20, 600)
    names_h = 16 + len(nl) * 26
    blk = 15 + 18 + len(tl) * ts * 0.95 + 22 + 17 + 40 + max(2 * av_r, names_h)
    y = (H - bh - blk) / 2
    mono(c, X, y + 11, spec.get("series", SERIES).upper(), 15, CN_GOLD, spacing=3)
    y += 15 + 18
    big_text(c, X, y + ts * 0.76, tl, ts)
    y += len(tl) * ts * 0.95 + 22
    meta_line(c, X, y + 13, [date, times, spec.get("location", "Online").upper()], 17)
    y += 17 + 40
    cy = y + max(2 * av_r, names_h) / 2
    for i, sp in enumerate(sps):
        cx = X + av_r + i * step
        c.add(f'<circle cx="{cx}" cy="{cy:.1f}" r="{av_r + 3}" fill="{CN_NAVY}"/>')
        photo(c, sp.get("photo"), cx, cy, av_r, sp.get("focus", (0.5, 0.42)))
    nx = X + av_w + 20
    ny = cy - names_h / 2
    mono(c, nx, ny + 10, "WITH", 12, CN_MUTED, spacing=2)
    for i, l in enumerate(nl):
        text(c, nx, ny + 16 + 20 + i * 26, l, 20, 600, "#FFFFFF")
    check("event-1200x627", y + max(2 * av_r, names_h), H - bh - 20)
    return c


def event_square(spec, base):
    W = H = 1080
    c = Canvas(W, H)
    c.add(f'<rect width="{W}" height="{H}" fill="{CN_NAVY}"/>')
    bh = bands_bottom(c, W, H)
    seal(c, 390, 72, 300)
    date, times, _ = when(spec)
    sps = spec["speakers"]
    y = 410
    mono(c, 540, y + 15, spec.get("series", SERIES).upper(), 20, CN_GOLD, "middle", 4)
    y += 20 + 20
    ts, tl = title_fit(spec["title"], 920, 112, 72, 2)
    big_text(c, 540, y + ts * 0.76, tl, ts, "middle")
    y += len(tl) * ts * 0.95 + 26
    meta_line(c, 540, y + 17, [date, times, spec.get("location", "Online").upper()], 22, "middle")
    y += 22 + 52
    n = len(sps)
    gap = 56 if n <= 3 else 32
    col = min(230, (920 - gap * (n - 1)) / n)
    x0 = 540 - (n * col + (n - 1) * gap) / 2
    r = 60
    bottom = y
    for i, sp in enumerate(sps):
        cx = x0 + i * (col + gap) + col / 2
        photo(c, sp.get("photo"), cx, y + r, r, sp.get("focus", (0.5, 0.42)))
        ny = y + 2 * r + 16
        nlines = wrap(sp["name"], 24, col, 600)
        for j, l in enumerate(nlines):
            text(c, cx, ny + 19 + j * 29, l, 24, 600, "#FFFFFF", "middle")
        ry = ny + 19 + (len(nlines) - 1) * 29 + 8
        for j, l in enumerate(wrap(role(sp), 16, col, 500)[:3]):
            text(c, cx, ry + 16 + j * 21, l, 16, 500, CN_MUTED, "middle")
            bottom = max(bottom, ry + 16 + j * 21 + 5)
    check("event-1080x1080", bottom, H - bh - 24)
    return c


def speaker_card(spec, sp, base):
    W = H = 1080
    c = Canvas(W, H)
    c.add(f'<rect width="{W}" height="{H}" fill="{CN_NAVY}"/>')
    bh = bands_bottom(c, W, H)
    seal(c, 72, 64, 144)
    hx = 72 + 144 + 24
    ts, tl = title_fit(spec["title"], W - hx - 72, 52, 34, 2)
    hh = 20 + 10 + len(tl) * ts * 1.0
    hy = 64 + (144 - hh) / 2
    mono(c, hx, hy + 15, f'SPEAKER · {spec.get("series", SERIES).upper()}', 20, CN_GOLD, spacing=4)
    big_text(c, hx, hy + 30 + ts * 0.78, tl, ts, lh=1.0)
    cx, cy, r = 540, 495, 225
    for rr, col in [(r + 13, CN_MAGENTA), (r + 27, CN_ORANGE), (r + 41, CN_GOLD)]:
        c.add(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{col}" stroke-width="6"/>')
    photo(c, sp.get("photo"), cx, cy, r, sp.get("focus", (0.5, 0.42)), "Speaker photo")
    ns, nl = title_fit(sp["name"], 936, 72, 48, 1)
    y = cy + r + 44 + 30
    big_text(c, 540, y + ns * 0.76, nl, ns, "middle")
    y += ns * 0.95 + 14
    rl = wrap(role(sp), 28, 936, 500)[:2]
    for j, l in enumerate(rl):
        text(c, 540, y + 22 + j * 34, l, 28, 500, CN_MUTED, "middle")
    y += 22 + (len(rl) - 1) * 34 + 42
    date, times, _ = when(spec)
    meta_line(c, 540, y + 15, [date, times, spec.get("location", "Online").upper()], 20, "middle")
    check(f"speaker-{slug(sp['name'])}", y + 20, H - bh - 24)
    return c


def logo(size):
    c = Canvas(size, size)
    seal(c, 0, 0, size, ground=CN_CREAM)
    return c


# ------------------------------------------------------------------ main
def save(c, out_dir, name):
    svg = c.save(os.path.join(out_dir, name + ".svg"))
    png = render(svg, os.path.join(out_dir, name + ".png"))
    print("wrote", png)


def main():
    spec_path, out_dir = sys.argv[1], sys.argv[2]
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    spec = json.load(open(spec_path))
    base = os.path.dirname(os.path.abspath(spec_path))
    for sp in spec["speakers"]:
        if sp.get("photo") and not os.path.isabs(sp["photo"]):
            sp["photo"] = os.path.join(base, sp["photo"])
        if sp.get("photo") and not os.path.exists(sp["photo"]):
            print(f"[missing] photo {sp['photo']}: empty slot used")
            sp["photo"] = None
    os.makedirs(out_dir, exist_ok=True)
    date, times, _ = when(spec)
    print(f"date line: {date} | {times}")
    if not only or "event" in only:
        save(event_wide(spec, base), out_dir, "event-1200x627")
    if not only or "square" in only:
        save(event_square(spec, base), out_dir, "event-1080x1080")
    if not only or "speakers" in only:
        for sp in spec["speakers"]:
            save(speaker_card(spec, sp, base), out_dir, f"speaker-{slug(sp['name'])}")
    if not only or "logo" in only:
        save(logo(360), out_dir, "logo-360")
        save(logo(1080), out_dir, "logo-1080")


if __name__ == "__main__":
    main()
