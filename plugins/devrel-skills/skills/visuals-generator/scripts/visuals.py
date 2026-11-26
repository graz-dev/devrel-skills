"""
visuals.py: building blocks for article visuals in the house style.

Import it from a per-asset generator script:

    import sys; sys.path.insert(0, "<skill-dir>/scripts")
    from visuals import *

    c = Canvas(2000, 1200)
    c.panel(200, 60, 1600, 600, tint=LAV, bar=PURPLE, edge=LAV_EDGE, title="KARGO")
    c.card(...)
    c.save("out/my-visual.svg")      # writes SVG
    render("out/my-visual.svg")      # writes PNG next to it

Every helper only appends SVG strings. Text is XML-escaped automatically
(a raw "&" breaks the whole SVG). `fits()` / `text_width()` measure text
with the real Inter font so overflow can be caught before rendering.
"""
import base64
import math
import os
import shutil
import subprocess
from xml.sax.saxutils import escape

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGOS = os.path.join(SKILL_DIR, "assets", "logos")

# ----------------------------------------------------------------- palette
ORANGE = "#FF4B16"     # primary warm accent (Argo CD, Git, "source" side)
ORANGE_D = "#EA5D0B"   # panel header bar on peach panels
PURPLE = "#4E3DDA"     # primary cool accent (Kargo, agents, "target" side)
PURPLE_L = "#8478E6"   # secondary purple, lighter steps in a sequence
LAVENDER = "#A79EEE"   # lightest purple, gradient end
TEAL = "#629FAA"       # third accent, only when a 3rd category is needed
PEACH = "#FCEBE3"      # orange tint panel
PEACH_EDGE = "#F6B9A1"
LAV = "#EAE7FA"        # purple tint panel
LAV_EDGE = "#BDB5F2"
TEAL_TINT = "#D8E7EA"
TEAL_EDGE = "#B9D3D8"
GREY = "#F2F2F2"       # neutral container / icon circle
BORDER = "#D1D1D1"
INK = "#000000"
TEXT = "#1A1A1A"
MUTED = "#555555"
GREEN = "#14B37D"      # pro / plus
RED = "#E3185B"        # con / minus

GIT_PATH = (
    "M90.156 41.965 50.036 1.848a5.918 5.918 0 0 0-8.372 0l-8.33 8.332 10.566 10.566a7.03 7.03 0 0 1 7.23 1.684 "
    "7.034 7.034 0 0 1 1.669 7.277l10.187 10.184a7.028 7.028 0 0 1 7.278 1.672 7.04 7.04 0 0 1 0 9.957 7.05 7.05 0 0 1-9.965 0 "
    "7.044 7.044 0 0 1-1.528-7.66l-9.5-9.497V59.36a7.04 7.04 0 0 1 1.86 11.29 7.04 7.04 0 0 1-9.957 0 7.04 7.04 0 0 1 0-9.958 "
    "7.06 7.06 0 0 1 2.304-1.539V33.926a7.049 7.049 0 0 1-3.82-9.234L29.242 14.272 1.73 41.777a5.925 5.925 0 0 0 0 8.371"
    "L41.852 90.27a5.925 5.925 0 0 0 8.37 0l39.934-39.934a5.925 5.925 0 0 0 0-8.371"
)  # official Git logomark, 92x92 box. Never redraw it by hand.

# ------------------------------------------------------------ text metrics
_FONTS = {}


def _font(size, weight):
    try:
        from PIL import ImageFont
    except ImportError:
        return None
    key = (size, weight)
    if key in _FONTS:
        return _FONTS[key]
    names = {700: ["Inter-Bold.otf", "Inter-Bold.ttf"], 600: ["Inter-SemiBold.otf", "Inter-SemiBold.ttf"],
             400: ["Inter-Regular.otf", "Inter-Regular.ttf"]}[weight if weight in (400, 600, 700) else 400]
    for root in ["/usr/share/fonts", "/usr/local/share/fonts", os.path.expanduser("~/.fonts"),
                 os.path.expanduser("~/Library/Fonts"), "/Library/Fonts"]:
        for dp, _, files in os.walk(root):
            for n in names:
                if n in files:
                    _FONTS[key] = ImageFont.truetype(os.path.join(dp, n), size)
                    return _FONTS[key]
    _FONTS[key] = None
    return None


