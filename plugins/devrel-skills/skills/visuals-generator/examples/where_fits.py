import os
LOGOS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "logos")
OUT = os.environ.get("OUT_DIR", ".")
W, H = 2000, 920
ORANGE, PURPLE, TEAL = "#FF4B16", "#4E3DDA", "#629FAA"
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
  <linearGradient id="hd4" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9B8FEB"/><stop offset="1" stop-color="#6A5BE0"/></linearGradient>
  <linearGradient id="a1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient>
  <linearGradient id="a2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PURPLE}"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>
  <linearGradient id="a3" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ORANGE}"/><stop offset="1" stop-color="#7B6DE4"/></linearGradient>
  <filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-color="#000" flood-opacity="0.08"/></filter>
  <marker id="mh" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="#7B6DE4"/></marker>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<g transform="translate(0,-160)">''')

# ---------- DevOps perimeter (ref 1 style: white frame, grey inner panel, white tab) ----------
FX, FY, FW, FH = 70, 200, 1860, 830
A(f'<rect x="{FX}" y="{FY}" width="{FW}" height="{FH}" rx="40" fill="#fff" stroke="#E2E2E2" stroke-width="4"/>')
A(f'<rect x="{FX+30}" y="{FY+30}" width="{FW-60}" height="{FH-60}" rx="14" fill="{GREY}"/>')
A(f'<rect x="{FX+30}" y="{FY+30}" width="360" height="140" rx="14" fill="#fff"/>')
A(f'<text x="{FX+80}" y="{FY+94}" font-size="38" font-weight="700" letter-spacing="8">DEVOPS</text>')
A(f'<text x="{FX+80}" y="{FY+136}" font-size="27" fill="#333">Culture &amp; practices</text>')

# ---------- stage cards ----------
CW, CH = 310, 290
CY = 420
xs = [160, 160+310+175, 160+2*(310+175), 160+3*310+2*175+90]
stages = [
    ("CI", TEAL, "CI pipeline", ["Build, test, and", "push the image"]),
    ("Promotion", PURPLE, "Kargo", ["Order, timing, and", "evidence per stage"]),
    ("Reconciliation", ORANGE, "Argo CD", ["Make the cluster", "match Git"]),
    ("Progressive delivery", "url(#hd4)", "Argo Rollouts", ["Canary, blue-green,", "auto rollback"]),
]
edges = [TEAL, PURPLE, ORANGE, "#8A7EE6"]


def node(cx, cy, inner, label):
    A(f'<circle cx="{cx}" cy="{cy}" r="46" fill="#fff" stroke="{BORDER}" stroke-width="3" filter="url(#sh)"/>')
    A(inner)
    A(f'<text x="{cx}" y="{cy+86}" text-anchor="middle" font-size="24" font-weight="700">{label}</text>')


# connectors (drawn first, under cards)
mid = CY + CH / 2 + 20
bars = [(xs[0] + CW, xs[1], "a1"), (xs[1] + CW, xs[2], "a2"), (xs[2] + CW, xs[3], "a3")]
for x1, x2, g in bars:
    A(f'<path d="M{x1},{mid-14} L{x2-34},{mid-14} L{x2-34},{mid-30} L{x2},{mid} L{x2-34},{mid+30} L{x2-34},{mid+14} L{x1},{mid+14} Z" fill="url(#{g})"/>')

for x, (hd, col, tool, desc), edge in zip(xs, stages, edges):
    A(f'<rect x="{x}" y="{CY}" width="{CW}" height="{CH}" rx="10" fill="#fff" stroke="{edge}" stroke-width="2" filter="url(#sh)"/>')
    A(f'<path d="M{x},{CY+10} a10,10 0 0 1 10,-10 h{CW-20} a10,10 0 0 1 10,10 v62 h{-CW} Z" fill="{col}"/>')
    A(f'<text x="{x+CW/2}" y="{CY+45}" text-anchor="middle" font-size="27" font-weight="700" fill="#fff">{hd}</text>')
    A(f'<text x="{x+CW/2}" y="{CY+140}" text-anchor="middle" font-size="38" font-weight="700">{tool}</text>')
    A(f'<line x1="{x+30}" y1="{CY+170}" x2="{x+CW-30}" y2="{CY+170}" stroke="{edge}" stroke-opacity="0.5" stroke-width="2"/>')
    for i, d in enumerate(desc):
        A(f'<text x="{x+CW/2}" y="{CY+215+i*36}" text-anchor="middle" font-size="27" fill="#1a1a1a">{d}</text>')

# registry node (box stack glyph) and git node (official mark)
rx = (xs[0] + CW + xs[1]) / 2 - 10
gx = (xs[1] + CW + xs[2]) / 2 - 10
box = "".join(f'<rect x="{rx-22}" y="{mid-26+i*18}" width="44" height="14" rx="3" fill="{TEAL}"/>' for i in range(3))
node(rx, mid, box, "Registry")
node(gx, mid, f'<g transform="translate({gx-28},{mid-28}) scale(0.61)"><path d="{GIT_PATH}" fill="{ORANGE}"/></g>', "Config repo")

# "promotion gap" pill above Kargo
px = xs[1] + CW / 2
A(f'<rect x="{px-190}" y="{CY-74}" width="380" height="50" rx="25" fill="#fff" stroke="{PURPLE}" stroke-width="2" stroke-dasharray="7 6"/>')
A(f'<text x="{px}" y="{CY-40}" text-anchor="middle" font-size="25" font-weight="700" fill="{PURPLE}">The gap CI and GitOps leave</text>')

# rollback note: orthogonal dashed connector Rollouts -> Git
sx = xs[3] + CW / 2
ty = CY - 70
ex = gx
A(f'<path d="M{sx},{CY-4} V{ty} H{ex} V{mid-58}" fill="none" stroke="#7B6DE4" stroke-width="4" stroke-dasharray="10 8" stroke-linejoin="round" marker-end="url(#mh)"/>')
lx = (sx + ex) / 2
A(f'<text x="{lx}" y="{ty-52}" text-anchor="middle" font-size="26" font-weight="700" fill="{PURPLE}">Auto rollback restores traffic, not Git</text>')
A(f'<text x="{lx}" y="{ty-18}" text-anchor="middle" font-size="25" fill="#333">The declared version is reverted separately</text>')
# ---------- scope brackets ----------
def bracket(x1, x2, y, col, label, sub):
    A(f'<path d="M{x1},{y-22} v22 h{x2-x1} v-22" fill="none" stroke="{col}" stroke-width="4" stroke-linejoin="round"/>')
    m = (x1 + x2) / 2
    A(f'<line x1="{m}" y1="{y}" x2="{m}" y2="{y+18}" stroke="{col}" stroke-width="4"/>')
    A(f'<text x="{m}" y="{y+58}" text-anchor="middle" font-size="30" font-weight="700" letter-spacing="5" fill="{col}">{label}</text>')
    if sub:
        A(f'<text x="{m}" y="{y+96}" text-anchor="middle" font-size="26" fill="#333">{sub}</text>')

bracket(gx - 60, xs[2] + CW, CY + CH + 70, ORANGE, "GITOPS", "Git declares, agent reconciles")
bracket(xs[0], xs[0] + CW + 20, CY + CH + 70, TEAL, "CI", "Stops at the artifact")
A(f'<path d="M{xs[0]},{CY+CH+190} v22 h{xs[3]+CW-xs[0]} v-22" fill="none" stroke="#9A9A9A" stroke-width="3"/>')
A(f'<text x="{W/2}" y="{CY+CH+258}" text-anchor="middle" font-size="30" font-weight="700" letter-spacing="5" fill="#555">CI/CD AUTOMATION</text>')

A('</g></svg>')
open(os.path.join(OUT, 'gitops-devops-cicd-where-each-fits.svg'), 'w').write("\n".join(o))
print("ok")
