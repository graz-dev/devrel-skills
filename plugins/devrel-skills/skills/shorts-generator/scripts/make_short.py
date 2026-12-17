"""Build a social video clip from a talk/webinar recording, from one JSON spec.

    python3 make_short.py <spec.json> <build-dir> [--run]

Writes into <build-dir>:
  state0.png .. stateN.png  the branded frame (title, cards, footer) for each
                            card-reveal state, rendered with the visuals library
  mask.png                  rounded mask for the speaker window
  subs.ass                  word-highlighted subtitles (fixes applied)
  fonts/                    static bold font for libass
  render.sh                 the ffmpeg command (run it where the video file is)
  preview.png               state N with a grey speaker placeholder, to check layout
With --run, also runs render.sh (needs the video at spec["video"]).

Spec (see examples/courier-vs-logistics.json):
{
  "video": "/abs/path/webinar.mp4",
  "words": "words.json",                  # from transcribe.py
  "out": "courier-vs-logistics-4x5.mp4",
  "format": "4x5",                        # 4x5 | 1x1 | 9x16 | 16x9  (see references/formats.md)
  "brand": "akuity",                      # akuity | house | cnla
  "keep": [[1608.5, 1631.0], [1635.2, 1658.6]],   # source seconds; >1 range = cut the gap
  "speaker": [60, 548, 364, 388],         # x, y, w, h crop of the speaker's webcam tile
  "slide": null,                          # optional crop of the slide; replaces the cards
  "title": "How is Kargo different from\\n*Jenkins* or *GitHub Actions*?",   # *accent*
  "cards": [
    {"zone": "orange", "header": "JENKINS · GITHUB ACTIONS", "title": "The courier",
     "desc": ["Delivers the parcel,", "then leaves"], "at": 1616.6},
    {"zone": "purple", "header": "KARGO", "title": "The logistics system",
     "desc": ["Tracks every parcel", "and what can move on"], "at": 1622.1, "logo": "kargo-mascot"}
  ],
  "footer": "akuity",                     # akuity (logomark chip) | cnla (seal + sunset bands) | none
  "fixes": {"cargo": "Kargo", "Cargo": "Kargo"},   # whole-word replacements in the subtitles
  "word_fixes": [[1611.83, "call"]],      # replace the single word starting at that time
  "lowercase_ok": false
}
Card "at" times are source seconds (from words.json): the card lights up when
the speaker names it. Before that it is shown dimmed.
"""
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# ----------------------------------------------------------------- formats
# Each format: canvas size, title block, cards block, speaker area, subtitle
# baseline, footer. Coordinates are output pixels.
FORMATS = {
    "4x5": dict(W=1080, H=1350, title_y=108, title_size=46, title_lh=62,
                cards=(50, 236, 980, 300), cards_dir="row", card_text=(24, 40, 30),
                area=(60, 600, 960, 650), sub_size=60, sub_bottom=1200, footer_y=1282),
    "1x1": dict(W=1080, H=1080, title_y=86, title_size=40, title_lh=54,
                cards=(50, 170, 980, 250), cards_dir="row", card_text=(22, 34, 26),
                area=(60, 460, 960, 520), sub_size=52, sub_bottom=940, footer_y=1006),
    "9x16": dict(W=1080, H=1920, title_y=190, title_size=54, title_lh=72,
                 cards=(50, 330, 980, 330), cards_dir="row", card_text=(24, 42, 32),
                 area=(40, 740, 1000, 960), sub_size=66, sub_bottom=1620, footer_y=1790),
    "16x9": dict(W=1920, H=1080, title_y=150, title_size=46, title_lh=62,
                 cards=(1030, 260, 810, 640), cards_dir="col", card_text=(24, 40, 30),
                 area=(80, 90, 880, 900), sub_size=56, sub_bottom=900, footer_y=1000),
}

