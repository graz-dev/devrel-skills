"""Akuity brand example: two-zone numbered exchange (OIDC token -> short-lived
credential). Arrow colour = the actor that sends it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
from akuity_brand import *
OUT = os.environ.get("OUT_DIR", ".")

H = 1000
c = Canvas(2000, H)

def g_gear(cx, cy, col="#fff"):
    s = f'<circle cx="{cx}" cy="{cy}" r="14" fill="none" stroke="{col}" stroke-width="5"/>'
    for a in range(0, 360, 45):
        s += f'<rect x="{cx-4}" y="{cy-25}" width="8" height="10" rx="1.5" fill="{col}" transform="rotate({a} {cx} {cy})"/>'
    c.add(s)

PW, PH, PY = 740, 880, 60
LX, RX = 60, 2000 - 60 - PW
CW, CH = PW - 120, 250
R1, R2 = 220, 570

# left: workload
c.panel(LX, PY, PW, PH, TAN_TINT, AK_ORANGE, AK_TAN, "YOUR WORKLOAD", spacing=4)
c.step_card(LX + 60, R1, CW, CH, 1, "Get an OIDC token", ["Issued by GitHub Actions,", "Kubernetes, or another issuer"], AK_ORANGE)
c.step_card(LX + 60, R2, CW, CH, 4, "Call Akuity", ["With the CLI, Terraform,", "the API, or the MCP server"], AK_ORANGE)
c.pill(LX + PW/2, 860, "No long-lived secret to leak or rotate", AK_ORANGE)

# right: Akuity
c.panel(RX, PY, PW, PH, AK_PALE_PURPLE, AK_PURPLE, PURPLE_EDGE, "AKUITY", spacing=4)
c.text(RX + 50, PY + 124, "Platform", 27, 400, AK_MUTED)
paths = re.findall(r'<path[^>]*/>', open(AKUITY_MARK).read())
mh = 52; sc = mh / 288
c.add(f'<g transform="translate({RX + PW - 50 - 335*52/288:.1f},{132-mh/2:.1f}) scale({sc:.4f})">' + "".join(paths) + '</g>')
c.step_card(RX + 60, R1, CW, CH, 2, "Verify the token", ["Against the registered issuer and", "the service account's claim matches"], AK_PURPLE)
c.step_card(RX + 60, R2, CW, CH, 3, "Return a credential", ["Valid 1 hour by default,", "configurable from 1 min to 24 h"], AK_PURPLE)
c.bar_arrow(RX + 60 + CW/2, R1 + CH, RX + 60 + CW/2, R2, AK_PURPLE, t=26, head=30, flare=12)

# exchange arrows
x1, x2 = LX + 60 + CW, RX + 60
y1, y2 = R1 + CH/2, R2 + CH/2
c.bar_arrow(x1 + 10, y1, x2 - 10, y1, AK_ORANGE, t=26, head=32, flare=12)
c.bar_arrow(x2 - 10, y2, x1 + 10, y2, AK_PURPLE, t=26, head=32, flare=12)
c.text((x1 + x2)/2, y1 - 40, "OIDC token", 27, 700, INK, "middle")
c.text((x1 + x2)/2, y2 - 40, "Short-lived credential", 27, 700, INK, "middle")

c.save(os.path.join(OUT, "akuity-oidc-service-account-flow.svg"))
render(os.path.join(OUT, "akuity-oidc-service-account-flow.svg"))
