"""Static bold fonts for libass (ffmpeg's `ass` filter).

libass renders variable fonts at their default instance (DM Sans: 9pt Light),
so the subtitles would come out thin. This module writes a static Bold file
into a fonts dir that you pass to ffmpeg as `ass=...:fontsdir=<dir>`, with a
fixed family name so the ASS style can reference it reliably.

    from fonts import ensure_font
    fontsdir, family = ensure_font("akuity", "build/fonts")   # -> ("build/fonts", "DMSansVideo")
"""
import os
import shutil

FAMILY = {"akuity": "DMSansVideo", "house": "InterVideo", "cnla": "InterTightVideo"}
BUNDLED = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "fonts")
ROOTS = ["/usr/share/fonts", "/usr/local/share/fonts", os.path.expanduser("~/.fonts"),
         os.path.expanduser("~/.local/share/fonts"), os.path.expanduser("~/Library/Fonts"), "/Library/Fonts"]


def _find(pred):
    for root in ROOTS:
        for dp, _, files in os.walk(root):
            for n in files:
                if pred(n):
                    return os.path.join(dp, n)
    return None


def _rename(font, family):
    for rec in font["name"].names:
        if rec.nameID in (1, 16):
            rec.string = family
        elif rec.nameID in (2, 17):
            rec.string = "Bold"
        elif rec.nameID == 4:
            rec.string = f"{family} Bold"
        elif rec.nameID == 6:
            rec.string = f"{family}-Bold"


def ensure_font(brand, fontsdir):
    """Write <fontsdir>/<Family>-Bold.ttf for the brand; return (fontsdir, family)."""
    from fontTools.ttLib import TTFont
    os.makedirs(fontsdir, exist_ok=True)
    family = FAMILY[brand]
    out = os.path.join(fontsdir, f"{family}-Bold.ttf")
    if os.path.exists(out):
        return fontsdir, family
    if brand == "cnla":
        f = TTFont(os.path.join(BUNDLED, "InterTight-Bold.ttf"))   # bundled, OFL
    elif brand == "akuity":
        static = _find(lambda n: n in ("DMSans-Bold.ttf",))
        if static:
            f = TTFont(static)
        else:
            var = _find(lambda n: n.startswith("DMSans") and "Italic" not in n and n.endswith(".ttf"))
            if not var:
                raise SystemExit("DM Sans not installed: get it from fonts.google.com/specimen/DM+Sans")
            from fontTools.varLib import instancer
            f = TTFont(var)
            if "fvar" in f:
                axes = {a.axisTag for a in f["fvar"].axes}
                loc = {"wght": 700}
                if "opsz" in axes:
                    loc["opsz"] = 14
                f = instancer.instantiateVariableFont(f, loc)
    else:
        src = _find(lambda n: n in ("Inter-Bold.otf", "Inter-Bold.ttf"))
        if not src:
            raise SystemExit("Inter Bold not installed: get it from rsms.me/inter")
        f = TTFont(src)
        out = os.path.join(fontsdir, f"{family}-Bold" + os.path.splitext(src)[1])
    _rename(f, family)
    f.save(out)
    return fontsdir, family


if __name__ == "__main__":
    import sys
    print(ensure_font(sys.argv[1] if len(sys.argv) > 1 else "akuity", sys.argv[2] if len(sys.argv) > 2 else "fonts"))