BRANDS = {
    "akuity": dict(bg=("#1B0C3B", "#614CF7"), glow="#F04F25", accent="#FF8A66", title="#FFFFFF",
                   orange="#F04F25", purple="#614CF7", dark="#1B0C3B", sub_outline="#1B0C3B",
                   highlight="#FF8A66", font="DM Sans"),
    "house": dict(bg=("#F5F5F5", "#FFFFFF"), glow=None, accent="#FF4B16", title="#000000",
                  orange="#FF4B16", purple="#4E3DDA", dark="#1A1A1A", sub_outline="#000000",
                  highlight="#FF4B16", font="Inter"),
    # Cloud Native LA "Pods & Platform" (cnla_brand.py, references/brand-video.md)
    "cnla": dict(bg=("#0E1A33", "#16244A"), glow=None, accent="#F7A541", title="#FFFFFF",
                 orange="#F15A24", purple="#5B2A6E", magenta="#A8336C", blue="#326CE5",
                 dark="#0E1A33", sub_outline="#0E1A33", highlight="#F7A541", font="Inter Tight",
                 card="#F4F1EA", title_weight=800),
}


def lib(brand):
    if brand == "akuity":
        import akuity_brand as L
    elif brand == "cnla":
        import cnla_brand as L
    else:
        import visuals as L
    return L


# ------------------------------------------------------------- timeline
def to_out(t, keep):
    """Source seconds -> output seconds through the kept ranges (None if cut)."""
    acc = 0.0
    for a, b in keep:
        if a <= t <= b:
            return acc + t - a
        acc += b - a
    return None


def total(keep):
    return sum(b - a for a, b in keep)


# ---------------------------------------------------------------- layout
def fit(cw, ch, area):
    ax, ay, aw, ah = area
    k = min(aw / cw, ah / ch)
    w, h = int(cw * k) // 2 * 2, int(ch * k) // 2 * 2
    return ax + (aw - w) // 2, ay + (ah - h) // 2, w, h


def speaker_rect(spec, F):
    x, y, w, h = spec["speaker"]
    return fit(w, h, F["area"])


def card_rects(n, F):
    x, y, w, h = F["cards"]
    gap = 40
    if F["cards_dir"] == "row":
        cw = (w - gap * (n - 1)) / n
        return [(x + i * (cw + gap), y, cw, h) for i in range(n)]
    ch = (h - gap * (n - 1)) / n
    return [(x, y + i * (ch + gap), w, ch) for i in range(n)]


def title_lines(c, text, F, B, x_center, S, L):
    for i, line in enumerate(text.split("\n")):
        parts = re.split(r"(\*[^*]+\*)", line)
        spans = "".join(
            f'<tspan fill="{B["accent"]}">{L.escape(p[1:-1])}</tspan>' if p.startswith("*") else L.escape(p)
            for p in parts if p)
        plain = re.sub(r"\*", "", line)
        L.fits(plain, F["title_size"] * S, (F["W"] - 80) * S if F["cards_dir"] == "row" else F["cards"][2] * S,
               B.get("title_weight", 700))
        c.add(f'<text x="{x_center * S}" y="{(F["title_y"] + i * F["title_lh"]) * S}" text-anchor="middle" '
              f'font-size="{F["title_size"] * S}" font-weight="{B.get("title_weight", 700)}" fill="{B["title"]}">{spans}</text>')


def card(c, rect, cd, lit, F, B, S, L):
    x, y, w, h = rect
    col = B.get(cd.get("zone", "purple"), B["purple"])
    hs, ts, ds = F["card_text"]
    head_h = hs * 2
    c.add(f'<g opacity="{1 if lit else 0.28}">')
    c.add(f'<rect x="{x * S}" y="{y * S}" width="{w * S}" height="{h * S}" rx="{14 * S}" fill="{B.get("card", "#fff")}" filter="url(#sh)"/>')
    c.add(f'<path d="M{x * S},{(y + 14) * S} a{14 * S},{14 * S} 0 0 1 {14 * S},{-14 * S} h{(w - 28) * S} '
          f'a{14 * S},{14 * S} 0 0 1 {14 * S},{14 * S} v{(head_h - 14) * S} h{-w * S} Z" fill="{col}"/>')
    c.text((x + w / 2) * S, (y + head_h * 0.68) * S, cd["header"], hs * S, 700, "#fff", "middle",
           spacing=3 * S, max_w=(w - 30) * S)
    body_top = y + head_h
    n = len(cd.get("desc", []))
    block = ts * 1.0 + 30 + n * ds * 1.33
    top = body_top + (h - head_h - block) / 2
    c.text((x + w / 2) * S, (top + ts * 0.85) * S, cd["title"], ts * S, 700, "#0A101D", "middle", max_w=(w - 40) * S)
    ly = top + ts + 15
    c.add(f'<line x1="{(x + 40) * S}" y1="{ly * S}" x2="{(x + w - 40) * S}" y2="{ly * S}" stroke="{col}" '
          f'stroke-opacity="0.35" stroke-width="{2 * S}"/>')
    if n:
        c.lines((x + w / 2) * S, (ly + 15 + ds * 0.95) * S, cd["desc"], ds * S, 400, "#0A101D", "middle",
                lh=ds * 1.33 * S, max_w=(w - 40) * S)
    if cd.get("logo"):
        c.logo(cd["logo"], (x + w - 92) * S, (y - 34) * S, h=84 * S)
    c.add("</g>")


