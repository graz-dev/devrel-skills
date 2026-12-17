"""Cloud Native LA brand layer for visuals.py ("Pods & Platform" event series).

    import sys; sys.path.insert(0, "<skill dir>/scripts")
    from cnla_brand import *          # re-exports everything from visuals

What it changes, globally, for every Canvas created after the import:
- font: Inter Tight (bundled in assets/fonts, embedded in the SVG) instead of
  Inter, for both the SVG and the text metrics used by fits();
- background: none (every CNLA visual paints its own navy or cream ground).

What it adds:
- the CNLA palette (CN_* constants and BANDS, the five sunset bands);
- seal(): the "Pods & Platform" seal drawn inside the cards (round seal, Kubernetes logo, sunset bands);
- bands(): the sunset-band strip used at the bottom of every card;
- photo(): a speaker photo cropped into a circle;
- mono(), title_fit(), wrap(): text helpers for the mono labels and big titles.

See references/brand-cnla.md for when and how to use it.
Keep this file identical in visuals-generator/scripts and shorts-generator/scripts.
"""
import base64
import io
import math
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import visuals as V  # noqa: E402
from visuals import *  # noqa: E402,F401,F403

SKILL_DIR = os.path.dirname(_HERE)
FONTS_DIR = os.path.join(SKILL_DIR, "assets", "fonts")
K8S_LOGO = os.path.join(SKILL_DIR, "assets", "logos", "kubernetes.png")

# ------------------------------------------------------------------ palette
CN_NAVY = "#0E1A33"       # ground of every card, seal ring
CN_NAVY_2 = "#16244A"     # lighter navy, bottom of the video gradient
CN_CREAM = "#F4F1EA"      # ground of the standalone logo, light text on navy
CN_SLOT = "#24345C"       # empty photo slot
CN_MUTED = "#A9B4CF"      # secondary text on navy (roles, "WITH")
CN_GOLD = "#F7A541"       # mono labels, accents on navy
CN_ORANGE = "#F15A24"
CN_RED = "#E0484F"        # separator dots in the date line
CN_MAGENTA = "#A8336C"
CN_PLUM = "#5B2A6E"
K8S_BLUE = "#326CE5"      # Kubernetes blue (only inside the official logo)
BANDS = [CN_PLUM, CN_MAGENTA, CN_RED, CN_ORANGE, CN_GOLD]   # top -> bottom

SERIES = "Pods & Platform"
RING_TEXT = ("PODS & PLATFORM", "CLOUD NATIVE LOS ANGELES")

# ------------------------------------------------------------------ fonts
FONT_FILES = {
    ("Inter Tight", 500): "InterTight-Medium.ttf",
    ("Inter Tight", 600): "InterTight-SemiBold.ttf",
    ("Inter Tight", 700): "InterTight-Bold.ttf",
    ("Inter Tight", 800): "InterTight-ExtraBold.ttf",
    ("JetBrains Mono", 500): "JetBrainsMono-Medium.ttf",
}
_cache = {}


def font_path(family, weight):
    w = min((k[1] for k in FONT_FILES if k[0] == family), key=lambda x: abs(x - weight))
    return os.path.join(FONTS_DIR, FONT_FILES[(family, w)])


def _pil(family, size, weight):
    key = (family, size, weight)
    if key not in _cache:
        from PIL import ImageFont
        _cache[key] = ImageFont.truetype(font_path(family, weight), size)
    return _cache[key]


def width(text, size, weight=800, family="Inter Tight", spacing=0):
    """Rendered width in px with the bundled fonts."""
    return _pil(family, round(size), weight).getlength(text) + spacing * max(len(text) - 1, 0)


def _font(size, weight):  # visuals.fits()/text_width() metrics -> Inter Tight
    return _pil("Inter Tight", round(size), weight if weight >= 500 else 500)


V._font = _font


