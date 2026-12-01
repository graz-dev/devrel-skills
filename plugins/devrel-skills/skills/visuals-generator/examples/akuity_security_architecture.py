"""Akuity brand example: where each security control acts (who connects ->
network edge -> Akuity Platform <- outbound agent in the cluster).
Zones: orange = who connects, purple = Akuity, pale blue/dark purple = cluster."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
from akuity_brand import *
OUT = os.environ.get("OUT_DIR", ".")

H = 900
c = Canvas(2000, H)

def lpill(x, y, label, color, size=25, dashed=False):
    """Left-aligned pill, returns width."""
    w = text_width(label, size, 700) + 44
    d = ' stroke-dasharray="7 6"' if dashed else ""
    c.add(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="48" rx="24" fill="#fff" stroke="{color}" stroke-width="2"{d}/>')
    c.text(x + w/2, y + 33, label, size, 700, color, "middle")
    return w

def cpill(cx, y, label, color, size=25):
    w = text_width(label, size, 700) + 44
    lpill(cx - w/2, y, label, color, size)
    return w

# glyphs (white strokes on accent circle)
def g_person(cx, cy):
    c.add(f'<circle cx="{cx}" cy="{cy-10}" r="11" fill="none" stroke="#fff" stroke-width="5"/>'
          f'<path d="M{cx-20},{cy+22} a20,17 0 0 1 40,0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')
def g_gear(cx, cy):
    s = f'<circle cx="{cx}" cy="{cy}" r="14" fill="none" stroke="#fff" stroke-width="5"/>'
    for a in range(0, 360, 45):
        s += f'<rect x="{cx-4}" y="{cy-25}" width="8" height="10" rx="1.5" fill="#fff" transform="rotate({a} {cx} {cy})"/>'
    c.add(s)
def g_bot(cx, cy):
    c.add(f'<rect x="{cx-22}" y="{cy-14}" width="44" height="32" rx="8" fill="none" stroke="#fff" stroke-width="5"/>'
          f'<line x1="{cx}" y1="{cy-14}" x2="{cx}" y2="{cy-24}" stroke="#fff" stroke-width="5"/>'
          f'<circle cx="{cx}" cy="{cy-26}" r="4" fill="#fff"/>'
          f'<circle cx="{cx-9}" cy="{cy+2}" r="4" fill="#fff"/><circle cx="{cx+9}" cy="{cy+2}" r="4" fill="#fff"/>')

# ---------------- left: who connects ----------------
LX, LY, LW, LH = 60, 60, 520, 780
c.panel(LX, LY, LW, LH, TAN_TINT, AK_ORANGE, AK_TAN, "WHO CONNECTS", spacing=4)
rows = [(310, "People", "UI, CLI, API", "Passkeys + MFA", "user"),
        (500, "CI pipelines", "CLI, Terraform", "OIDC service accounts", "workflow"),
        (690, "AI agents", "Via MCP server", "MCP guardrails", "bot")]
for y, name, sub, ctrl, glyph in rows:
    lucide(c, glyph, LX + 48, y - 62, size=84)
    c.text(LX + 155, y - 34, name, 33, 700, max_w=LW - 170)
    c.text(LX + 155, y + 4, sub, 27, 400, AK_MUTED, max_w=LW - 170)
    lpill(LX + 155, y + 28, ctrl, AK_ORANGE)

# ---------------- center: Akuity Platform ----------------
PX, PY, PW, PH = 850, 60, 440, 780
import os, re
AKUITY_LOGO = AKUITY_MARK
c.panel(PX, PY, PW, PH, AK_PALE_PURPLE, AK_PURPLE, PURPLE_EDGE, "AKUITY", spacing=4)
paths = re.findall(r'<path[^>]*/>', open(AKUITY_LOGO).read())
mh = 52; sc = mh / 288
mx0 = PX + PW - 50 - 335 * (52/288)
c.text(PX + 50, PY + 124, "Platform", 27, 400, "#333")
c.add(f'<g transform="translate({mx0:.1f},{132-mh/2:.1f}) scale({sc:.4f})">' + "".join(paths) + '</g>')
cw, ch = PW - 100, 170
for i, (logo, t1, t2) in enumerate([("argocd-mascot", "Argo CD", "instance"), ("kargo-mascot", "Kargo", "instance")]):
    cy = [240, 560][i]
    c.card(PX + 50, cy, cw, ch + (80 if i == 0 else 0), BORDER)
    c.logo(logo, PX + 75, cy + 30, w=min(110, 110), h=None) if logo=="kargo-mascot" else c.logo(logo, PX + 80, cy + 30, h=110)
    c.text(PX + 220, cy + 80, t1, 33, 700, max_w=cw - 180)
    c.text(PX + 220, cy + 118, t2, 27, 400, AK_MUTED)
cpill(PX + PW/2, 240 + ch + 10, "Web terminal lock", AK_PURPLE)

# left arrows into platform + gate
for y, *_ in rows:
    c.bar_arrow(LX + LW + 10, y, PX - 6, y, AK_ORANGE, t=26, head=32, flare=12)
GLX = (LX + LW + PX) / 2
# ---------------- right: your cluster ----------------
RX, RY, RW, RH = 1560, 60, 380, 780
c.panel(RX, RY, RW, RH, BLUE_TINT, AK_DARK, AK_PALE_BLUE, "CLUSTER", spacing=4)
c.logo("kubernetes", RX + RW - 110, RY + 42, h=60)
ay = 430
c.card(RX + 40, ay, RW - 80, 150, AK_DARK)
c.text(RX + RW/2, ay + 65, "Akuity agents", 33, 700, anchor="middle", max_w=RW - 120)
c.text(RX + RW/2, ay + 105, "Argo CD and Kargo", 27, 400, AK_MUTED, "middle")
cpill(RX + RW/2, ay + 175, "Agent federation", AK_DARK)
cpill(RX + RW/2, ay + 245, "Local repo credentials", AK_DARK)
# K8s API not exposed
c.lines(RX + RW/2, 250, ["No need to expose", "the Kubernetes API"], 27, 700, AK_MUTED, lh=36)

# outbound arrow cluster -> platform
oy = ay + 75
c.bar_arrow(RX + 40, oy, PX + PW + 6, oy, AK_DARK, t=26, head=32, flare=12)

# network gates (dashed edge + controls)
for gx, col in [(GLX, AK_ORANGE), ((PX + PW + RX)/2, AK_DARK)]:
    c.add(f'<line x1="{gx}" y1="130" x2="{gx}" y2="{H-60}" stroke="{BORDER}" stroke-width="3" stroke-dasharray="10 8"/>')
    cpill(gx, 106, "IP allowlists", col)
cpill(GLX, 770, "AWS PrivateLink", AK_ORANGE)
cpill((PX + PW + RX)/2, 770, "AWS PrivateLink", AK_DARK)

mx = (RX + PX + PW)/2
c.add(f'<rect x="{mx-80}" y="{oy-110}" width="160" height="80" fill="#fff"/>')
c.lines((RX + PX + PW)/2, oy - 80, ["Outbound", "connection"], 27, 700, AK_DARK, lh=34)
c.save(os.path.join(OUT, "akuity-security-controls-architecture.svg"))
render(os.path.join(OUT, "akuity-security-controls-architecture.svg"))