def footer(c, kind, F, B, S, L, x_center):
    if kind == "cnla":
        # sunset bands along the bottom edge + the Pods & Platform seal above them
        L.bands_bottom(c, F["W"] * S, F["H"] * S, tuple(h * S for h in (4, 5, 6, 7, 8)), 3 * S)
        d = 52
        L.seal(c, (x_center - d / 2) * S, (F["footer_y"] + 2 - d / 2) * S, d * S)
        return
    if kind != "akuity":
        return
    # Brand rule: the logomark never sits on a dark background -> white chip.
    h = 40
    mw = 335 / 288 * (h - 14)
    cw = mw + 36
    x = x_center - cw / 2
    y = F["footer_y"] - h / 2
    c.add(f'<rect x="{x * S}" y="{y * S}" width="{cw * S}" height="{h * S}" rx="{h / 2 * S}" fill="#fff"/>')
    L.akuity_mark(c, (x + 18) * S, (y + 7) * S, h=(h - 14) * S)


def build_states(spec, F, B, d):
    L = lib(spec["brand"])
    S = 2
    keep = spec["keep"]
    cards = spec.get("cards") or []
    sx, sy, sw, sh = speaker_rect(spec, F)
    right_col = F["cards_dir"] == "col"
    x_center = (F["cards"][0] + F["cards"][2] / 2) if right_col else F["W"] / 2
    # states: index i = first i cards lit
    if spec.get("slide"):
        n_states = 1
    else:
        n_states = len(cards) + 1
    paths = []
    for st in range(n_states):
        c = L.Canvas(F["W"] * S, F["H"] * S, bg=False)
        g = c.gradient([(0, B["bg"][0]), (1, B["bg"][1])], 0, 0, 0.35, 1)
        c.add(f'<rect width="{F["W"] * S}" height="{F["H"] * S}" fill="{g}"/>')
        if B["glow"]:
            c.add(f'<circle cx="{(F["W"] + 60) * S}" cy="{-80 * S}" r="{min(F["W"], F["H"]) * 0.22 * S}" fill="{B["glow"]}" opacity="0.22"/>')
        title_lines(c, spec["title"], F, B, x_center, S, L)
        if not spec.get("slide"):
            for i, (cd, r) in enumerate(zip(cards, card_rects(len(cards), F))):
                card(c, r, cd, i < st, F, B, S, L)
        c.add(f'<rect x="{(sx - 4) * S}" y="{(sy - 4) * S}" width="{(sw + 8) * S}" height="{(sh + 8) * S}" '
              f'rx="{26 * S}" fill="#fff" opacity="0.18"/>')
        if spec.get("slide"):
            ax, ay, aw, ah = F["cards"]
            _, _, slw, slh = spec["slide"]
            px, py, pw, ph = fit(slw, slh, (ax, ay, aw, ah))
            c.add(f'<rect x="{(px - 4) * S}" y="{(py - 4) * S}" width="{(pw + 8) * S}" height="{(ph + 8) * S}" '
                  f'rx="{18 * S}" fill="#fff" opacity="0.18"/>')
        footer(c, spec.get("footer", "none"), F, B, S, L, x_center)
        svg = os.path.join(d, f"state{st}.svg")
        c.save(svg)
        big = os.path.join(d, f"state{st}@2x.png")
        L.render(svg, big)
        from PIL import Image
        Image.open(big).convert("RGB").resize((F["W"], F["H"]), Image.LANCZOS).save(os.path.join(d, f"state{st}.png"))
        os.remove(big)
        paths.append(os.path.join(d, f"state{st}.png"))
    # durations of each state on the output timeline
    T = total(keep)
    starts = [0.0]
    if not spec.get("slide"):
        for cd in cards:
            t = to_out(cd["at"], keep)
            if t is None:
                sys.exit(f"card '{cd['title']}' at {cd['at']} falls in a cut")
            starts.append(t)
    starts.append(T)
    durs = [max(starts[i + 1] - starts[i], 1 / 24) for i in range(len(paths))]
    return paths, durs, (sx, sy, sw, sh)


