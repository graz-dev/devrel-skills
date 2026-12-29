#!/usr/bin/env python3
"""Events-card profile: speaker/event banners (1920x1080) in the neutral palette.

    python3 scripts/events_cards.py spec.json out/<event-slug>/

Spec (JSON, see examples/events_*.json):
    event     event or series name, shown as the orange kicker   "AI & Cloud London"
    format    session type, shown next to the kicker             "In-person talk"
    title     talk / session title (shrinks, then wraps to <= 3 balanced lines;
              use "\n" to force your own line breaks)
    date      already formatted                                  "Wed, January 13"
    time      already formatted, one or two zones                "6:00 PM GMT"
    location  city, or "" for online events
    motif     "london" | "barcelona" | "online"  (default: "online" when location is empty)
    speakers  [{name, role, photo, focus}]  1-6 people
              role   "Job title, Company"; missing -> visible "[ROLE, COMPANY]"
              photo  path relative to the spec file; missing -> initials placeholder
              focus  [fx, fy] where to centre the crop (fraction of width; top of crop as
                     fraction of height). Default [0.5, 0.0]

Layouts: 1 speaker = tall portrait + name chip; 2 = stacked squares + chips;
3-6 = "SPEAKERS" list with round avatars. Writes event-1920x1080.png/.svg.
"""
import json
import os
import sys
import tempfile
import itertools

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from akuity_brand import *  # noqa: F401,F403  (Canvas, text_width, lucide, render; DM Sans)
from events_motifs import MOTIFS, SUN_X  # noqa: E402

# Neutral palette (the user's pick): warm cream ground, near-black ink, one orange.
EV = dict(bg1="#F7F3EC", bg2="#EFE7DA", chip="#F3EDE3", ink="#141414", sub="#5A5550",
          accent="#F15A24", line="#2B2B2B", ph="#E3DACC")
W, H, X, LEFT_W = 1920, 1080, 110, 1000
MAX_SPEAKERS = 6


def _prep(path, w, h, shape, out, focus=(0.5, 0.0)):
    from PIL import Image, ImageOps, ImageDraw
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    iw, ih = im.size
    t = w / h
    cw, ch = (int(ih * t), ih) if iw / ih > t else (iw, int(iw / t))
    x0 = int(max(0, min(iw - cw, focus[0] * iw - cw / 2)))
    y0 = int(max(0, min(ih - ch, focus[1] * ih)))
    p = im.crop((x0, y0, x0 + cw, y0 + ch)).resize((w * 2, h * 2), Image.LANCZOS)
    m = Image.new("L", p.size, 0)
    d = ImageDraw.Draw(m)
    if shape == "circle":
        d.ellipse((0, 0, p.size[0] - 1, p.size[1] - 1), fill=255)
    else:
        d.rounded_rectangle((0, 0, p.size[0] - 1, p.size[1] - 1), radius=shape * 2, fill=255)
    p.putalpha(m)
    p.save(out)
    return out


def _initials(n):
    return "".join(w[0] for w in n.split()[:2]).upper()


def _greedy(words, size, maxw):
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_width(t, size, 700) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def _wrap(text, size, maxw):
    """Fewest lines first, then the most even split (no orphan last word)."""
    words = text.split()
    g = _greedy(words, size, maxw)
    n = len(g)
    best, bw = g, max(text_width(l, size, 700) for l in g)
    for cuts in itertools.combinations(range(1, len(words)), n - 1):
        idx = (0,) + cuts + (len(words),)
        lines = [" ".join(words[idx[i]:idx[i + 1]]) for i in range(n)]
        w = max(text_width(l, size, 700) for l in lines)
        if w <= maxw and w < bw:
            best, bw = lines, w
    return best