def text_width(text, size, weight=400, letter_spacing=0):
    """Rendered width in px using Inter if available, else a safe estimate."""
    f = _font(size, weight)
    if f is not None:
        w = f.getlength(text)
    else:
        w = len(text) * size * (0.58 if weight >= 600 else 0.53)
    return w + letter_spacing * max(len(text) - 1, 0)


def fits(text, size, max_w, weight=400, letter_spacing=0, label=""):
    """Return True if text fits; print a warning otherwise (use before render)."""
    w = text_width(text, size, weight, letter_spacing)
    if w > max_w:
        print(f"[overflow] {label or text!r}: {w:.0f}px > {max_w:.0f}px")
        return False
    return True


# ------------------------------------------------------------------ canvas
class Canvas:
    def __init__(self, w, h, bg=True):
        self.w, self.h = w, h
        self.parts = []
        self.defs = [
            '<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F5F5F5"/>'
            '<stop offset="0.4" stop-color="#FFFFFF"/></linearGradient>',
            '<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="5" '
            'stdDeviation="8" flood-color="#000" flood-opacity="0.08"/></filter>',
        ]
        self._gid = 0
        self.bg = bg

    # -- low level
    def add(self, s):
        self.parts.append(s)

    def gradient(self, stops, x1=0, y1=0, x2=1, y2=0, user=None):
        """Linear gradient; returns 'url(#id)'. user=(x1,y1,x2,y2) for userSpaceOnUse."""
        self._gid += 1
        gid = f"g{self._gid}"
        st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
        if user:
            a = f'gradientUnits="userSpaceOnUse" x1="{user[0]}" y1="{user[1]}" x2="{user[2]}" y2="{user[3]}"'
        else:
            a = f'x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"'
        self.defs.append(f'<linearGradient id="{gid}" {a}>{st}</linearGradient>')
        return f"url(#{gid})"

    def marker(self, color):
        self._gid += 1
        mid = f"m{self._gid}"
        self.defs.append(f'<marker id="{mid}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" '
                         f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="{color}"/></marker>')
        return f"url(#{mid})"

    def text(self, x, y, s, size=30, weight=400, fill=INK, anchor="start", spacing=0, max_w=None):
        if max_w:
            fits(s, size, max_w, weight, spacing)
        ls = f' letter-spacing="{spacing}"' if spacing else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
                 f'font-weight="{weight}" fill="{fill}"{ls}>{escape(s)}</text>')

    def lines(self, x, y, lines, size=30, weight=400, fill=TEXT, anchor="middle", lh=None, max_w=None):
        lh = lh or round(size * 1.25)
        for i, s in enumerate(lines):
            self.text(x, y + i * lh, s, size, weight, fill, anchor, max_w=max_w)

    def rich(self, x, y, bold, rest, size=34, anchor="middle"):
        """'Bold lead:' + regular continuation on one line."""
        self.add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}"><tspan font-weight="700">'
                 f'{escape(bold)}</tspan> {escape(rest)}</text>')

    # -- images / logos
    def image(self, path, x, y, w=None, h=None):
        from PIL import Image
        im = Image.open(path)
        if w and not h:
            h = w * im.size[1] / im.size[0]
        if h and not w:
            w = h * im.size[0] / im.size[1]
        mime = "image/png" if path.lower().endswith(".png") else "image/jpeg"
        b = base64.b64encode(open(path, "rb").read()).decode()
        self.add(f'<image x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" href="data:{mime};base64,{b}"/>')
        return w, h

    def logo(self, name, x, y, w=None, h=None):
        """Bundled logo by file stem: kubernetes, kargo-mascot, argocd-mascot."""
        return self.image(os.path.join(LOGOS, name + ".png"), x, y, w, h)

    def git_logo(self, x, y, size=92, color=ORANGE):
        self.add(f'<g transform="translate({x:.1f},{y:.1f}) scale({size/92:.4f})"><path d="{GIT_PATH}" fill="{color}"/></g>')

    # -- containers
    def panel(self, x, y, w, h, tint=LAV, bar=PURPLE, edge=LAV_EDGE, title=None, title_x=None, radius=28,
              title_size=34, spacing=7):
        """Tinted panel with thick top bar and rounded bottom corners (ref: promotion stack)."""
        r = radius
        self.add(f'<path d="M{x},{y} h{w} v{h-r} a{r},{r} 0 0 1 -{r},{r} h{-(w-2*r)} a{r},{r} 0 0 1 -{r},-{r} Z" '
                 f'fill="{tint}" stroke="{edge}" stroke-width="2"/>')
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="18" fill="{bar}"/>')
        if title:
            self.text(title_x or x + 50, y + 82, title, title_size, 700, INK, spacing=spacing)

    def frame(self, x, y, w, h, tab_title=None, tab_sub=None, tab_w=360):
        """White outer frame + grey inner panel + white tab top-left (ref: Kargo flow)."""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="40" fill="#fff" stroke="#E2E2E2" stroke-width="4"/>')
        self.add(f'<rect x="{x+30}" y="{y+30}" width="{w-60}" height="{h-60}" rx="14" fill="{GREY}"/>')
        if tab_title:
            th = 140 if tab_sub else 100
            self.add(f'<rect x="{x+30}" y="{y+30}" width="{tab_w}" height="{th}" rx="14" fill="#fff"/>')
            self.text(x + 80, y + 94, tab_title, 38, 700, spacing=8)
            if tab_sub:  # subtitle always UNDER the tab title, never inline
                self.text(x + 80, y + 136, tab_sub, 27, 400, "#333")

    def card(self, x, y, w, h, edge=BORDER, fill="#fff", radius=10, shadow=True):
        f = ' filter="url(#sh)"' if shadow else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{edge}" stroke-width="2"{f}/>')

    def header_card(self, x, y, w, h, header, header_fill, edge, title, desc, desc_size=27):
        """Card with coloured header band, big title, divider, 1-2 line description."""
        self.card(x, y, w, h, edge)
        self.add(f'<path d="M{x},{y+10} a10,10 0 0 1 10,-10 h{w-20} a10,10 0 0 1 10,10 v62 h{-w} Z" fill="{header_fill}"/>')
        self.text(x + w / 2, y + 45, header, 27, 700, "#fff", "middle", max_w=w - 30)
        self.text(x + w / 2, y + 140, title, 38, 700, INK, "middle", max_w=w - 40)
        self.add(f'<line x1="{x+30}" y1="{y+170}" x2="{x+w-30}" y2="{y+170}" stroke="{edge}" stroke-opacity="0.5" stroke-width="2"/>')
        self.lines(x + w / 2, y + 215, desc, desc_size, 400, TEXT, "middle", lh=36, max_w=w - 40)

    def step_card(self, x, y, w, h, n, title, desc, color):
        """Numbered step card: outline number circle, title, divider, description."""
        self.card(x, y, w, h, color)
        self.number(x + 62, y + 72, n, color, r=32, size=36)
        self.text(x + 118, y + 84, title, 33, 700, max_w=w - 130)
        self.add(f'<line x1="{x+32}" y1="{y+128}" x2="{x+w-32}" y2="{y+128}" stroke="{color}" stroke-opacity="0.45" stroke-width="2"/>')
        self.lines(x + w / 2, y + 176, desc, 30, 400, TEXT, "middle", lh=38, max_w=w - 40)

    def column_card(self, x, y, w, h, n, title, color, tint, edge, inner_h=340, connector=True):
        """Ref 'three columns': number on top + connector, tinted header area, white inner box,
        colour bar with white dot. Returns (inner_box_xywh, list_start_y)."""
        if connector:
            self.number(x + 110, y - 105, n, color, r=44, size=54, stroke=5)
            self.add(f'<line x1="{x+110}" y1="{y-61}" x2="{x+110}" y2="{y+22}" stroke="{color}" stroke-width="3"/>')
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{edge}" stroke-width="2" filter="url(#sh)"/>')
        tint_h = 160 + inner_h + 40
        self.add(f'<rect x="{x}" y="{y+40}" width="{w}" height="{tint_h-40}" fill="{tint}"/>')
        if connector:
            self.add(f'<circle cx="{x+110}" cy="{y+22}" r="7" fill="{color}"/>')
        self.text(x + w / 2, y + 118, title, 44, 700, INK, "middle", max_w=w - 60)
        self.add(f'<rect x="{x+30}" y="{y+160}" width="{w-60}" height="{inner_h}" rx="6" fill="#fff"/>')
        self.add(f'<rect x="{x}" y="{y+tint_h}" width="{w}" height="36" fill="{color}"/>')
        self.add(f'<circle cx="{x+w-50}" cy="{y+tint_h+18}" r="12" fill="#fff"/>')
        return (x + 30, y + 160, w - 60, inner_h), y + tint_h + 110

    # -- small elements
    def number(self, cx, cy, n, color, r=32, size=36, stroke=4):
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{color}" stroke-width="{stroke}"/>')
        self.text(cx, cy + size * 0.36, str(n), size, 700, color, "middle")

    def icon_circle(self, cx, cy, r=54, fill=PURPLE, halo=True):
        """Filled accent circle (put a white glyph on top). halo=white ring + shadow."""
        if halo:
            self.add(f'<circle cx="{cx}" cy="{cy}" r="{r+24}" fill="#fff" filter="url(#sh)"/>')
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>')

    def grey_node(self, cx, cy, r=78):
        """Grey source circle (ref: Docker / Git circles)."""
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GREY}"/>')

    def white_node(self, cx, cy, r=46):
        """White circle sitting on an arrow (registry, config repo...)."""
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{BORDER}" stroke-width="3" filter="url(#sh)"/>')

    def chip(self, x, y, label, color, tint):
        w = text_width(label, 25, 600) + 26
        self.add(f'<rect x="{x}" y="{y-24}" width="{w:.0f}" height="46" rx="8" fill="{tint}" stroke="{color}" stroke-width="2"/>')
        self.text(x + w / 2, y + 8, label, 25, 600, color, "middle")
        return w

    def pill(self, cx, y, label, color, dashed=True, size=25):
        w = text_width(label, size, 700) + 50
        d = ' stroke-dasharray="7 6"' if dashed else ""
        self.add(f'<rect x="{cx-w/2:.0f}" y="{y}" width="{w:.0f}" height="50" rx="25" fill="#fff" stroke="{color}" stroke-width="2"{d}/>')
        self.text(cx, y + 34, label, size, 700, color, "middle")

    def pro_con(self, x, y, plus, lines, size=30):
        col = GREEN if plus else RED
        self.add(f'<circle cx="{x}" cy="{y}" r="19" fill="{col}"/>')
        self.add(f'<rect x="{x-10}" y="{y-3}" width="20" height="6" rx="1" fill="#fff"/>')
        if plus:
            self.add(f'<rect x="{x-3}" y="{y-10}" width="6" height="20" rx="1" fill="#fff"/>')
        self.lines(x + 40, y + 10, lines, size, 400, "#111", "start", lh=36)
        return 70 + 36 * (len(lines) - 1)

    def check(self, cx, cy, color=TEAL, r=22):
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>')
        self.add(f'<path d="M{cx-10},{cy} l7,7 l13,-14" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')

    # -- arrows & connectors
    def bar_arrow(self, x1, y1, x2, y2, fill=PURPLE, t=34, head=40, flare=16):
        """Thick bar arrow, horizontal or vertical (ref style). fill may be a gradient url."""
        if abs(y2 - y1) < 1:  # horizontal
            d = 1 if x2 > x1 else -1
            xb = x2 - d * head
            p = (f"M{x1},{y1-t/2} L{xb},{y1-t/2} L{xb},{y1-t/2-flare} L{x2},{y1} L{xb},{y1+t/2+flare} "
                 f"L{xb},{y1+t/2} L{x1},{y1+t/2} Z")
        else:  # vertical
            d = 1 if y2 > y1 else -1
            yb = y2 - d * head
            p = (f"M{x1-t/2},{y1} L{x1-t/2},{yb} L{x1-t/2-flare},{yb} L{x1},{y2} L{x1+t/2+flare},{yb} "
                 f"L{x1+t/2},{yb} L{x1+t/2},{y1} Z")
        self.add(f'<path d="{p}" fill="{fill}"/>')

    def elbow(self, points, color=PURPLE_L, dashed=True, width=4, arrow=True):
        """Orthogonal (squared) connector through points [(x,y),...]. Never use curves
        for annotation/feedback connectors."""
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points)
        da = ' stroke-dasharray="10 8"' if dashed else ""
        m = f' marker-end="{self.marker(color)}"' if arrow else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{da} stroke-linejoin="round"{m}/>')

    def source_curve(self, x1, y1, x2, y2, stroke, width=18):
        """Smooth S-curve from a source node into a box (ref: Docker/Git inputs). Only for inputs."""
        mx = (x1 + x2) / 2
        self.add(f'<path d="M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}" fill="none" stroke="{stroke}" stroke-width="{width}"/>')

    def leader(self, x1, y1, x2, y2, color=PURPLE):
        """Thin label leader with dot ends (ref: numbered connectors)."""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="3"/>')
        self.add(f'<circle cx="{x1}" cy="{y1}" r="9" fill="#fff"/><circle cx="{x2}" cy="{y2}" r="8" fill="{color}"/>')

    def bracket(self, x1, x2, y, color, label, sub=None):
        """Scope bracket under a row: shows what a concept covers."""
        self.add(f'<path d="M{x1},{y-22} v22 h{x2-x1} v-22" fill="none" stroke="{color}" stroke-width="4" stroke-linejoin="round"/>')
        m = (x1 + x2) / 2
        self.add(f'<line x1="{m}" y1="{y}" x2="{m}" y2="{y+18}" stroke="{color}" stroke-width="4"/>')
        self.text(m, y + 58, label, 30, 700, color, "middle", spacing=5)
        if sub:
            self.text(m, y + 96, sub, 26, 400, "#333", "middle")

    # -- output
    def svg(self):
        bg = f'<rect width="{self.w}" height="{self.h}" fill="url(#bg)"/>' if self.bg else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" font-family="Inter, sans-serif">\n<defs>{"".join(self.defs)}</defs>\n'
                f'{bg}\n' + "\n".join(self.parts) + "\n</svg>")

    def save(self, path):
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        open(path, "w").write(self.svg())
        return path