def mask(d, w, h, r=22):
    from PIL import Image, ImageDraw
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=r, fill=255)
    m.save(os.path.join(d, "mask.png"))


# ------------------------------------------------------------ subtitles
def ass_color(hexc):
    h = hexc.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}&".upper()


def subtitles(spec, F, B, family, d, speaker):
    W = json.load(open(spec["words"]))
    keep = spec["keep"]
    fixes = spec.get("fixes", {})
    word_fixes = {round(t, 2): w for t, w in spec.get("word_fixes", [])}
    ws = []
    for a, b in keep:
        for x in W:
            if a - 0.05 <= x[0] < b:
                ws.append(list(x))
    words = []
    for x in ws:
        w = x[2]
        hit = [v for t, v in word_fixes.items() if abs(t - x[0]) < 0.06]
        if hit:
            tail = re.sub(r"^[\w'-]+", "", w)
            w = hit[0] + tail if not re.search(r"[.,?!]$", hit[0]) else hit[0]
        else:
            core = re.sub(r"[^\w'-]", "", w)
            if core in fixes:
                w = w.replace(core, fixes[core])
        words.append(w)
    # sentence-start capitalisation lost at chunk boundaries
    for i, w in enumerate(words):
        if (i == 0 or re.search(r"[.?!]$", words[i - 1])) and w[:1].islower():
            words[i] = w[0].upper() + w[1:]
    T = total(keep)

    def ts(t):
        t = min(max(t, 0), T)
        return f"0:{int(t // 60):02d}:{t % 60:05.2f}"

    sx, sy, sw, sh = speaker
    marg_l, marg_r = (40, 40) if F["cards_dir"] == "row" else (sx, F["W"] - sx - sw)
    hi = ass_color(B["highlight"])
    white = "&H00FFFFFF&"
    out = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {F['W']}
PlayResY: {F['H']}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,{family},{F['sub_size']},&H00FFFFFF,&H00FFFFFF,{ass_color(B['sub_outline']).rstrip('&')},&H80000000,-1,0,0,0,100,100,0,0,1,5,0,2,{marg_l},{marg_r},{F['H'] - F['sub_bottom']},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        gap = ws[i + 1][0] - ws[i][1] if i + 1 < len(ws) else 0
        if len(cur) >= 3 or re.search(r"[.,?!]$", w) or gap > 0.6:
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    for k, ch in enumerate(chunks):
        for j, i in enumerate(ch):
            st = to_out(ws[i][0], keep)
            nxt_src = ws[ch[j + 1]][0] if j + 1 < len(ch) else (ws[chunks[k + 1][0]][0] if k + 1 < len(chunks) else None)
            nxt = to_out(nxt_src, keep) if nxt_src is not None else T
            if nxt is None or nxt < st:  # next word is after a cut
                nxt = st + (ws[i][1] - ws[i][0]) + 0.3
            if j + 1 == len(ch) and nxt - (st + ws[i][1] - ws[i][0]) > 0.7:
                nxt = st + (ws[i][1] - ws[i][0]) + 0.7
            txt = " ".join(f"{{\\c{hi}}}{words[x]}{{\\c{white}}}" if x == i else words[x] for x in ch)
            out += f"Dialogue: 1,{ts(st)},{ts(nxt)},Sub,,0,0,0,,{txt}\n"
    open(os.path.join(d, "subs.ass"), "w").write(out)
    open(os.path.join(d, "subs.txt"), "w").write(" ".join(words) + "\n")
    return words


