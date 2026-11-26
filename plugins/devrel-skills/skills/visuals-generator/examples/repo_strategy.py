import os
LOGOS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "logos")
OUT = os.environ.get("OUT_DIR", ".")
W, H = 2000, 1200
ORANGE, PURPLE, TEAL = "#FF4B16", "#4E3DDA", "#629FAA"
GREEN, RED = "#14B37D", "#E3185B"

GIT_PATH = ("M90.156 41.965 50.036 1.848a5.918 5.918 0 0 0-8.372 0l-8.33 8.332 10.566 10.566a7.03 7.03 0 0 1 7.23 1.684 "
            "7.034 7.034 0 0 1 1.669 7.277l10.187 10.184a7.028 7.028 0 0 1 7.278 1.672 7.04 7.04 0 0 1 0 9.957 7.05 7.05 0 0 1-9.965 0 "
            "7.044 7.044 0 0 1-1.528-7.66l-9.5-9.497V59.36a7.04 7.04 0 0 1 1.86 11.29 7.04 7.04 0 0 1-9.957 0 7.04 7.04 0 0 1 0-9.958 "
            "7.06 7.06 0 0 1 2.304-1.539V33.926a7.049 7.049 0 0 1-3.82-9.234L29.242 14.272 1.73 41.777a5.925 5.925 0 0 0 0 8.371"
            "L41.852 90.27a5.925 5.925 0 0 0 8.37 0l39.934-39.934a5.925 5.925 0 0 0 0-8.371")

