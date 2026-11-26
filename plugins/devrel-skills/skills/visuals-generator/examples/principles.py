import os
LOGOS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "logos")
OUT = os.environ.get("OUT_DIR", ".")
import math

W, H = 2000, 1500
CX, CY = 1000, 830
R_OUT, R_IN = 500, 440          # ring
R_MID = (R_OUT + R_IN) / 2
R_DISC = 418                    # inner grey disc
TIP = 6                         # chevron depth in degrees
GAP = 1.2                       # gap between segments in degrees

PURPLE = "#4E3DDA"
ORANGE = "#FF4B16"


def pt(r, deg):
    """deg measured clockwise from 12 o'clock."""
    a = math.radians(deg - 90)
    return CX + r * math.cos(a), CY + r * math.sin(a)


def seg(a0, a1):
    a0 += GAP / 2
    a1 -= GAP / 2
    o0, o1 = pt(R_OUT, a0), pt(R_OUT, a1)
    i0, i1 = pt(R_IN, a0), pt(R_IN, a1)
    tip = pt(R_MID, a1 + TIP)
    notch = pt(R_MID, a0 + TIP)
    f = lambda p: f"{p[0]:.1f},{p[1]:.1f}"
    return (f"M{f(o0)} A{R_OUT},{R_OUT} 0 0 1 {f(o1)} L{f(tip)} L{f(i1)} "
            f"A{R_IN},{R_IN} 0 0 0 {f(i0)} L{f(notch)} Z")


# (start, end, colour stops, label, description lines, label anchor side)
segments = [
    (270, 360, ("#3F2FD0", "#4E3DDA"), "Declarative", ["System state", "described as code"]),
    (0, 90,    ("#4E3DDA", "#6556E0"), "Versioned", ["History stored in Git"]),
    (90, 180,  ("#6556E0", "#8478E6"), "Continuously|Reconciled", ["Git always matches", "the cluster"]),
    (180, 270, ("#8478E6", "#A79EEE"), "Pulled", ["Changes applied by agents", "in the cluster, no manual steps"]),
]

# ---------- icons (white glyphs, drawn in a 0..100 box centred at 50,50) ----------
ICONS = {
    "Declarative": """
      <rect x="28" y="18" width="40" height="54" rx="5" fill="none" stroke="#fff" stroke-width="6"/>
      <line x1="37" y1="33" x2="59" y2="33" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
      <line x1="37" y1="45" x2="53" y2="45" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
      <circle cx="66" cy="68" r="15" fill="#FF4B16" stroke="#fff" stroke-width="4"/>
      <path d="M59 68 l5 5 l9 -10" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
    """,
    "Versioned": """
      <circle cx="34" cy="26" r="8" fill="none" stroke="#fff" stroke-width="6"/>
      <circle cx="34" cy="74" r="8" fill="none" stroke="#fff" stroke-width="6"/>
      <circle cx="68" cy="38" r="8" fill="none" stroke="#fff" stroke-width="6"/>
      <line x1="34" y1="34" x2="34" y2="66" stroke="#fff" stroke-width="6"/>
      <path d="M68 46 C68 62 34 56 34 66" fill="none" stroke="#fff" stroke-width="6"/>
    """,
    "Continuously Reconciled": """
      <path d="M24 50 a26 26 0 0 1 44 -18" fill="none" stroke="#fff" stroke-width="6.5" stroke-linecap="round"/>
      <path d="M58 24 l12 7 l-6 12" fill="none" stroke="#fff" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M76 50 a26 26 0 0 1 -44 18" fill="none" stroke="#fff" stroke-width="6.5" stroke-linecap="round"/>
      <path d="M42 76 l-12 -7 l6 -12" fill="none" stroke="#fff" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>
    """,
    "Pulled": """
      <path d="M30 56 a14 14 0 0 1 4 -27 a18 18 0 0 1 34 4 a12 12 0 0 1 -2 23" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="50" y1="44" x2="50" y2="80" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
      <path d="M39 70 l11 11 l11 -11" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
    """,
}

