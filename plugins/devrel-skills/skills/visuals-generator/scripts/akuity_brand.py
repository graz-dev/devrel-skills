"""Akuity brand layer for visuals.py.

Use it instead of `from visuals import *` when the visual is for Akuity
(blog, docs, website, Akuity-branded talks):

    import sys; sys.path.insert(0, "<skill dir>/scripts")
    from akuity_brand import *          # re-exports everything from visuals

What it changes, globally, for every Canvas you create after the import:
- font: DM Sans instead of Inter (SVG font-family + text metrics for fits());
- text colours: AK Black / muted slate instead of #000 / #1A1A1A / #555;
- background: flat white instead of the house grey->white gradient.

What it adds:
- the Akuity palette (AK_* constants, from akuity.io/press-kit);
- lucide(): Lucide outline icon in the Akuity website tile style;
- akuity_mark(): the official Akuity logomark (assets/logos/akuity-mark.svg).

See references/brand-akuity.md for when and how to use each colour.
"""
import os
import re
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import visuals as V  # noqa: E402
from visuals import *  # noqa: E402,F401,F403

SKILL_DIR = os.path.dirname(_HERE)
LUCIDE_DIR = os.path.join(SKILL_DIR, "assets", "icons", "lucide")
AKUITY_MARK = os.path.join(SKILL_DIR, "assets", "logos", "akuity-mark.svg")

# ------------------------------------------------------------------ palette
# Press kit colours (akuity.io/press-kit)
AK_PURPLE = "#614CF7"       # AK Purple: Akuity platform zone, its arrows/numbers/pills
AK_DARK = "#1B0C3B"         # AK Dark Purple: customer cluster accents, dark arrows
AK_ORANGE = "#F04F25"       # AK Orange: users, pipelines, workloads ("who connects")
AK_LOGO = "#4E3CDB"         # logo artwork + website icon stroke
AK_PURE_PURPLE = "#8028D3"  # AK Pure Purple: colourful gradient only
AK_TAN = "#FBD7B7"          # AK Tan: edge of orange-zone panels
AK_PALE_YELLOW = "#FDF3CF"
AK_GREY = "#FAFAFA"
AK_PALE_PURPLE = "#ECE9FE"  # Akuity panel fill, icon tile fill
AK_PALE_BLUE = "#C3D8F3"    # edge of cluster panels
AK_BLACK = "#0A101D"        # all text

# Derived tints (50% of the palette tint over white) and neutrals
TAN_TINT = "#FDEBDB"        # orange-zone panel fill
BLUE_TINT = "#E1ECF9"       # cluster panel fill
PURPLE_EDGE = "#C9C1FC"     # Akuity panel edge
AK_MUTED = "#4A5163"        # secondary text (subtitles, descriptions)

# ------------------------------------------------------------------ DM Sans
_DMSANS_NAMES = ["DMSans[opsz,wght].ttf", "DMSans-VariableFont_opsz,wght.ttf", "DMSans-Regular.ttf"]
_DMSANS_STATIC = {700: ["DMSans-Bold.ttf"], 600: ["DMSans-SemiBold.ttf"], 400: ["DMSans-Regular.ttf"]}
_cache = {}


def _find(names):
    for root in ["/usr/share/fonts", "/usr/local/share/fonts", os.path.expanduser("~/.fonts"),
                 os.path.expanduser("~/.local/share/fonts"), os.path.expanduser("~/Library/Fonts"),
                 "/Library/Fonts"]:
        for dp, _, files in os.walk(root):
            for n in names:
                if n in files:
                    return os.path.join(dp, n)
    return None


def _font(size, weight):
    """DM Sans metrics for text_width()/fits(). Falls back to visuals' Inter."""
    key = (size, weight)
    if key in _cache:
        return _cache[key]
    try:
        from PIL import ImageFont
    except ImportError:
        return None
    w = weight if weight in (400, 600, 700) else 400
    path = _find(_DMSANS_STATIC[w])
    f = None
    if path:
        f = ImageFont.truetype(path, size)
    else:
        path = _find(_DMSANS_NAMES)
        if path:
            f = ImageFont.truetype(path, size)
            try:
                f.set_variation_by_axes([14, w])  # axes: opsz, wght
            except Exception:
                pass
    if f is None:
        print("[akuity_brand] DM Sans not found: install it (fonts.google.com/specimen/DM+Sans); "
              "using Inter metrics meanwhile")
        f = _orig_font(size, weight)
    _cache[key] = f
    return f


_orig_font = V._font
V._font = _font

_orig_svg = V.Canvas.svg


def _svg(self):
    s = _orig_svg(self)
    s = s.replace('font-family="Inter, sans-serif"', 'font-family="DM Sans, sans-serif"')
    for old, new in [('"#000000"', AK_BLACK), ('"#000"', AK_BLACK), ('"#1A1A1A"', AK_BLACK),
                     ('"#111"', AK_BLACK), ('"#333"', AK_MUTED), ('"#555555"', AK_MUTED)]:
        s = s.replace(old, f'"{new}"')
    s = s.replace('<stop offset="0" stop-color="#F5F5F5"/>', '<stop offset="0" stop-color="#FFFFFF"/>')
    return s


V.Canvas.svg = _svg


# ------------------------------------------------------------------ icons
def lucide(c, name, x, y, size=84, stroke=AK_LOGO, tile=AK_PALE_PURPLE, tile_edge=AK_LOGO, pad=0.24):
    """Lucide outline icon in the Akuity website tile style: rounded square,
    AK Pale Purple fill, thin purple edge, purple 2px (at 24px) stroke.
    tile=None draws the bare icon. Bundled icons: assets/icons/lucide/.
    Need another one? Download it from lucide.dev (or `npm pack lucide-static`)
    into that folder; never hand-draw an icon."""
    path = os.path.join(LUCIDE_DIR, name + ".svg")
    if not os.path.exists(path):
        raise FileNotFoundError(f"Lucide icon '{name}' not bundled; add {name}.svg to {LUCIDE_DIR}")
    svg = open(path).read()
    body = svg[svg.index(">", svg.index("<svg")) + 1: svg.rindex("</svg>")]
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    if tile:
        c.add(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size * 0.2:.1f}" fill="{tile}" '
              f'stroke="{tile_edge}" stroke-width="1.5"/>')
    k = size * (1 - 2 * pad) / 24
    c.add(f'<g transform="translate({x + size * pad:.1f},{y + size * pad:.1f}) scale({k:.4f})" fill="none" '
          f'stroke="{stroke}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</g>')


def akuity_mark(c, x, y, h=52):
    """Official Akuity logomark (no wordmark). Returns its width.
    Brand rule: don't recreate the full logo by typing "Akuity" next to the
    mark; keep the mark separate (e.g. right-aligned in a panel header) or use
    the official full-logo SVG from the press kit if the user provides it."""
    paths = re.findall(r"<path[^>]*/>", open(AKUITY_MARK).read())
    k = h / 288
    c.add(f'<g transform="translate({x:.1f},{y:.1f}) scale({k:.4f})">' + "".join(paths) + "</g>")
    return 335 * k
