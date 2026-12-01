"""Helpers for picking a clip and measuring the source layout.

    python3 tools.py words  <words.json> <start> <end>     # words with timestamps, to set exact cut points
    python3 tools.py frames <video> <out-dir> <t1> [t2 ...] # full-res PNG frames at those times (+ 960px previews)
    python3 tools.py boxes  <frame.png> [--min 200]         # rectangles (webcam tiles, slide) on a flat background

`boxes` assumes the webinar platform draws tiles on a uniform background (the
usual Zoom/ON24/StreamYard look). It prints x, y, w, h for each tile, biggest
first. Check them on the preview before using them as crops, and always pull a
frame from the middle and the end of the clip too: layouts change when a
second speaker joins or the slides stop.
"""
import json
import os
import subprocess
import sys


def words(path, a, b):
    w = json.load(open(path))
    sel = [x for x in w if a <= x[0] <= b]
    print(" ".join(f"{x[2]}@{x[0]:.2f}" for x in sel))


def frames(video, out, ts):
    os.makedirs(out, exist_ok=True)
    for t in ts:
        p = os.path.join(out, f"frame_{float(t):.1f}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", p], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-vf", "scale=960:-1",
                        p.replace(".png", "_preview.jpg")], check=True)
        print(p)


def boxes(png, min_side=200):
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(png).convert("RGB")).astype(int)
    h, w, _ = a.shape
    # background may be a gradient: model it per pixel from a heavy blur of the
    # frame border inwards (median of left/right edge columns, blended along x)
    left = np.median(a[:, :12], axis=1)          # (h, 3)
    right = np.median(a[:, -12:], axis=1)
    t = np.linspace(0, 1, w)[None, :, None]
    bgimg = left[:, None, :] * (1 - t) + right[:, None, :] * t
    fg = np.abs(a - bgimg).sum(axis=2) > 120
    bg = np.median(np.concatenate([left, right]), axis=0).astype(int)
    try:
        from scipy import ndimage
    except ImportError:
        sys.exit("pip install scipy")
    fg = ndimage.binary_opening(fg, iterations=2)
    lab, n = ndimage.label(fg)
    out = []
    for sl in ndimage.find_objects(lab):
        ys, xs = sl
        bw, bh = xs.stop - xs.start, ys.stop - ys.start
        if bw >= min_side and bh >= min_side:
            out.append((bw * bh, xs.start, ys.start, bw, bh))
    print(f"frame {w}x{h}, background ~ #{bg[0]:02x}{bg[1]:02x}{bg[2]:02x}")
    for _, x, y, bw, bh in sorted(out, reverse=True):
        print(f"x={x} y={y} w={bw} h={bh}   aspect {bw / bh:.2f}")
    print("Inset each crop by 2-4 px so the tile border/rounded corner doesn't show.")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "words":
        words(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif cmd == "frames":
        frames(sys.argv[2], sys.argv[3], sys.argv[4:])
    elif cmd == "boxes":
        boxes(sys.argv[2], int(sys.argv[4]) if len(sys.argv) > 4 else 200)
    else:
        print(__doc__)
