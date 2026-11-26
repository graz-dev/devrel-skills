import os
LOGOS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "logos")
OUT = os.environ.get("OUT_DIR", ".")
W, H = 2000, 1590
ORANGE, ORANGE_D = "#FF4B16", "#EA5D0B"
PURPLE = "#4E3DDA"
PEACH, LAV = "#FCEBE3", "#EAE7FA"
GREY, BORDER = "#F2F2F2", "#D1D1D1"

GIT_PATH = ("M90.156 41.965 50.036 1.848a5.918 5.918 0 0 0-8.372 0l-8.33 8.332 10.566 10.566a7.03 7.03 0 0 1 7.23 1.684 "
            "7.034 7.034 0 0 1 1.669 7.277l10.187 10.184a7.028 7.028 0 0 1 7.278 1.672 7.04 7.04 0 0 1 0 9.957 7.05 7.05 0 0 1-9.965 0 "
            "7.044 7.044 0 0 1-1.528-7.66l-9.5-9.497V59.36a7.04 7.04 0 0 1 1.86 11.29 7.04 7.04 0 0 1-9.957 0 7.04 7.04 0 0 1 0-9.958 "
            "7.06 7.06 0 0 1 2.304-1.539V33.926a7.049 7.049 0 0 1-3.82-9.234L29.242 14.272 1.73 41.777a5.925 5.925 0 0 0 0 8.371"
            "L41.852 90.27a5.925 5.925 0 0 0 8.37 0l39.934-39.934a5.925 5.925 0 0 0 0-8.371")