def build(spec, out_dir, base_dir="."):
    sp = spec["speakers"]
    if not 1 <= len(sp) <= MAX_SPEAKERS:
        sys.exit(f"events-card supports 1-{MAX_SPEAKERS} speakers, got {len(sp)}")
    os.makedirs(out_dir, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="events-card-")
    P = EV
    c = Canvas(W, H, bg=False)
    c.defs.append(f'<linearGradient id="evbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{P["bg1"]}"/>'
                  f'<stop offset="1" stop-color="{P["bg2"]}"/></linearGradient>')
    c.add(f'<rect width="{W}" height="{H}" fill="url(#evbg)"/>')

    # kicker: event (orange) · format (grey)
    ev = spec["event"].upper()
    c.add(f'<circle cx="{X+9}" cy="171" r="9" fill="{P["accent"]}"/>')
    c.text(X + 34, 181, ev, 28, 700, P["accent"], spacing=6)
    kw = text_width(ev, 28, 700, 6)
    if spec.get("format"):
        c.add(f'<circle cx="{X+34+kw+26}" cy="171" r="4" fill="{P["sub"]}"/>')
        c.text(X + 34 + kw + 52, 181, spec["format"].upper(), 28, 500, P["sub"], spacing=6)

    # title
    manual = "\n" in spec["title"]
    for size in (84, 76, 68, 60):
        if manual:
            lines = spec["title"].split("\n")
            if all(text_width(l, size, 700) <= LEFT_W for l in lines) and len(lines) <= 3:
                break
            continue
        lines = _wrap(spec["title"], size, LEFT_W)
        if len(lines) <= 3:
            break
    else:
        print(f"[overflow] title needs {len(lines)} lines at 60px; propose a shorter title")
    lh = int(size * 1.2)
    for k, l in enumerate(lines):
        c.text(X, 320 + k * lh, l, size, 700, P["ink"])
    ry = 320 + (len(lines) - 1) * lh + 80
    c.add(f'<rect x="{X}" y="{ry}" width="96" height="6" rx="3" fill="{P["accent"]}"/>')

    # meta row: calendar / clock / pin
    mx, my = X, ry + 60
    for ic, label in [("calendar", spec.get("date")), ("clock", spec.get("time")), ("map-pin", spec.get("location"))]:
        if not label:
            continue
        lucide(c, ic, mx, my, size=52, stroke=P["accent"], tile="none", tile_edge="none", pad=0.1)
        c.text(mx + 66, my + 38, label, 34, 500, P["ink"])
        mx += 66 + text_width(label, 34, 500) + 56
    if mx > X + 1060:
        print("[overflow] meta row is wider than the left column; shorten date/time")

    # motif (city skyline or online), scaled into the left column
    motif = spec.get("motif") or ("online" if not spec.get("location") else None)
    if motif not in MOTIFS:
        sys.exit(f"unknown motif {motif!r}; available: {', '.join(MOTIFS)} (add a city in events_motifs.py)")
    base, sc = 990, 0.52
    c.add(f'<circle cx="{X+(SUN_X[motif]-40)*sc:.0f}" cy="{base-95}" r="88" fill="{P["accent"]}" fill-opacity="0.16"/>')
    c.add(f'<g transform="translate({X} {base}) scale({sc}) translate(-40 {-base})">')
    MOTIFS[motif](c, base, P["line"], P["accent"], sw=5)
    c.add('</g>')
    c.add(f'<path d="M{X} {base} H1060" stroke="{P["line"]}" stroke-width="2.6"/>')
    if motif != "online":
        for i, y in enumerate([base + 14, base + 28]):
            d = f"M{X} {y} " + " ".join(f"q 24 {-6 if k % 2 == 0 else 6} 48 0" for k in range(20))
            c.add(f'<path d="{d}" fill="none" stroke="{P["line"]}" stroke-opacity="{0.45-0.2*i}" stroke-width="2.2"/>')

    # speakers
    def role(s):
        return s.get("role") or "[ROLE, COMPANY]"

    def chip(x, y, w, s, ns=36, rs=25, h=124):
        c.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{P["chip"]}" stroke="{P["accent"]}" stroke-width="3"/>')
        c.text(x + 30, y + h * 0.45, s["name"], ns, 700, P["ink"], max_w=w - 50)
        c.text(x + 30, y + h * 0.45 + rs * 1.6, role(s), rs, 400, P["sub"], max_w=w - 50)

    def photo(s, x, y, w, h, shape, key):
        ph = s.get("photo")
        if ph:
            path = ph if os.path.isabs(ph) else os.path.join(base_dir, ph)
            if not os.path.exists(path):
                sys.exit(f"photo not found: {path}")
            img = _prep(path, w, h, shape, os.path.join(tmp, key + ".png"), tuple(s.get("focus", (0.5, 0.0))))
            c.image(img, x, y, w=w, h=h)
            return
        if shape == "circle":
            c.add(f'<circle cx="{x+w/2}" cy="{y+h/2}" r="{w/2}" fill="{P["ph"]}"/>')
        else:
            c.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{shape}" fill="{P["ph"]}"/>')
        c.text(x + w / 2, y + h / 2 + min(w, h) * 0.12, _initials(s["name"]), int(min(w, h) * 0.32), 700, P["sub"], anchor="middle")

    if len(sp) == 1:
        s = sp[0]
        px, py, pw, ph = 1200, 80, 640, 920
        c.add(f'<rect x="{px+28}" y="{py+28}" width="{pw}" height="{ph}" rx="36" fill="none" stroke="{P["accent"]}" stroke-width="4"/>')
        photo(s, px, py, pw, ph, 36, "s0")
        chip(1110, 820, 470, s)
    elif len(sp) == 2:
        ps, px = 420, 1400
        for i, s in enumerate(sp):
            py = 80 + i * (ps + 80)
            c.add(f'<rect x="{px+22}" y="{py+22}" width="{ps}" height="{ps}" rx="30" fill="none" stroke="{P["accent"]}" stroke-width="4"/>')
            photo(s, px, py, ps, ps, 30, f"s{i}")
            chip(1100, py + ps - 150, 380, s, ns=30, rs=22, h=112)
    else:
        n, top, bot = len(sp), 170, 1010
        c.text(1180, 181, "SPEAKERS", 24, 700, P["accent"], spacing=6)
        step = min(190, (bot - top - 40) / n)
        d = min(130, step - 26)
        for i, s in enumerate(sp):
            y = top + 50 + i * step
            c.add(f'<circle cx="{1180+d/2+8}" cy="{y+d/2+8}" r="{d/2}" fill="none" stroke="{P["accent"]}" stroke-width="3"/>')
            photo(s, 1180, y, int(d), int(d), "circle", f"s{i}")
            c.text(1180 + d + 44, y + d / 2 - 4, s["name"], 34, 700, P["ink"], max_w=600)
            c.text(1180 + d + 44, y + d / 2 + 36, role(s), 24, 400, P["sub"], max_w=600)

    out = os.path.join(out_dir, "event-1920x1080.svg")
    c.save(out)
    render(out)
    print("wrote", out.replace(".svg", ".png"))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    spec_path = sys.argv[1]
    build(json.load(open(spec_path)), sys.argv[2], os.path.dirname(os.path.abspath(spec_path)))