# --------------------------------------------------------------- ffmpeg
def ffmpeg_script(spec, F, d, states, durs, speaker):
    keep = spec["keep"]
    a0, b1 = keep[0][0], keep[-1][1]
    sx, sy, sw, sh = speaker
    cx, cy, cw, chh = spec["speaker"]
    T = total(keep)
    rel = [(a - a0, b - a0) for a, b in keep]
    sel = "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in rel)
    inputs = [f'-ss {a0:.3f} -t {b1 - a0:.3f} -i "$VIDEO"']
    for p, du in zip(states, durs):
        inputs.append(f"-loop 1 -framerate 24 -t {du:.3f} -i {os.path.basename(p)}")
    inputs.append("-loop 1 -framerate 24 -i mask.png")
    n = len(states)
    m_idx = n + 1
    fc = []
    fc.append(f"[0:v]select='{sel}',setpts=N/FRAME_RATE/TB,split=2[v0][v1]")
    fc.append(f"[0:a]aselect='{sel}',asetpts=N/SR/TB,afade=t=in:d=0.15,afade=t=out:st={T - 0.3:.2f}:d=0.3[a]")
    fc.append("".join(f"[{i + 1}:v]" for i in range(n)) + f"concat=n={n}:v=1:a=0,fps=24[bg]")
    fc.append(f"[v0]crop={cw}:{chh}:{cx}:{cy},scale={sw}:{sh}:flags=lanczos,format=rgba[c]")
    fc.append(f"[{m_idx}:v]format=gray,scale={sw}:{sh}[m]")
    fc.append("[c][m]alphamerge[cam]")
    last = "[bg][cam]overlay=%d:%d:shortest=1[o1]" % (sx, sy)
    fc.append(last)
    cur = "[o1]"
    if spec.get("slide"):
        px, py, pw, ph = fit(spec["slide"][2], spec["slide"][3], F["cards"])
        x, y, w, h = spec["slide"]
        fc.append(f"[v1]crop={w}:{h}:{x}:{y},scale={pw}:{ph}:flags=lanczos[sl]")
        fc.append(f"{cur}[sl]overlay={px}:{py}[o2]")
        cur = "[o2]"
    else:
        fc.append("[v1]nullsink")
    fc.append(f"{cur}ass=subs.ass:fontsdir=fonts,format=yuv420p[v]")
    graph = ";".join(fc)
    out = spec.get("out", "short.mp4")
    sh_txt = f"""#!/usr/bin/env bash
# Generated by shorts-generator/make_short.py. Run from anywhere.
set -euo pipefail
cd "$(dirname "$0")"
VIDEO="${{VIDEO:-{spec['video']}}}"
ffmpeg -v error -y {' '.join(inputs)} \\
  -filter_complex "{graph}" \\
  -map "[v]" -map "[a]" -t {T:.3f} -c:v libx264 -preset slow -crf 18 -r 24 \\
  -c:a aac -b:a 160k -movflags +faststart "{out}"
echo "wrote $(pwd)/{out}"
"""
    p = os.path.join(d, "render.sh")
    open(p, "w").write(sh_txt)
    os.chmod(p, 0o755)
    return p


def preview(d, states, speaker):
    from PIL import Image, ImageDraw
    im = Image.open(states[-1]).convert("RGB")
    sx, sy, sw, sh = speaker
    ImageDraw.Draw(im).rounded_rectangle((sx, sy, sx + sw, sy + sh), radius=22, fill=(90, 90, 100))
    im.save(os.path.join(d, "preview.png"))


def main():
    spec_path, d = sys.argv[1], sys.argv[2]
    spec = json.load(open(spec_path))
    base = os.path.dirname(os.path.abspath(spec_path))
    for k in ("words",):
        if not os.path.isabs(spec[k]):
            spec[k] = os.path.join(base, spec[k])
    os.makedirs(d, exist_ok=True)
    F = FORMATS[spec.get("format", "4x5")]
    B = BRANDS[spec.get("brand", "akuity")]
    from fonts import ensure_font
    _, family = ensure_font(spec.get("brand", "akuity"), os.path.join(d, "fonts"))
    states, durs, speaker = build_states(spec, F, B, d)
    mask(d, speaker[2], speaker[3])
    words = subtitles(spec, F, B, family, d, speaker)
    script = ffmpeg_script(spec, F, d, states, durs, speaker)
    preview(d, states, speaker)
    print(f"{len(states)} states, {total(spec['keep']):.1f}s, {len(words)} words")
    print(f"subtitles text: {os.path.join(d, 'subs.txt')}")
    print(f"preview: {os.path.join(d, 'preview.png')}")
    print(f"render: {script}")
    if "--run" in sys.argv:
        subprocess.run(["bash", script], check=True)


if __name__ == "__main__":
    main()