out = []
out.append(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter, sans-serif">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#F5F5F5"/><stop offset="0.45" stop-color="#FFFFFF"/>
  </linearGradient>
  <filter id="sh" x="-30%" y="-30%" width="160%" height="160%">
    <feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#000" flood-opacity="0.10"/>
  </filter>''')
for i, s in enumerate(segments):
    a0, a1 = s[0], s[1]
    p0, p1 = pt(R_MID, a0), pt(R_MID, a1)
    out.append(f'''  <linearGradient id="g{i}" gradientUnits="userSpaceOnUse" x1="{p0[0]:.0f}" y1="{p0[1]:.0f}" x2="{p1[0]:.0f}" y2="{p1[1]:.0f}">
    <stop offset="0" stop-color="{s[2][0]}"/><stop offset="1" stop-color="{s[2][1]}"/></linearGradient>''')
out.append('</defs>')
out.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')

# title
out.append(f'<text x="{CX}" y="150" text-anchor="middle" font-size="64" font-weight="700" fill="#000">GitOps Core Principles</text>')

# grey disc with quadrant dividers
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R_DISC}" fill="#F2F2F2"/>')
out.append(f'<line x1="{CX - R_DISC}" y1="{CY}" x2="{CX + R_DISC}" y2="{CY}" stroke="#fff" stroke-width="10"/>')
out.append(f'<line x1="{CX}" y1="{CY - R_DISC}" x2="{CX}" y2="{CY + R_DISC}" stroke="#fff" stroke-width="10"/>')

# ring segments
for i, s in enumerate(segments):
    out.append(f'<path d="{seg(s[0], s[1])}" fill="url(#g{i})"/>')

# icons + connector dots + labels
for i, (a0, a1, _, label, desc) in enumerate(segments):
    mid = (a0 + a1) / 2
    ix, iy = pt(255, mid)
    out.append(f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="78" fill="#fff" filter="url(#sh)"/>')
    out.append(f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="54" fill="{PURPLE}"/>')
    out.append(f'<g transform="translate({ix - 40:.1f},{iy - 40:.1f}) scale(0.8)">{ICONS[label.replace("|", " ")]}</g>')

    # connector: dot on ring -> thin line outwards -> label
    dx, dy = pt(R_MID, mid)
    ex, ey = pt(R_OUT + 70, mid)
    out.append(f'<line x1="{dx:.1f}" y1="{dy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{PURPLE}" stroke-width="3"/>')
    out.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="9" fill="#fff"/>')
    out.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="8" fill="{PURPLE}"/>')

    right = ex > CX
    anchor = "start" if right else "end"
    tx = ex + (22 if right else -22)
    top = ey < CY
    heads = label.split("|")
    lines = [(h, 44, 700, "#000") for h in heads] + [(d, 34, 400, "#1a1a1a") for d in desc]
    lh = [52] * (len(heads) - 1) + [56] + [44] * len(desc)
    total = sum(lh)
    y = ey - total + 30 if top else ey + 14
    for (t, fs, fw, col), h in zip(lines, lh):
        out.append(f'<text x="{tx:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{fs}" font-weight="{fw}" fill="{col}">{t}</text>')
        y += h

# centre: Git mark
out.append(f'<circle cx="{CX}" cy="{CY}" r="150" fill="#fff" filter="url(#sh)"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="150" fill="none" stroke="#E6E6E6" stroke-width="2"/>')
GIT_PATH = ("M90.156 41.965 50.036 1.848a5.918 5.918 0 0 0-8.372 0l-8.33 8.332 10.566 10.566a7.03 7.03 0 0 1 7.23 1.684 "
            "7.034 7.034 0 0 1 1.669 7.277l10.187 10.184a7.028 7.028 0 0 1 7.278 1.672 7.04 7.04 0 0 1 0 9.957 7.05 7.05 0 0 1-9.965 0 "
            "7.044 7.044 0 0 1-1.528-7.66l-9.5-9.497V59.36a7.04 7.04 0 0 1 1.86 11.29 7.04 7.04 0 0 1-9.957 0 7.04 7.04 0 0 1 0-9.958 "
            "7.06 7.06 0 0 1 2.304-1.539V33.926a7.049 7.049 0 0 1-3.82-9.234L29.242 14.272 1.73 41.777a5.925 5.925 0 0 0 0 8.371"
            "L41.852 90.27a5.925 5.925 0 0 0 8.37 0l39.934-39.934a5.925 5.925 0 0 0 0-8.371")
git = f'<g transform="translate({CX - 92},{CY - 92}) scale(2)"><path d="{GIT_PATH}" fill="{ORANGE}"/></g>'
out.append(git)

out.append('</svg>')
open(os.path.join(OUT, 'gitops-core-principles.svg'), 'w').write("\n".join(out))
print("ok")
