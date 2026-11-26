import os
LOGOS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "logos")
OUT = os.environ.get("OUT_DIR", ".")
import base64
from PIL import Image

W, H = 2000, 1560
ORANGE, ORANGE_D, PURPLE = "#FF4B16", "#EA5D0B", "#4E3DDA"
PEACH, LAV = "#FCEBE3", "#EAE7FA"

GIT_PATH = ("M90.156 41.965 50.036 1.848a5.918 5.918 0 0 0-8.372 0l-8.33 8.332 10.566 10.566a7.03 7.03 0 0 1 7.23 1.684 "
            "7.034 7.034 0 0 1 1.669 7.277l10.187 10.184a7.028 7.028 0 0 1 7.278 1.672 7.04 7.04 0 0 1 0 9.957 7.05 7.05 0 0 1-9.965 0 "
            "7.044 7.044 0 0 1-1.528-7.66l-9.5-9.497V59.36a7.04 7.04 0 0 1 1.86 11.29 7.04 7.04 0 0 1-9.957 0 7.04 7.04 0 0 1 0-9.958 "
            "7.06 7.06 0 0 1 2.304-1.539V33.926a7.049 7.049 0 0 1-3.82-9.234L29.242 14.272 1.73 41.777a5.925 5.925 0 0 0 0 8.371"
            "L41.852 90.27a5.925 5.925 0 0 0 8.37 0l39.934-39.934a5.925 5.925 0 0 0 0-8.371")


def img(path, x, y, w=None, h=None):
    im = Image.open(path)
    if w and not h:
        h = w * im.size[1] / im.size[0]
    if h and not w:
        w = h * im.size[0] / im.size[1]
    b = base64.b64encode(open(path, "rb").read()).decode()
    return f'<image x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" href="data:image/png;base64,{b}"/>', w, h