o = []
A = o.append
A(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter, sans-serif">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F5F5F5"/><stop offset="0.4" stop-color="#FFFFFF"/></linearGradient>
  <linearGradient id="src" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ORANGE}"/><stop offset="1" stop-color="#C4366A"/></linearGradient>
  <linearGradient id="down" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ORANGE}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient>
  <filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-color="#000" flood-opacity="0.08"/></filter>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<text x="{W/2}" y="130" text-anchor="middle" font-size="62" font-weight="700">The GitOps Workflow on Kubernetes</text>''')


def panel(x, y, w, h, fill, bar, edge, title, logo=False):
    A(f'<path d="M{x},{y} h{w} v{h-18} a18,18 0 0 1 -18,18 h{-(w-36)} a18,18 0 0 1 -18,-18 Z" fill="{fill}" stroke="{edge}" stroke-width="2"/>')
    A(f'<rect x="{x}" y="{y}" width="{w}" height="18" fill="{bar}"/>')
    A(f'<text x="{x+50}" y="{y+82}" font-size="34" font-weight="700" letter-spacing="7" fill="#000">{title}</text>')
    if logo:
        A(f'<g transform="translate({x+50+len(title)*31+10},{y+52}) scale(0.4)"><path d="{GIT_PATH}" fill="{ORANGE}"/></g>')


def card(x, y, w, h, n, title, desc, col):
    A(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{col}" stroke-width="2" filter="url(#sh)"/>')
    A(f'<circle cx="{x+62}" cy="{y+72}" r="32" fill="#fff" stroke="{col}" stroke-width="4"/>')
    A(f'<text x="{x+62}" y="{y+85}" text-anchor="middle" font-size="36" font-weight="700" fill="{col}">{n}</text>')
    A(f'<text x="{x+118}" y="{y+84}" font-size="33" font-weight="700" fill="#000">{title}</text>')
    A(f'<line x1="{x+32}" y1="{y+128}" x2="{x+w-32}" y2="{y+128}" stroke="{col}" stroke-opacity="0.45" stroke-width="2"/>')
    for i, d in enumerate(desc):
        A(f'<text x="{x+w/2}" y="{y+176+i*38}" text-anchor="middle" font-size="30" fill="#1a1a1a">{d}</text>')


def harrow(x1, x2, y, col, t=34, head=40, label=None, lab_y=None):
    """Thick bar arrow, pointing from x1 to x2."""
    d = 1 if x2 > x1 else -1
    xb = x2 - d * head
    A(f'<path d="M{x1},{y-t/2} L{xb},{y-t/2} L{xb},{y-t/2-16} L{x2},{y} L{xb},{y+t/2+16} L{xb},{y+t/2} L{x1},{y+t/2} Z" fill="{col}"/>')
    if label:
        A(f'<text x="{(x1+x2)/2}" y="{lab_y or y-40}" text-anchor="middle" font-size="30" font-weight="700" fill="#000">{label}</text>')


# ---------------- Git panel (steps 1-3) ----------------
CW, CH = 420, 260
GX, GY = 370, 240
panel(GX, GY, 1560, 430, PEACH, ORANGE_D, "#F6B9A1", "GIT", logo=True)
cy = GY + 130
xs = [420, 950, 1480]
steps = [("1", "Pull request", ["Change to manifests,", "from a dev or CI"]),
         ("2", "Review &amp; checks", ["Render, schema,", "and policy checks"]),
         ("3", "Merge", ["The commit becomes", "the desired state"])]
for x, (n, t, d) in zip(xs, steps):
    card(x, cy, CW, CH, n, t, d, ORANGE)
harrow(xs[0] + CW, xs[1], cy + CH / 2, ORANGE)
harrow(xs[1] + CW, xs[2], cy + CH / 2, ORANGE)

# ---------------- sources ----------------
def person(cx, cy):
    return (f'<circle cx="{cx}" cy="{cy-16}" r="17" fill="none" stroke="{ORANGE}" stroke-width="7"/>'
            f'<path d="M{cx-32},{cy+34} a32,28 0 0 1 64,0" fill="none" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round"/>')

def gear(cx, cy):
    s = f'<circle cx="{cx}" cy="{cy}" r="22" fill="none" stroke="{ORANGE}" stroke-width="7"/><circle cx="{cx}" cy="{cy}" r="6" fill="{ORANGE}"/>'
    for a in range(0, 360, 45):
        s += f'<rect x="{cx-6}" y="{cy-38}" width="12" height="14" rx="2" fill="{ORANGE}" transform="rotate({a} {cx} {cy})"/>'
    return s

srcs = [(185, 380, "Developer", person), (185, 690, "CI pipeline", gear)]
for sx, sy, lab, ic in srcs:
    A(f'<circle cx="{sx}" cy="{sy}" r="78" fill="{GREY}"/>')
    A(ic(sx, sy))
    A(f'<text x="{sx}" y="{sy+125}" text-anchor="middle" font-size="32" font-weight="700">{lab}</text>')
tx, ty = xs[0], cy + CH / 2
A(f'<path d="M263,380 C340,380 340,{ty-30} {tx},{ty-30}" fill="none" stroke="url(#src)" stroke-width="18"/>')
A(f'<path d="M263,690 C340,690 340,{ty+30} {tx},{ty+30}" fill="none" stroke="url(#src)" stroke-width="18"/>')

# ---------------- Agent panel (steps 4-5) ----------------
AX, AY = 1400, 790
panel(AX, AY, 530, 730, LAV, PURPLE, "#BDB5F2", "GITOPS AGENT")
c4y, c5y = AY + 130, AY + 130 + CH + 30
card(xs[2], c4y, CW, CH, "4", "Agent sync", ["Poll or webhook,", "apply what changed"], PURPLE)
card(xs[2], c5y, CW, CH, "5", "Status", ["Sync status and", "resource health"], PURPLE)

# commit arrow: Git -> agent
ax = xs[2] + CW - 70
A(f'<path d="M{ax-17},{cy+CH} L{ax+17},{cy+CH} L{ax+17},{c4y-44} L{ax+34},{c4y-44} L{ax},{c4y} L{ax-34},{c4y-44} L{ax-17},{c4y-44} Z" fill="url(#down)"/>')
A(f'<text x="{ax-40}" y="{cy+CH+90}" text-anchor="end" font-size="30" font-weight="700">New commit</text>')

# ---------------- Cluster ----------------
KX, KY, KW = 110, c4y, 520
KH = c5y + CH - c4y
A(f'<rect x="{KX}" y="{KY}" width="{KW}" height="{KH}" rx="12" fill="{GREY}" stroke="{BORDER}" stroke-width="2"/>')
kcx, kcy = KX + KW / 2, KY + KH / 2 - 60
import base64
from PIL import Image as _I
_im = _I.open(os.path.join(LOGOS, "kubernetes.png"))
_lw = 160; _lh = _lw * _im.size[1] / _im.size[0]
_b64 = base64.b64encode(open(os.path.join(LOGOS, "kubernetes.png"), "rb").read()).decode()
A(f'<image x="{kcx-_lw/2}" y="{kcy-_lh/2}" width="{_lw}" height="{_lh:.1f}" href="data:image/png;base64,{_b64}"/>')
A(f'<text x="{kcx}" y="{kcy+130}" text-anchor="middle" font-size="36" font-weight="700">Kubernetes cluster</text>')
A(f'<text x="{kcx}" y="{kcy+176}" text-anchor="middle" font-size="30" fill="#1a1a1a">Live state</text>')

# agent <-> cluster loop
harrow(xs[2], KX + KW, c4y + CH / 2, PURPLE, label="Apply via Kubernetes API")
harrow(KX + KW, xs[2], c5y + CH / 2, "#9A90EC", label="Compare live vs. commit")

A('</svg>')
open(os.path.join(OUT, 'gitops-workflow-kubernetes.svg'), 'w').write("\n".join(o))
print("ok")
