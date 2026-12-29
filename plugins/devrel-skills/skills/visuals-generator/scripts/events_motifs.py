"""Line-art motifs for the events-card profile.

Every motif draws in a 1920-wide local frame: x from 40 to 1880, ground line at
`base`, landmarks up to ~400 px tall. events_cards.py scales it (x0.52) into the
left column. To add a city, write one function with the same signature
(c, base, col, acc, sw) and register it in MOTIFS and SUN_X.
"""
import math


def london(c, base, col, acc, sw=4):
    P=lambda d: c.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')
    P(f"M40 {base} H1880")
    # Houses of Parliament + Big Ben
    P(f"M150 {base} V{base-70} H380 V{base}")
    for x in range(170,380,35): P(f"M{x} {base-70} V{base-92} l6 -10 l6 10 V{base-70}")
    bx=100
    P(f"M{bx} {base} V{base-200} H{bx+56} V{base}")
    P(f"M{bx-6} {base-200} H{bx+62} M{bx+4} {base-200} V{base-250} H{bx+52} V{base-200}")
    c.add(f'<circle cx="{bx+28}" cy="{base-225}" r="17" fill="none" stroke="{acc}" stroke-width="{sw}"/>')
    P(f"M{bx+28} {base-225} l0 -10 M{bx+28} {base-225} l8 4")
    P(f"M{bx+4} {base-250} L{bx+28} {base-300} L{bx+52} {base-250}")
    P(f"M{bx+28} {base-300} V{base-322}")
    # London Eye
    ex,ey,r=520,base-150,135
    c.add(f'<circle cx="{ex}" cy="{ey}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}"/>')
    c.add(f'<circle cx="{ex}" cy="{ey}" r="12" fill="none" stroke="{col}" stroke-width="{sw}"/>')
    for k in range(16):
        a=2*math.pi*k/16; x2=ex+r*math.cos(a); y2=ey+r*math.sin(a)
        c.add(f'<line x1="{ex}" y1="{ey}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="1.6" stroke-opacity="0.7"/>')
        c.add(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="7" fill="{acc if k%4==0 else "none"}" stroke="{col}" stroke-width="2.5"/>')
    P(f"M{ex-70} {base} L{ex} {ey} L{ex+70} {base}")
    # St Paul's
    sx=820
    P(f"M{sx-90} {base} V{base-60} H{sx+90} V{base}")
    P(f"M{sx-50} {base-60} V{base-100} H{sx+50} V{base-60}")
    P(f"M{sx-50} {base-100} A50 52 0 0 1 {sx+50} {base-100}")
    P(f"M{sx-8} {base-150} V{base-172} H{sx+8} V{base-150} M{sx} {base-172} V{base-192}")
    for x in range(sx-80,sx+90,20): P(f"M{x} {base} V{base-40}")
    # Gherkin
    gx=1010
    P(f"M{gx-38} {base} C{gx-60} {base-120} {gx-30} {base-210} {gx} {base-240} C{gx+30} {base-210} {gx+60} {base-120} {gx+38} {base}")
    for k in range(1,6): P(f"M{gx-40} {base-40*k+20} Q{gx} {base-40*k-10} {gx+40} {base-40*k+20}")
    # Shard
    hx=1150
    P(f"M{hx-55} {base} L{hx-6} {base-340} M{hx+55} {base} L{hx+4} {base-330} M{hx-6} {base-340} L{hx+4} {base-352}")
    P(f"M{hx-30} {base-120} L{hx-4} {base-300}")
    # Tower Bridge
    t1,t2=1460,1700; deck=base-60; top=base-230
    for tx in (t1,t2):
        P(f"M{tx-32} {base} V{top} H{tx+32} V{base}")
        P(f"M{tx-32} {top} L{tx} {top-55} L{tx+32} {top}")
        for dx in (-32,32): P(f"M{tx+dx} {top} V{top-28}")
        P(f"M{tx-14} {base-150} h28 v40 h-28 z")
    P(f"M{t1+32} {base-200} H{t2-32} M{t1+32} {base-180} H{t2-32}")
    P(f"M1300 {deck} H1860")
    P(f"M1300 {deck} Q{t1-120} {deck-10} {t1-32} {top+20}")
    P(f"M{t2+32} {top+20} Q{t2+120} {deck-10} 1860 {deck}")
    P(f"M{t1+32} {deck} H{t2-32}")



def _P(c, col, sw):
    return lambda d: c.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')

def palm(P, x, base, h=200, lean=1):
    P(f"M{x} {base} Q{x+18*lean} {base-h/2} {x+8*lean} {base-h}")
    tx, ty = x+8*lean, base-h
    for dx, dy in [(-70,25),(-55,-20),(-15,-45),(30,-35),(65,10),(55,45)]:
        P(f"M{tx} {ty} Q{tx+dx*0.5} {ty+dy*0.6-25} {tx+dx} {ty+dy}")

def barcelona(c, base, col, acc, sw=4):
    P = _P(c, col, sw)
    P(f"M40 {base} H1880")
    palm(P, 90, base, 190)
    # Columbus monument
    x = 260
    P(f"M{x-55} {base} V{base-50} H{x+55} V{base}")
    P(f"M{x-30} {base-50} V{base-80} H{x+30} V{base-50}")
    P(f"M{x-9} {base-80} V{base-300} H{x+9} V{base-80}")
    c.add(f'<circle cx="{x}" cy="{base-312}" r="13" fill="none" stroke="{acc}" stroke-width="{sw}"/>')
    P(f"M{x} {base-325} V{base-345} M{x} {base-338} l14 -8")
    # Arc de Triomf
    ax = 430
    P(f"M{ax} {base} V{base-190} H{ax+190} V{base}")
    P(f"M{ax+50} {base} V{base-90} A45 45 0 0 1 {ax+140} {base-90} V{base}")
    P(f"M{ax} {base-150} H{ax+190} M{ax-8} {base-190} H{ax+198}")
    for tx in (ax+10, ax+180): P(f"M{tx-10} {base-190} V{base-215} H{tx+10} V{base-190}")
    # Sagrada Familia
    def spire(x, h, w=20):
        P(f"M{x-w} {base-70} V{base-h*0.62} Q{x-w} {base-h} {x} {base-h-14} Q{x+w} {base-h} {x+w} {base-h*0.62} V{base-70}")
        for k in range(3): P(f"M{x-w*0.5} {base-h*0.35-k*28} h{w}")
    P(f"M730 {base} V{base-70} H1080 V{base}")
    for x, h in [(770,250),(830,290),(990,290),(1050,250)]: spire(x, h)
    spire(910, 360, 26)
    P(f"M910 {base-374} V{base-404} M898 {base-392} H922")
    c.add(f'<circle cx="910" cy="{base-392}" r="5" fill="{acc}"/>')
    for x in range(750, 1070, 40): P(f"M{x} {base} V{base-40}")
    # Torre Glories
    gx = 1280
    P(f"M{gx-55} {base} V{base-190} C{gx-55} {base-300} {gx+55} {base-300} {gx+55} {base-190} V{base}")
    for k in range(1, 7): P(f"M{gx-55} {base-30*k} H{gx+55}")
    # W hotel sail
    P(f"M1500 {base} V{base-270} Q1610 {base-210} 1640 {base}")
    P(f"M1530 {base} V{base-230}")
    palm(P, 1760, base, 170, -1)
    palm(P, 1830, base, 130, 1)

def online(c, base, col, acc, sw=4):
    P = _P(c, col, sw)
    # laptop
    P(f"M260 {base} H640 L600 {base-26} H300 Z")
    P(f"M300 {base-26} V{base-250} H600 V{base-26}")
    c.add(f'<path d="M430 {base-170} L430 {base-110} L485 {base-140} Z" fill="{acc}"/>')
    # globe
    gx, gy, r = 950, base-165, 160
    c.add(f'<circle cx="{gx}" cy="{gy}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}"/>')
    for rx in (r*0.35, r*0.7): c.add(f'<ellipse cx="{gx}" cy="{gy}" rx="{rx:.0f}" ry="{r}" fill="none" stroke="{col}" stroke-width="{sw*0.6}"/>')
    for dy in (-r*0.5, 0, r*0.5):
        hw = math.sqrt(r*r - dy*dy)
        P(f"M{gx-hw:.0f} {gy+dy:.0f} H{gx+hw:.0f}")
    c.add(f'<ellipse cx="{gx}" cy="{gy}" rx="{r*1.45:.0f}" ry="{r*0.38:.0f}" fill="none" stroke="{acc}" stroke-width="{sw*0.8}" transform="rotate(-18 {gx} {gy})"/>')
    for px, py in [(gx-70, gy-80), (gx+90, gy-20), (gx-20, gy+70)]:
        c.add(f'<path d="M{px} {py} c-14 -18 -14 -34 0 -40 c14 6 14 22 0 40 z" fill="{acc}"/>')
    # chat bubbles
    P(f"M1300 {base-230} h230 a18 18 0 0 1 18 18 v80 a18 18 0 0 1 -18 18 h-150 l-40 34 v-34 h-40 a18 18 0 0 1 -18 -18 v-80 a18 18 0 0 1 18 -18 z")
    for k in range(3): c.add(f'<circle cx="{1380+k*36}" cy="{base-170}" r="8" fill="{acc if k==1 else col}"/>')
    P(f"M1480 {base-90} h220 a18 18 0 0 1 18 18 v60 a18 18 0 0 1 -18 18 h-40 v30 l-36 -30 h-144 a18 18 0 0 1 -18 -18 v-60 a18 18 0 0 1 18 -18 z")
    P(f"M1510 {base-55} h150 M1510 {base-30} h100")

MOTIFS = {"london": london, "barcelona": barcelona, "online": online}

# x (local frame) of the soft sun behind the motif's main landmark
SUN_X = {"london": 1580, "barcelona": 910, "online": 950}