o = []
A = o.append
A(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter, sans-serif">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F5F5F5"/><stop offset="0.35" stop-color="#FFFFFF"/></linearGradient>
  <linearGradient id="down" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PURPLE}"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>
  <filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-color="#000" flood-opacity="0.07"/></filter>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>''')

PX, PW = 200, 1600


def panel(y, h, fill, bar, edge, name, mascot, mascot_h, bold, rest):
    A(f'<path d="M{PX},{y} h{PW} v{h-28} a28,28 0 0 1 -28,28 h{-(PW-56)} a28,28 0 0 1 -28,-28 Z" fill="{fill}" stroke="{edge}" stroke-width="2"/>')
    A(f'<rect x="{PX}" y="{y}" width="{PW}" height="34" fill="{bar}"/>')
    # name + mascot centred as a group
    tw = len(name) * 44 - 10
    tag, mw, _ = img(mascot, 0, 0, h=mascot_h)
    gx = PX + PW / 2 - (tw + 36 + mw) / 2
    A(f'<text x="{gx}" y="{y+150}" font-size="46" font-weight="700" letter-spacing="10">{name}</text>')
    t, _, _ = img(mascot, gx + tw + 36, y + 150 - mascot_h + 20, h=mascot_h)
    A(t)
    A(f'<text x="{PX+PW/2}" y="{y+235}" text-anchor="middle" font-size="36"><tspan font-weight="700">{bold}</tspan> {rest}</text>')


def flow_arrow(x1, x2, y, col, t=70, head=46):
    xb = x2 - head
    A(f'<path d="M{x1},{y-t/2} L{xb},{y-t/2} L{xb},{y-t/2-14} L{x2},{y} L{xb},{y+t/2+14} L{xb},{y+t/2} L{x1},{y+t/2} Z" fill="{col}"/>')


CW = 340
X0 = PX + (PW - (3 * CW + 2 * 110 + 90)) / 2
xs = [X0, X0 + CW + 110, X0 + 2 * (CW + 110)]

# ---------------- Kargo panel ----------------
KY, KH = 60, 580
panel(KY, KH, LAV, PURPLE, "#C9C2F4", "KARGO", os.path.join(LOGOS, "kargo-mascot.png"), 120,
      "Promotion orchestration:", "pipelines, gates, approvals, freight tracking")
cy, ch = KY + 320, 170
flow_arrow(xs[0] + CW - 10, xs[2] + CW + 90, cy + ch / 2, PURPLE)

ICONS = {
    "code": lambda x, y: f'<path d="M{x-10},{y-14} l-14,14 l14,14 M{x+10},{y-14} l14,14 l-14,14 M{x+5},{y-20} l-10,40" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
    "shield": lambda x, y: f'<path d="M{x},{y-26} l22,8 v12 c0,16 -10,26 -22,32 c-12,-6 -22,-16 -22,-32 v-12 Z" fill="#fff"/><path d="M{x-9},{y+1} l6,7 l12,-13" fill="none" stroke="{PURPLE}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
    "globe": lambda x, y: f'<circle cx="{x}" cy="{y}" r="24" fill="none" stroke="#fff" stroke-width="5"/><ellipse cx="{x}" cy="{y}" rx="10" ry="24" fill="none" stroke="#fff" stroke-width="4"/><line x1="{x-24}" y1="{y}" x2="{x+24}" y2="{y}" stroke="#fff" stroke-width="4"/>',
}
for x, (label, ic) in zip(xs, [("Dev", "code"), ("Staging", "shield"), ("Production", "globe")]):
    A(f'<rect x="{x}" y="{cy}" width="{CW}" height="{ch}" rx="8" fill="#fff" stroke="#A79EEE" stroke-width="2" filter="url(#sh)"/>')
    tw = len(label) * 21
    gx = x + CW / 2 - (76 + 18 + tw) / 2
    A(f'<circle cx="{gx+38}" cy="{cy+ch/2}" r="38" fill="{PURPLE}"/>')
    A(ICONS[ic](gx + 38, cy + ch / 2))
    A(f'<text x="{gx+76+18}" y="{cy+ch/2+13}" font-size="38" font-weight="700">{label}</text>')

# ---------------- hand-off arrow ----------------
ay0, ay1 = KY + KH + 14, KY + KH + 130
mx = PX + PW / 2
A(f'<path d="M{mx-36},{ay0} h72 v{ay1-ay0-56} h36 L{mx},{ay1} L{mx-72},{ay1-56} h36 Z" fill="url(#down)"/>')
A(f'<text x="{mx+110}" y="{(ay0+ay1)/2+4}" font-size="30" font-weight="700">Commits each stage\'s desired state to Git</text>')

# ---------------- Argo CD panel ----------------
AY, AH = ay1 + 16, 650
panel(AY, AH, PEACH, ORANGE_D, "#F6B9A1", "ARGO CD", os.path.join(LOGOS, "argocd-mascot.png"), 130,
      "Deployment orchestration:", "sync, drift detection, reconciliation")
cy2, ch2 = AY + 310, 270
flow_arrow(xs[0] + CW - 10, xs[2] + CW + 90, cy2 + ch2 / 2 - 20, ORANGE)
cards = [("Git repo", "git", ["Desired state", "(manifests)"]),
         ("Argo CD", "argo", ["Sync + drift", "detection"]),
         ("K8s cluster", "k8s", ["Live state"])]
for x, (title, ic, desc) in zip(xs, cards):
    A(f'<rect x="{x}" y="{cy2}" width="{CW}" height="{ch2}" rx="8" fill="#fff" stroke="#F6A98A" stroke-width="2" filter="url(#sh)"/>')
    iy = cy2 + 70
    tw = len(title) * 20
    gx = x + CW / 2 - (64 + 16 + tw) / 2
    if ic == "git":
        A(f'<g transform="translate({gx},{iy-32}) scale(0.7)"><path d="{GIT_PATH}" fill="{ORANGE}"/></g>')
    elif ic == "argo":
        t, _, _ = img(os.path.join(LOGOS, "argocd-mascot.png"), gx + 6, iy - 38, h=76); A(t)
    else:
        t, _, _ = img(os.path.join(LOGOS, "kubernetes.png"), gx, iy - 31, w=64); A(t)
    A(f'<text x="{gx+80}" y="{iy+13}" font-size="36" font-weight="700">{title}</text>')
    A(f'<line x1="{x+40}" y1="{cy2+130}" x2="{x+CW-40}" y2="{cy2+130}" stroke="{ORANGE}" stroke-opacity="0.6" stroke-width="2"/>')
    for i, d in enumerate(desc):
        A(f'<text x="{x+CW/2}" y="{cy2+185+i*40}" text-anchor="middle" font-size="32" fill="#111">{d}</text>')

A('</svg>')
H_real = AY + AH + 60
svg = "\n".join(o).replace(f'height="{H}" viewBox="0 0 {W} {H}"', f'height="{H_real}" viewBox="0 0 {W} {H_real}"').replace(f'<rect width="{W}" height="{H}"', f'<rect width="{W}" height="{H_real}"')
open(os.path.join(OUT, 'gitops-promotion-stack.svg'), "w").write(svg)
print(H_real)
