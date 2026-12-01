"""Helpers to anonymize and annotate product screenshots (see references/screenshots.md).

    import sys; sys.path.insert(0, "<skill dir>/scripts")
    from screenshot_tools import *
    im = load("shot.png")
    blur_text(im, (1062, 286, 1300, 307))                     # an email in a table cell
    replace_text(im, (1062, 309, 1148, 328), "203.0.113.42")  # an IP, redrawn in the UI font
    highlight(im, (1060, 344, 1240, 630))                     # orange box around what the caption names
    im.save("out/feature-name.png")

Coordinates are in the screenshot's own pixels. Find them by cropping and
zooming (crop + resize) and reading the crop, then verify every edit the same way.
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ORANGE = (240, 79, 37)  # AK Orange #F04F25; works for the house style too

_FONT_CANDIDATES = {
    "ui": ["Inter-Medium.otf", "Inter-Medium.ttf", "Inter-Regular.otf", "Inter-Regular.ttf"],
    "ui-regular": ["Inter-Regular.otf", "Inter-Regular.ttf"],
    "mono": ["DejaVuSansMono.ttf", "Menlo.ttc", "LiberationMono-Regular.ttf"],
}


def _find_font(kind):
    for root in ["/usr/share/fonts", "/usr/local/share/fonts", os.path.expanduser("~/Library/Fonts"),
                 "/Library/Fonts", "/System/Library/Fonts"]:
        for dp, _, files in os.walk(root):
            for n in _FONT_CANDIDATES[kind]:
                if n in files:
                    return os.path.join(dp, n)
    raise FileNotFoundError(f"no font for {kind!r}; install Inter / DejaVu Sans Mono")


def load(path):
    return Image.open(path).convert("RGB")


def _gray(im, box):
    return im.crop(box).convert("L")


def text_bbox(im, region, thr=25):
    """Tight box of the pixels that differ from the region's background (median)."""
    import numpy as np
    a = np.asarray(_gray(im, region)).astype(int)
    ys, xs = np.where(abs(a - np.median(a)) > thr)
    if len(xs) == 0:
        return None
    return (region[0] + xs.min(), region[1] + ys.min(), region[0] + xs.max(), region[1] + ys.max())


def segments(im, region, thr=25, gap=10):
    """Horizontal runs of text in a one-line region, split where the gap > `gap` px.
    Useful to pick e.g. the last segment (an instance name) in a table cell."""
    import numpy as np
    a = np.asarray(_gray(im, region)).astype(int)
    cols = (abs(a - np.median(a)) > thr).any(0)
    segs, start, last = [], None, None
    for i, v in enumerate(cols):
        if v:
            if start is None:
                start = i
            elif i - last > gap:
                segs.append((region[0] + start, region[0] + last))
                start = i
            last = i
    if start is not None:
        segs.append((region[0] + start, region[0] + last))
    return segs


def blur(im, box, pad=3, radius=6, passes=2):
    x0, y0, x1, y1 = [int(v) for v in box]
    b = (x0 - pad, y0 - pad, x1 + pad, y1 + pad)
    reg = im.crop(b)
    for _ in range(passes):
        reg = reg.filter(ImageFilter.GaussianBlur(radius))
    im.paste(reg, b[:2])


def blur_text(im, region, **kw):
    """Blur only the text inside `region` (tight box). Returns the box or None."""
    bb = text_bbox(im, region)
    if bb:
        blur(im, bb, **kw)
    return bb


def replace_text(im, region, new, size=13.5, kind="ui", color=None, underline=False):
    """Cover the text in `region` with its background and draw `new` at the same
    position. kind: 'ui' (Inter Medium, matches macOS UI weight), 'ui-regular',
    or 'mono' (for log/monospace columns: keep the same character count).
    Calibrate `size` so the new text width matches the original (font.getlength)."""
    bb = text_bbox(im, region)
    if bb is None:
        raise ValueError(f"no text found in {region}")
    if color is None:
        px = list(im.crop(bb).getdata())
        color = max(px, key=sum)
    bg = im.getpixel((bb[0] - 3, (bb[1] + bb[3]) // 2))
    d = ImageDraw.Draw(im)
    d.rectangle((bb[0] - 1, bb[1] - 1, bb[2] + 1, bb[3] + 1), fill=bg)
    f = ImageFont.truetype(_find_font(kind), size)
    if kind == "mono":
        d.text((bb[0], (bb[1] + bb[3]) / 2), new, font=f, fill=color, anchor="lm")
    else:
        d.text((bb[0], bb[1] - f.getbbox("hd")[1]), new, font=f, fill=color)
    w = f.getlength(new)
    if underline:
        d.line((bb[0], bb[3], bb[0] + w, bb[3]), fill=color, width=1)
    return bb, w


def highlight(im, box, color=ORANGE, width=4, pad=6, radius=8):
    """Rounded highlight rectangle around `box` (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    ImageDraw.Draw(im).rounded_rectangle((x0 - pad, y0 - pad, x1 + pad, y1 + pad),
                                         radius=radius, outline=color, width=width)


def zoom(im, box, factor=3, path="zoom.png"):
    """Save a magnified crop to check an edit (then open it with the Read tool)."""
    c = im.crop(box)
    c.resize((c.width * factor, c.height * factor)).save(path)
    return path