o = []
A = o.append
A(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter, sans-serif">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F5F5F5"/><stop offset="0.35" stop-color="#FFFFFF"/></linearGradient>
  <linearGradient id="split" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ORANGE}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient>
  <filter id="sh" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="5" stdDeviation="9" flood-color="#000" flood-opacity="0.07"/></filter>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>''')


def git(x, y, s, col):
    A(f'<g transform="translate({x},{y}) scale({s})"><path d="{GIT_PATH}" fill="{col}"/></g>')


def chip(x, y, label, col, tint):
    w = 24 + len(label) * 14
    A(f'<rect x="{x}" y="{y-24}" width="{w}" height="46" rx="8" fill="{tint}" stroke="{col}" stroke-width="2"/>')
    A(f'<text x="{x+w/2}" y="{y+8}" text-anchor="middle" font-size="25" font-weight="600" fill="{col}">{label}</text>')
    return w


def pm(x, y, plus, text_lines):
    col = GREEN if plus else RED
    A(f'<circle cx="{x}" cy="{y}" r="19" fill="{col}"/>')
    A(f'<rect x="{x-10}" y="{y-3}" width="20" height="6" rx="1" fill="#fff"/>')
    if plus:
        A(f'<rect x="{x-3}" y="{y-10}" width="6" height="20" rx="1" fill="#fff"/>')
    for i, t in enumerate(text_lines):
        A(f'<text x="{x+40}" y="{y+10+i*36}" font-size="30" fill="#111">{t}</text>')


CW = 760
cols = [
    dict(x=140, n="1", col=ORANGE, tint="#FCEBE3", edge="#F6B9A1", title="Monorepo",
         items=[(True, ["All teams and environments in one repo"]),
                (True, ["Cross-cutting changes in one PR"]),
                (False, ["Shared merge queue"]),
                (False, ["Broad write access"])]),
    dict(x=1100, n="2", col=PURPLE, tint="#EAE7FA", edge="#BDB5F2", title="Repo per team",
         items=[(True, ["Narrow ownership per team"]),
                (True, ["One team's merges don't", "block another's"]),
                (False, ["Cross-cutting changes", "span many PRs"])]),
]
TOP = 200

for c in cols:
    x, col, tint = c["x"], c["col"], c["tint"]
    cx = x + CW / 2
    # number + connector (ref 2)
    A(f'<circle cx="{x+110}" cy="95" r="44" fill="#fff" stroke="{col}" stroke-width="5"/>')
    A(f'<text x="{x+110}" y="114" text-anchor="middle" font-size="54" font-weight="700" fill="{col}">{c["n"]}</text>')
    A(f'<line x1="{x+110}" y1="139" x2="{x+110}" y2="{TOP+22}" stroke="{col}" stroke-width="3"/>')
    # card
    A(f'<rect x="{x}" y="{TOP}" width="{CW}" height="930" fill="#fff" stroke="{c["edge"]}" stroke-width="2" filter="url(#sh)"/>')
    A(f'<rect x="{x}" y="{TOP+40}" width="{CW}" height="500" fill="{tint}"/>')
    A(f'<circle cx="{x+110}" cy="{TOP+22}" r="7" fill="{col}"/>')
    A(f'<text x="{cx}" y="{TOP+118}" text-anchor="middle" font-size="44" font-weight="700">{c["title"]}</text>')
    A(f'<rect x="{x+30}" y="{TOP+160}" width="{CW-60}" height="340" rx="6" fill="#fff"/>')
    # colour bar with dot
    A(f'<rect x="{x}" y="{TOP+540}" width="{CW}" height="36" fill="{col}"/>')
    A(f'<circle cx="{x+CW-50}" cy="{TOP+558}" r="12" fill="#fff"/>')
    # pros / cons
    y = TOP + 650
    for plus, lines in c["items"]:
        pm(x + 80, y, plus, lines)
        y += 70 + 36 * (len(lines) - 1)

# ---- inner diagram: monorepo ----
mx, my = 140 + 30, TOP + 160
git(mx + 50, my + 34, 0.62, ORANGE)
A(f'<text x="{mx+125}" y="{my+80}" font-size="36" font-weight="700">config repo</text>')
A(f'<line x1="{mx+78}" y1="{my+100}" x2="{mx+78}" y2="{my+270}" stroke="{ORANGE}" stroke-width="3"/>')
for i, app in enumerate(["/checkout", "/payments"]):
    ry = my + 175 + i * 95
    A(f'<path d="M{mx+78},{ry-20} q0,20 20,20 h40" fill="none" stroke="{ORANGE}" stroke-width="3"/>') if i else \
        A(f'<line x1="{mx+78}" y1="{ry}" x2="{mx+138}" y2="{ry}" stroke="{ORANGE}" stroke-width="3"/>')
    A(f'<circle cx="{mx+140}" cy="{ry}" r="8" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>')
    A(f'<text x="{mx+162}" y="{ry+11}" font-size="30" font-weight="700">{app}</text>')
    cxp = mx + 330
    for env in ["/dev", "/staging", "/prod"]:
        cxp += chip(cxp, ry, env, ORANGE, "#FFF4EF") + 12
A(f'<rect x="{mx+78-2}" y="{my+272}" width="4" height="0"/>')

# ---- inner diagram: repo per team ----
px, py = 1100 + 30, TOP + 160
for i, (repo, team) in enumerate([("checkout-config", "Checkout team"), ("payments-config", "Payments team")]):
    bx = px + 15 + i * 350
    git(bx + 10, py + 40, 0.5, PURPLE)
    A(f'<text x="{bx+68}" y="{py+78}" font-size="28" font-weight="700">{repo}</text>')
    A(f'<text x="{bx+68}" y="{py+114}" font-size="25" fill="#555">{team}</text>')
    A(f'<line x1="{bx+33}" y1="{py+95}" x2="{bx+33}" y2="{py+290}" stroke="{PURPLE}" stroke-width="3"/>')
    for j, env in enumerate(["/dev", "/staging", "/prod"]):
        ey = py + 172 + j * 60
        A(f'<line x1="{bx+33}" y1="{ey}" x2="{bx+62}" y2="{ey}" stroke="{PURPLE}" stroke-width="3"/>')
        chip(bx + 64, ey, env, PURPLE, "#F4F2FD")

# ---- split arrow between the two columns ----
ay = TOP + 330
x1, x2 = 140 + CW + 18, 1100 - 18
A(f'<path d="M{x1},{ay-13} L{x2-34},{ay-13} L{x2-34},{ay-30} L{x2},{ay} L{x2-34},{ay+30} L{x2-34},{ay+13} L{x1},{ay+13} Z" fill="url(#split)"/>')
for i, t in enumerate(["Split when", "teams block", "each other"]):
    A(f'<text x="{(x1+x2)/2}" y="{ay-128+i*34}" text-anchor="middle" font-size="26" font-weight="700" fill="#111">{t}</text>')
A(f'<text x="{(x1+x2)/2}" y="{ay+72}" text-anchor="middle" font-size="24" fill="#555">later</text>') if False else None

A('</svg>')
open(os.path.join(OUT, 'repository-environment-strategy.svg'), 'w').write("\n".join(o))
print("ok")