def font_css(weights=(("Inter Tight", 500), ("Inter Tight", 600), ("Inter Tight", 800),
                      ("JetBrains Mono", 500))):
    """@font-face rules with the bundled fonts embedded, so the SVG renders the
    same anywhere (Chrome headless, a browser, Figma import)."""
    rules = []
    for (fam, w), f in FONT_FILES.items():
        if (fam, w) not in weights:
            continue
        b = base64.b64encode(open(os.path.join(FONTS_DIR, f), "rb").read()).decode()
        rules.append(f"@font-face{{font-family:'{fam}';font-weight:{w};"
                     f"src:url(data:font/ttf;base64,{b}) format('truetype');}}")
    return "<style>" + "".join(rules) + "</style>"


_orig_init = V.Canvas.__init__
_orig_svg = V.Canvas.svg


def _init(self, w, h, bg=False):
    _orig_init(self, w, h, bg=False)
    self.defs.insert(0, font_css())


def _svg(self):
    return _orig_svg(self).replace('font-family="Inter, sans-serif"',
                                   'font-family="Inter Tight, Inter, sans-serif"')


V.Canvas.__init__ = _init
V.Canvas.svg = _svg

_uid = [0]


def _id(p):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


# ------------------------------------------------------------------ text
def mono(c, x, y, s, size, fill=CN_GOLD, anchor="start", spacing=0):
    c.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="JetBrains Mono, monospace" font-size="{size}" '
          f'font-weight="500" letter-spacing="{spacing}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')


def wrap(text, size, max_w, weight=800, family="Inter Tight", spacing=0):
    """Greedy word wrap with real metrics; returns lines."""
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if cur and width(t, size, weight, family, spacing) > max_w:
            lines.append(cur)
            cur = word
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def title_fit(text, max_w, size, min_size, max_lines=2, weight=800, spacing_k=-0.035):
    """Largest size (down to min_size) at which text fits in max_lines.
    Returns (size, lines). Letter spacing is spacing_k * size (tight display type)."""
    s = size
    while s >= min_size:
        lines = wrap(text, s, max_w, weight, spacing=spacing_k * s)
        if len(lines) == 1 or (len(lines) <= max_lines and s <= size * 0.8):
            if all(width(l, s, weight, spacing=spacing_k * s) <= max_w for l in lines):
                return s, lines
        s -= 2
    lines = wrap(text, min_size, max_w, weight, spacing=spacing_k * min_size)
    if len(lines) > max_lines:
        print(f"[overflow] title {text!r} needs {len(lines)} lines at {min_size}px: shorten it")
    return min_size, lines