def polar(cx, cy, r, deg):
    """Point on a circle, deg clockwise from 12 o'clock."""
    a = math.radians(deg - 90)
    return cx + r * math.cos(a), cy + r * math.sin(a)


# ------------------------------------------------------------------ render
def render(svg_path, png_path=None, width=None, height=None):
    """SVG -> PNG at 1x (canvas is already ~2000px wide). Tries Chrome, then cairosvg."""
    import re
    png_path = png_path or os.path.splitext(svg_path)[0] + ".png"
    head = open(svg_path).read(400)
    width = width or int(re.search(r'width="(\d+)"', head).group(1))
    height = height or int(re.search(r'height="(\d+)"', head).group(1))
    for exe in ["google-chrome", "chromium", "chromium-browser", "chrome",
                "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]:
        if shutil.which(exe) or os.path.exists(exe):
            subprocess.run([exe, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                            f"--window-size={width},{height}", f"--screenshot={os.path.abspath(png_path)}",
                            os.path.abspath(svg_path)], capture_output=True, timeout=120)
            if os.path.exists(png_path):
                return png_path
    try:
        import cairosvg  # pip install cairosvg  (fonts must be installed system-wide)
        cairosvg.svg2png(url=svg_path, write_to=png_path, output_width=width, output_height=height)
        return png_path
    except ImportError:
        raise RuntimeError("No renderer: install Chrome/Chromium or `pip install cairosvg`.")


def crop(png_path, box, out, zoom=1):
    """Crop a region (x0,y0,x1,y1) for close inspection of collisions."""
    from PIL import Image
    im = Image.open(png_path).crop(box)
    if zoom != 1:
        im = im.resize((int(im.width * zoom), int(im.height * zoom)))
    im.save(out)
    return out