# ------------------------------------------------------------------ pieces
def bands(c, x, y, w, heights=(7, 8, 9, 10, 12), gap=4):
    """The five sunset bands, stacked from y. Returns the total height."""
    yy = y
    for col, h in zip(BANDS, heights):
        c.add(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{w:.1f}" height="{h}" fill="{col}"/>')
        yy += h + gap
    return yy - gap - y


def bands_bottom(c, W, H, heights=(7, 8, 9, 10, 12), gap=4):
    total = sum(heights) + gap * (len(heights) - 1)
    bands(c, 0, H - total, W, heights, gap)
    return total


def _star(cx, cy, r):
    k = r * 0.28
    return (f"M{cx:.2f},{cy - r:.2f} L{cx + k:.2f},{cy - k:.2f} L{cx + r:.2f},{cy:.2f} L{cx + k:.2f},{cy + k:.2f} "
            f"L{cx:.2f},{cy + r:.2f} L{cx - k:.2f},{cy + k:.2f} L{cx - r:.2f},{cy:.2f} L{cx - k:.2f},{cy - k:.2f} Z")


def seal(c, x, y, size=360, ground=None):
    """The Pods & Platform logo, drawn in a size x size box at (x, y).
    ground: fill of the square behind it (CN_CREAM for the standalone logo), or None."""
    k = size / 360
    cid, pid = _id("disc"), _id("ring")
    if ground:
        c.add(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="{ground}"/>')
    c.add(f'<g transform="translate({x:.2f},{y:.2f}) scale({k:.5f})">')
    c.add(f'<defs><clipPath id="{cid}"><circle cx="180" cy="180" r="111"/></clipPath>'
          f'<path id="{pid}" d="M 46,180 a 134,134 0 1,1 268,0 a 134,134 0 1,1 -268,0"/></defs>')
    c.add(f'<circle cx="180" cy="180" r="166" fill="{CN_NAVY}"/>')
    c.add('<circle cx="180" cy="180" r="157" fill="none" stroke="#FFFFFF" stroke-opacity="0.35" stroke-width="1"/>')
    c.add(f'<g clip-path="url(#{cid})"><rect x="60" y="60" width="240" height="240" fill="{CN_NAVY}"/>')
    for yy, h, col in [(206, 14, CN_PLUM), (224, 14, CN_MAGENTA), (242, 14, CN_RED), (260, 14, CN_ORANGE),
                       (278, 22, CN_GOLD)]:
        c.add(f'<rect x="60" y="{yy}" width="240" height="{h}" fill="{col}"/>')
    c.add("</g>")
    c.add('<circle cx="180" cy="180" r="112" fill="none" stroke="#FFFFFF" stroke-opacity="0.35" stroke-width="1"/>')
    # ring text in two runs with drawn stars between (the fonts have no 4-point star glyph)
    r, circ, gap = 134, 2 * math.pi * 134, 46
    n1, n2 = len(RING_TEXT[0]), len(RING_TEXT[1])
    avail = circ - 2 * gap
    l1 = avail * n1 / (n1 + n2)
    l2 = avail - l1
    runs = [(0, l1, RING_TEXT[0]), (l1 + gap, l2, RING_TEXT[1])]
    for off, ln, s in runs:
        c.add(f'<text font-family="Inter Tight, sans-serif" font-weight="800" font-size="19" fill="#FFFFFF">'
              f'<textPath href="#{pid}" startOffset="{off:.1f}" textLength="{ln - 6:.1f}" '
              f'lengthAdjust="spacing">{escape(s)}</textPath></text>')
    for s_at in (l1 + gap / 2 - 3, l1 + gap + l2 + gap / 2 - 3):
        th = math.pi + s_at / r
        cx, cy = 180 + 141 * math.cos(th), 180 + 141 * math.sin(th)
        c.add(f'<path d="{_star(cx, cy, 6)}" fill="#FFFFFF"/>')
    b = base64.b64encode(open(K8S_LOGO, "rb").read()).decode()
    c.add(f'<image x="126" y="94" width="108" height="104.8" href="data:image/png;base64,{b}"/>')
    c.add("</g>")


def photo(c, path, cx, cy, r, focus=(0.5, 0.42), slot_label="Photo"):
    """Speaker photo cropped to a circle centred at (cx, cy).
    focus: where the face is in the source, as fractions of width/height
    (default: centred, slightly above the middle, as in a portrait).
    No path -> an empty slot, so the template still renders."""
    cid = _id("ph")
    c.add(f'<defs><clipPath id="{cid}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/></clipPath></defs>')
    if not path:
        c.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{CN_SLOT}"/>')
        mono(c, cx, cy + 5, slot_label, max(10, round(r / 5)), "#8A97B8", "middle")
        return
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    side = min(im.size)
    fx, fy = focus
    left = min(max(int(im.width * fx - side / 2), 0), im.width - side)
    top = min(max(int(im.height * fy - side / 2), 0), im.height - side)
    px = max(int(r * 2 * 2), 64)  # 2x the drawn size for a sharp export
    im = im.crop((left, top, left + side, top + side)).resize((px, px), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=90)
    b = base64.b64encode(buf.getvalue()).decode()
    c.add(f'<image x="{cx - r:.1f}" y="{cy - r:.1f}" width="{2 * r:.1f}" height="{2 * r:.1f}" '
          f'clip-path="url(#{cid})" href="data:image/jpeg;base64,{b}"/>')
