#!/usr/bin/env python3
# Character sheet "Свидетель · герои" redrawn in the reference short's style:
# flat fills, one thick near-black outline, a single cel-shade side, small-pupil eyes.
import math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

W, H = 2700, 1500
GROUND = 1312
INK = "#1d1b22"
LW = 6
out = []
defs = []
_id = [0]


def nid(p):
    _id[0] += 1
    return f"{p}{_id[0]}"


def E(s):
    out.append(s)


def pts(p):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)


def poly_d(p, close=True):
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in p)
    return d + (" Z" if close else "")


# ---------------------------------------------------------------- primitives
def shape(d, fill, lw=LW, extra=""):
    E(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')


def line(d, color=INK, w=4, op=1):
    E(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')


def shaded(d, fill, shade_d, shade, lw=LW):
    """filled outlined shape with a cel-shade region clipped to it"""
    cid = nid("c")
    defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    E(f'<path d="{d}" fill="{fill}"/>')
    E(f'<path d="{shade_d}" fill="{shade}" clip-path="url(#{cid})"/>')
    E(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>')


def tube(p, w, fill, shade=None, sdx=None, sdy=None, cap="round"):
    d = poly_d(p, close=False)
    E(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 2 * LW}" stroke-linecap="{cap}" stroke-linejoin="round"/>')
    E(f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/>')
    if shade:
        mid = nid("m")
        defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
                    f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/></mask>')
        dx = w * 0.42 if sdx is None else sdx
        dy = 0 if sdy is None else sdy
        E(f'<g mask="url(#{mid})"><path d="{d}" transform="translate({dx:.1f},{dy:.1f})" fill="none" stroke="{shade}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/></g>')


def circle(x, y, r, fill, lw=LW):
    E(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{lw}"/>')


def dot(x, y, r, fill, op=1):
    E(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" opacity="{op}"/>')


def hand(x, y, ang, skin, shade, s=1.0, glove=False):
    """chunky cartoon fist: rounded block + thumb + knuckle lines"""
    E(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang}) scale({s})">')
    w, h = 40, 36
    d = f"M {-w/2} {-h/2+10} Q {-w/2} {-h/2} {-w/2+10} {-h/2} L {w/2-10} {-h/2} Q {w/2} {-h/2} {w/2} {-h/2+10} L {w/2} {h/2-12} Q {w/2} {h/2} {w/2-12} {h/2} L {-w/2+12} {h/2} Q {-w/2} {h/2} {-w/2} {h/2-12} Z"
    shaded(d, skin, f"M 6 -30 L 40 -30 L 40 40 L 6 40 Z", shade, lw=5)
    for yy in (-4, 7):
        line(f"M {-w/2+4} {yy} L {w/2-12} {yy}", INK, 3)
    shape("M -24 -8 Q -32 6 -20 14 Q -12 14 -12 4", skin, 5)
    E("</g>")


def mix(a, b, t):
    a = [int(a[i:i+2], 16) for i in (1, 3, 5)]
    b = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x+(y-x)*t):02x}" for x, y in zip(a, b))


def eye(x, y, r, px, py, lid=0.0, skin="#e9bd98"):
    """horizontal oval eye, big flat pupil, no highlight (reference style)"""
    rx, ry = r * 1.2, r * 0.9
    E(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#ffffff"/>')
    cid = nid("c")
    defs.append(f'<clipPath id="{cid}"><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/></clipPath>')
    E(f'<circle cx="{x + px*rx*0.42:.1f}" cy="{y + py*ry*0.3:.1f}" r="{r*0.56:.1f}" fill="{INK}" clip-path="url(#{cid})"/>')
    if lid > 0:
        yl = y - ry + 2 * ry * lid
        E(f'<rect x="{x-rx-2}" y="{y-ry-2}" width="{2*rx+4}" height="{yl-(y-ry)+2}" fill="{skin}" clip-path="url(#{cid})"/>')
        line(f"M {x-rx:.1f} {yl:.1f} L {x+rx:.1f} {yl:.1f}", INK, 4.5)
    E(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{INK}" stroke-width="5"/>')


def eyes(cx, y, r, px, py, lid=0.0, skin="#e9bd98"):
    gap = r * 1.2 + 3
    eye(cx - gap, y, r, px, py, lid, skin)
    eye(cx + gap, y, r, px, py, lid, skin)


def head_d(cx, top, w, h, chin=0.18, jaw=0.9):
    """flat-topped head, straight cheeks, jaw tapering to a soft round chin"""
    l, r = cx - w / 2, cx + w / 2
    b = top + h
    rt = w * 0.3
    k = top + h * 0.5
    return (f"M {l} {top+rt} Q {l} {top} {l+rt} {top} L {r-rt} {top} Q {r} {top} {r} {top+rt} "
            f"L {r} {k} C {r} {top+h*0.84} {cx+w*jaw*0.34} {b} {cx} {b} "
            f"C {cx-w*jaw*0.34} {b} {l} {top+h*0.84} {l} {k} Z")


def ear(x, y, skin, side):
    s = 1 if side > 0 else -1
    shape(f"M {x} {y-17} Q {x+s*26} {y-20} {x+s*24} {y} Q {x+s*24} {y+20} {x} {y+17} Z", skin, 5)
    E(f'<path d="M {x+s*4} {y-9} Q {x+s*15} {y-8} {x+s*14} {y+1} Q {x+s*13} {y+9} {x+s*4} {y+9} Z" fill="{mix(skin, "#000000", 0.2)}"/>')


def head(cx, top, w, h, skin, shade, chin=0.18, jaw=0.9, ears=True, eye_y=0.47, nose_y=0.68):
    if ears:
        ear(cx - w / 2 + 3, top + h * 0.5, skin, -1)
        ear(cx + w / 2 - 3, top + h * 0.5, skin, 1)
    d = head_d(cx, top, w, h, chin, jaw)
    ey, ny = top + h * eye_y, top + h * nose_y
    shade = mix(shade, "#3a2418", 0.16)
    muzzle = mix(skin, shade, 0.42)
    cid = nid("c")
    defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    E(f'<path d="{d}" fill="{skin}"/>')
    E(f'<g clip-path="url(#{cid})">')
    # lower face (below the nose) one step darker, like the reference
    E(f'<rect x="{cx-w}" y="{ny:.1f}" width="{2*w}" height="{h}" fill="{muzzle}"/>')
    # shadow side; its inner edge runs down the nose and marks the nose tip
    E(f'<path d="M {cx+w*0.16:.1f} {top-5} L {cx+w} {top-5} L {cx+w} {top+h+5} L {cx+w*0.2:.1f} {top+h+5} '
      f'L {cx+w*0.2:.1f} {ny:.1f} L {cx-w*0.1:.1f} {ny:.1f} L {cx+4:.1f} {ey+4:.1f} L {cx+w*0.12:.1f} {ey-14:.1f} Z" fill="{shade}"/>')
    E("</g>")
    E(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/>')


def shoe(x, y, color, sole, flip=False, sneaker=False):
    s = -1 if flip else 1
    E(f'<g transform="translate({x},{y}) scale({s},1)">')
    if sneaker:
        shape("M -26 2 L -26 -26 Q -10 -36 10 -26 Q 34 -18 44 -4 L 44 2 Z", color)
        shape("M -28 0 L 46 0 L 46 10 L -28 10 Z", sole, 5)
        line("M -6 -28 L 2 -20 M 4 -26 L 12 -18", "#ffffff", 3)
    else:
        shape("M -26 2 L -26 -30 L 12 -30 Q 22 -14 44 -8 Q 50 -4 48 2 Z", color)
        shape("M -28 0 L 50 0 L 50 9 L -28 9 Z", sole, 5)
    E("</g>")


def ground_shadow(cx, rx=150):
    E(f'<ellipse cx="{cx}" cy="{GROUND+16}" rx="{rx}" ry="16" fill="#000" opacity="0.28"/>')


def blush(x, y):
    E(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="6" fill="#e8606a" opacity="0.45"/>')


# ---------------------------------------------------------------- text -> paths
FONTS = {800: TTFont("/home/claude/mont800.ttf"), 600: TTFont("/home/claude/mont600.ttf")}


def text(s, size, cx, base, fill, weight=800, track=0.0):
    f = FONTS[weight]
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm
    sc = size / upm
    names = [cmap.get(ord(c), ".notdef") for c in s]
    adv = [gs[n].width * sc + track * size for n in names]
    total = sum(adv) - track * size
    x = cx - total / 2
    parts = []
    for n, a in zip(names, adv):
        pen = SVGPathPen(gs)
        gs[n].draw(TransformPen(pen, (sc, 0, 0, -sc, x, base)))
        parts.append(pen.getCommands())
        x += a
    E(f'<path d="{" ".join(parts)}" fill="{fill}"/>')
    return total


def tag(s, cx, cy, border):
    f = FONTS[800]
    # measure
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    size = 40
    wtxt = sum(gs[cmap.get(ord(c), ".notdef")].width for c in s) * size / f["head"].unitsPerEm + 0.04 * size * (len(s) - 1)
    w, h = wtxt + 64, 70
    E(f'<rect x="{cx-w/2:.1f}" y="{cy-h/2}" width="{w:.1f}" height="{h}" rx="16" fill="#141217" stroke="{border}" stroke-width="5"/>')
    text(s, size, cx, cy + 14.5, "#ffffff", 800, track=0.04)


# ================================================================= scene
def background():
    defs.append('<radialGradient id="bg" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#3a3540"/>'
                '<stop offset="0.65" stop-color="#26232b"/><stop offset="1" stop-color="#151318"/></radialGradient>')
    E(f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#bg)"/>')
    # floor band
    E(f'<rect x="0" y="{GROUND}" width="{W}" height="{H-GROUND}" fill="#1b191f"/>')
    E(f'<path d="M 0 {GROUND} L {W} {GROUND}" stroke="#4a4552" stroke-width="4"/>')
    # soft snow specks like the reference
    import random
    rnd = random.Random(7)
    for _ in range(140):
        x, y = rnd.uniform(0, W), rnd.uniform(0, GROUND - 20)
        r = rnd.choice([2.5, 3, 3.5, 4, 5])
        dot(x, y, r, "#ffffff", rnd.uniform(0.25, 0.6))
    for _ in range(10):
        x, y = rnd.uniform(0, W), rnd.uniform(150, GROUND - 100)
        dot(x, y, rnd.uniform(16, 30), "#ffffff", 0.06)


# ---------------------------------------------------------------- 1. ТЫ (14)
def you(cx=330):
    skin, sk2 = "#f0c9a5", "#d9ab86"
    hood, hood2 = "#2a9d8f", "#1f7a70"
    jeans, jeans2 = "#3b4a6e", "#2c3856"
    ground_shadow(cx, 120)
    # legs
    tube([(cx - 22, 1010), (cx - 28, 1150), (cx - 30, 1290)], 42, jeans, jeans2)
    tube([(cx + 22, 1010), (cx + 30, 1150), (cx + 34, 1290)], 42, jeans, jeans2)
    shoe(cx - 34, 1314, "#d0392f", "#f4f1ea", flip=True, sneaker=True)
    shoe(cx + 36, 1314, "#d0392f", "#f4f1ea", sneaker=True)
    # back arm (viewer left) hanging
    tube([(cx - 56, 785), (cx - 74, 895)], 36, hood, hood2)
    tube([(cx - 74, 895), (cx - 70, 985)], 34, hood, hood2)
    shape(f"M {cx-90} 975 L {cx-52} 975 L {cx-52} 995 L {cx-90} 995 Z", hood2, 5)  # cuff
    hand(cx - 70, 1012, 4, skin, sk2, 0.9)
    # torso: hoodie
    d = f"M {cx-62} 790 Q {cx-62} 762 {cx-34} 758 L {cx+34} 758 Q {cx+62} 762 {cx+62} 790 L {cx+60} 1000 L {cx-60} 1000 Z"
    shaded(d, hood, f"M {cx+22} 700 L {cx+90} 700 L {cx+90} 1040 L {cx+18} 1040 Z", hood2)
    shape(f"M {cx-62} 988 L {cx+62} 988 L {cx+62} 1018 L {cx-62} 1018 Z", hood2, 5)  # waistband
    shape(f"M {cx-40} 905 L {cx+40} 905 L {cx+48} 970 L {cx-48} 970 Z", hood2, 4)  # kangaroo pocket
    # hood around neck
    shape(f"M {cx-46} 762 Q {cx} 800 {cx+46} 762 Q {cx+40} 742 {cx} 744 Q {cx-40} 742 {cx-46} 762 Z", hood2, 5)
    line(f"M {cx-12} 782 L {cx-14} 838", "#f4f1ea", 4)
    line(f"M {cx+12} 782 L {cx+14} 838", "#f4f1ea", 4)
    dot(cx - 14, 840, 4, "#f4f1ea"); dot(cx + 14, 840, 4, "#f4f1ea")
    # neck
    shape(f"M {cx-14} 730 L {cx+14} 730 L {cx+14} 760 L {cx-14} 760 Z", skin, 5)
    # front arm holding phone up
    tube([(cx + 56, 785), (cx + 80, 880)], 36, hood, hood2)
    tube([(cx + 80, 880), (cx + 28, 868)], 34, hood, hood2, sdx=0, sdy=12)
    # phone
    E(f'<g transform="translate({cx+14},842) rotate(-14)">')
    shape("M -14 -34 L 14 -34 Q 18 -34 18 -30 L 18 30 Q 18 34 14 34 L -14 34 Q -18 34 -18 30 L -18 -30 Q -18 -34 -14 -34 Z", "#22252b", 5)
    E('<rect x="-12" y="-27" width="24" height="50" rx="3" fill="#8fd3e8"/>')
    E("</g>")
    hand(cx + 22, 872, -80, skin, sk2, 0.9)
    # head
    top, w, h = 612, 92, 118
    head(cx, top, w, h, skin, sk2, chin=0.22, jaw=0.86)
    # hair: blond messy mop with jagged fringe
    shape(f"M {cx-52} {top+46} Q {cx-58} {top-14} {cx-8} {top-16} Q {cx+50} {top-22} {cx+54} {top+40} "
          f"L {cx+40} {top+30} L {cx+32} {top+44} L {cx+18} {top+26} L {cx+6} {top+40} L {cx-8} {top+24} "
          f"L {cx-20} {top+40} L {cx-30} {top+26} L {cx-40} {top+44} Z", "#e7c160")
    shape(f"M {cx-4} {top-14} Q {cx+6} {top-42} {cx+22} {top-36} Q {cx+8} {top-30} {cx+10} {top-14}", "#e7c160", 5)
    line(f"M {cx-30} {top+4} Q {cx-12} {top-6} {cx+4} {top+4}", "#c9a043", 4)
    # face
    eyes(cx, top + 56, 13, 0, -0.2)
    line(f"M {cx-32} {top+38} Q {cx-20} {top+32} {cx-8} {top+38}", INK, 5)
    line(f"M {cx+4} {top+38} Q {cx+16} {top+32} {cx+28} {top+38}", INK, 5)
    blush(cx - 34, top + 82); blush(cx + 32, top + 82)
    for fx, fy in ((-38, 78), (-31, 84), (31, 78), (37, 85)):
        dot(cx + fx, top + fy, 2, "#b5654e")
    E(f'<ellipse cx="{cx}" cy="{top+98}" rx="7" ry="8" fill="#5a1a20" stroke="{INK}" stroke-width="4"/>')


# ---------------------------------------------------------------- shared face of the neighbour
def neighbour_face(cx, top, w, h, skin, sk2, night=False):
    head(cx, top, w, h, skin, sk2, chin=0.16, jaw=1.0, eye_y=0.47, nose_y=0.68)
    if night:
        # stubble
        for i in range(26):
            a = i * 2.399
            rr = 0.5 + 0.5 * ((i * 37) % 11) / 11
            x = cx + math.cos(a) * 38 * rr
            y = top + h - 22 + math.sin(a) * 12 * rr
            dot(x, y, 2, "#6d5a4e", 0.7)
        # under-eye bags
        line(f"M {cx-32} {top+76} Q {cx-22} {top+82} {cx-12} {top+76}", "#9b7a66", 3)
        line(f"M {cx+10} {top+76} Q {cx+20} {top+82} {cx+30} {top+76}", "#9b7a66", 3)
        eyes(cx, top + 60, 13, 1.0, 0.1, lid=0.4, skin=skin)
        line(f"M {cx-40} {top+42} L {cx-10} {top+50}", INK, 7)
        line(f"M {cx+8} {top+50} L {cx+38} {top+42}", INK, 7)
        line(f"M {cx-12} {top+114} Q {cx+4} {top+112} {cx+16} {top+108}", INK, 4.5)
    else:
        eyes(cx, top + 60, 13, -0.7, 0)
        line(f"M {cx-38} {top+44} Q {cx-24} {top+38} {cx-10} {top+44}", INK, 6)
        line(f"M {cx+8} {top+44} Q {cx+22} {top+38} {cx+36} {top+44}", INK, 6)
    # nose (same on both — same man)
    if not night:
        # moustache + calm smile
        shape(f"M {cx-26} {top+100} Q {cx-14} {top+90} {cx} {top+96} Q {cx+14} {top+90} {cx+26} {top+100} Q {cx+12} {top+104} {cx} {top+100} Q {cx-12} {top+104} {cx-26} {top+100} Z", "#5a3b26", 4)
        line(f"M {cx-12} {top+112} Q {cx} {top+118} {cx+12} {top+112}", INK, 4)
    else:
        # same moustache, unkempt
        shape(f"M {cx-26} {top+97} Q {cx-14} {top+88} {cx} {top+94} Q {cx+14} {top+88} {cx+26} {top+97} Q {cx+12} {top+101} {cx} {top+97} Q {cx-12} {top+101} {cx-26} {top+97} Z", "#5c5550", 4)


# ---------------------------------------------------------------- 2. СОСЕД — капитан, днём
def cop(cx=870):
    skin, sk2 = "#e9bd98", "#cf9f7b"
    blue, blue2 = "#40568c", "#30426f"
    pants, pants2 = "#2f3a5e", "#242d4a"
    ground_shadow(cx, 160)
    # legs with red side stripe
    for sx, kx in ((-34, -40), (34, 42)):
        tube([(cx + sx, 990), (cx + kx, 1150), (cx + sx * 1.15, 1288)], 60, pants, pants2)
        line(f"M {cx+sx-22} 1000 L {cx+kx-25} 1150 L {cx+sx*1.15-25} 1280" if sx < 0 else
             f"M {cx+sx+22} 1000 L {cx+kx+25} 1150 L {cx+sx*1.15+25} 1280", "#c8323a", 6)
    shoe(cx - 46, 1314, "#17161b", "#0c0b0e", flip=True)
    shoe(cx + 48, 1314, "#17161b", "#0c0b0e")
    # torso
    d = f"M {cx-100} 700 Q {cx-104} 660 {cx-62} 652 L {cx+62} 652 Q {cx+104} 660 {cx+100} 700 L {cx+90} 1000 L {cx-90} 1000 Z"
    shaded(d, blue, f"M {cx+40} 600 L {cx+140} 600 L {cx+140} 1040 L {cx+34} 1040 Z", blue2)
    # shirt + tie V
    shape(f"M {cx-34} 652 L {cx+34} 652 L {cx} 730 Z", "#c9d6ea", 5)
    shape(f"M {cx-9} 664 L {cx+9} 664 L {cx+8} 712 L {cx} 726 L {cx-8} 712 Z", "#1f2843", 4)
    # lapels
    shape(f"M {cx-34} 652 L {cx-52} 668 L {cx-6} 742 L {cx} 730 Z", blue, 5)
    shape(f"M {cx+34} 652 L {cx+52} 668 L {cx+6} 742 L {cx} 730 Z", blue2, 5)
    # buttons, pockets, badge, belt
    for y in (770, 830, 890):
        circle(cx + 4, y, 6, "#e2b33d", 3)
    shape(f"M {cx-78} 770 L {cx-28} 770 L {cx-28} 800 L {cx-78} 800 Z", blue2, 4)
    shape(f"M {cx+30} 770 L {cx+80} 770 L {cx+80} 800 L {cx+30} 800 Z", blue2, 4)
    shape(f"M {cx-64} 712 L {cx-40} 712 L {cx-40} 732 Q {cx-52} 744 {cx-64} 732 Z", "#e2b33d", 4)
    dot(cx - 52, 724, 4, "#c8323a")
    shape(f"M {cx-92} 950 L {cx+92} 950 L {cx+91} 976 L {cx-91} 976 Z", "#1f1d22", 5)
    shape(f"M {cx-14} 948 L {cx+14} 948 L {cx+14} 978 L {cx-14} 978 Z", "#b9bfc9", 4)
    # epaulettes
    shape(f"M {cx-96} 664 L {cx-50} 660 L {cx-50} 682 L {cx-98} 686 Z", "#2a375c", 4)
    shape(f"M {cx+96} 664 L {cx+50} 660 L {cx+50} 682 L {cx+98} 686 Z", "#2a375c", 4)
    for ex in (-84, -70, -60):
        dot(cx + ex, 673, 3.5, "#e2b33d")
    for ex in (60, 70, 84):
        dot(cx + ex, 673, 3.5, "#e2b33d")
    # left arm akimbo
    tube([(cx - 92, 690), (cx - 150, 820)], 54, blue, blue2, sdx=-14, sdy=18)
    tube([(cx - 150, 820), (cx - 98, 935)], 50, blue, blue2)
    hand(cx - 92, 940, -30, skin, sk2)
    # right arm raised, checking wristwatch
    tube([(cx + 92, 690), (cx + 140, 830)], 54, blue, blue2)
    tube([(cx + 140, 830), (cx + 60, 812)], 50, blue, blue2, sdx=0, sdy=16)
    shape(f"M {cx+70} 795 L {cx+84} 795 L {cx+86} 830 L {cx+72} 830 Z", "#2a2a2f", 4)
    circle(cx + 78, 810, 9, "#f4f1ea", 4)
    hand(cx + 44, 806, -95, skin, sk2)
    # neck + head
    shape(f"M {cx-20} 615 L {cx+20} 615 L {cx+20} 656 L {cx-20} 656 Z", skin, 5)
    top, w, h = 510, 104, 128
    neighbour_face(cx, top, w, h, skin, sk2)
    # cap
    shape(f"M {cx-58} {top+18} Q {cx-70} {top-30} {cx-30} {top-40} L {cx+34} {top-40} Q {cx+74} {top-30} {cx+60} {top+18} Z", "#2c3a63")
    shape(f"M {cx-58} {top+4} L {cx+60} {top+4} L {cx+60} {top+24} L {cx-58} {top+24} Z", "#c8323a", 5)
    shape(f"M {cx-56} {top+24} Q {cx} {top+48} {cx+58} {top+24} L {cx+52} {top+20} L {cx-50} {top+20} Z", "#141318", 5)
    shape(f"M {cx-10} {top-18} L {cx+10} {top-18} L {cx+10} {top+2} L {cx} {top+10} L {cx-10} {top+2} Z", "#e2b33d", 4)


# ---------------------------------------------------------------- 3. СОСЕД — в 02:47, с лопатой
def night(cx=1410):
    skin, sk2 = "#d8b392", "#b99475"
    jac, jac2 = "#4b4e56", "#383a41"
    pants, pants2 = "#2c2e34", "#212227"
    ground_shadow(cx, 160)
    for sx, kx in ((-34, -42), (34, 40)):
        tube([(cx + sx, 990), (cx + kx, 1150), (cx + sx * 1.15, 1288)], 60, pants, pants2)
    # wet snow / mud on knees
    E(f'<ellipse cx="{cx-42}" cy="1150" rx="22" ry="14" fill="#5a4636" opacity="0.8"/>')
    E(f'<ellipse cx="{cx+44}" cy="1158" rx="18" ry="11" fill="#5a4636" opacity="0.8"/>')
    shoe(cx - 46, 1314, "#1c1b20", "#0c0b0e", flip=True)
    shoe(cx + 48, 1314, "#1c1b20", "#0c0b0e")
    E(f'<path d="M {cx-80} 1290 q 10 -8 20 0 q 10 -8 22 0 M {cx+30} 1290 q 10 -8 20 0 q 10 -8 22 0" fill="none" stroke="#5a4636" stroke-width="7" stroke-linecap="round"/>')
    # back arm (viewer left) down to the low hand on the handle
    tube([(cx - 92, 690), (cx - 120, 800)], 54, jac, jac2, sdx=-14, sdy=14)
    # torso: quilted work jacket
    d = f"M {cx-100} 700 Q {cx-104} 660 {cx-62} 652 L {cx+62} 652 Q {cx+104} 660 {cx+100} 700 L {cx+94} 1010 L {cx-94} 1010 Z"
    shaded(d, jac, f"M {cx+40} 600 L {cx+140} 600 L {cx+140} 1050 L {cx+34} 1050 Z", jac2)
    cid = nid("c")
    defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    E(f'<g clip-path="url(#{cid})">')
    for y in range(720, 1010, 46):
        line(f"M {cx-110} {y} L {cx+110} {y}", "#2b2d33", 3.5)
    E("</g>")
    line(f"M {cx} 660 L {cx} 1008", INK, 4)
    shape(f"M {cx-46} 650 L {cx+46} 650 L {cx+52} 676 Q {cx} 694 {cx-52} 676 Z", "#3a3c43", 5)  # collar
    # dark stains
    for sx, sy, rx, ry in ((-50, 880, 16, 10), (40, 940, 13, 9), (-20, 975, 9, 6), (62, 800, 8, 6)):
        E(f'<ellipse cx="{cx+sx}" cy="{sy}" rx="{rx}" ry="{ry}" fill="#6b4a33" opacity="0.85"/>')
    # neck + head
    shape(f"M {cx-20} 615 L {cx+20} 615 L {cx+20} 656 L {cx-20} 656 Z", skin, 5)
    top, w, h = 510, 104, 128
    neighbour_face(cx, top, w, h, skin, sk2, night=True)
    # balding: grey side tufts + a few strands on top
    shape(f"M {cx-54} {top+52} Q {cx-60} {top+14} {cx-34} {top+4} L {cx-30} {top+22} Q {cx-44} {top+30} {cx-42} {top+52} Z", "#8e8a86", 5)
    shape(f"M {cx+54} {top+52} Q {cx+60} {top+14} {cx+34} {top+4} L {cx+30} {top+22} Q {cx+44} {top+30} {cx+42} {top+52} Z", "#8e8a86", 5)
    line(f"M {cx-18} {top+4} Q {cx} {top-6} {cx+16} {top+6}", "#6f6b67", 3)
    line(f"M {cx-10} {top+10} Q {cx+6} {top+2} {cx+20} {top+12}", "#6f6b67", 3)
    # shovel over the shoulder: handle from low hand up behind the right shoulder
    p1 = (cx - 104, 905)
    p2 = (cx + 150, 560)
    tube([p1, p2], 14, "#8a5a32", None)
    E(f'<g transform="translate({p2[0]},{p2[1]}) rotate(36)">')
    shape("M -14 -8 L 14 -8 L 12 -30 L -12 -30 Z", "#7c8087", 5)
    shape("M -34 -30 L 34 -30 L 30 -96 Q 0 -120 -30 -96 Z", "#9aa0a8")
    E('<path d="M -30 -40 Q 0 -30 30 -44 L 28 -70 Q 0 -60 -28 -70 Z" fill="#5a4636" opacity="0.85"/>')
    line("M 0 -36 L 0 -100", "#6e737a", 3)
    E("</g>")
    # low hand
    tube([(cx - 120, 800), (cx - 100, 895)], 50, jac, jac2)
    hand(cx - 102, 905, 40, "#2b2a2e", "#1c1b1f")
    # front arm (viewer right) up to the handle at the shoulder
    tube([(cx + 92, 690), (cx + 122, 790)], 54, jac, jac2)
    tube([(cx + 122, 790), (cx + 56, 750)], 50, jac, jac2, sdx=0, sdy=16)
    hand(cx + 46, 742, -60, "#2b2a2e", "#1c1b1f")


# ---------------------------------------------------------------- 4. МАМА — медсестра
def mom(cx=1930):
    skin, sk2 = "#efc8a6", "#d5a985"
    scrub, scrub2 = "#7fb6c7", "#5f95a7"
    ground_shadow(cx, 130)
    for sx, kx in ((-26, -30), (26, 30)):
        tube([(cx + sx, 1000), (cx + kx, 1150), (cx + sx * 1.1, 1290)], 46, scrub, scrub2)
    # white clogs
    shoe(cx - 32, 1314, "#f1efe9", "#c9c6bf", flip=True, sneaker=True)
    shoe(cx + 34, 1314, "#f1efe9", "#c9c6bf", sneaker=True)
    # torso
    d = f"M {cx-74} 735 Q {cx-76} 702 {cx-44} 698 L {cx+44} 698 Q {cx+76} 702 {cx+74} 735 L {cx+68} 1010 L {cx-68} 1010 Z"
    shaded(d, scrub, f"M {cx+26} 650 L {cx+110} 650 L {cx+110} 1050 L {cx+22} 1050 Z", scrub2)
    shape(f"M {cx-28} 698 L {cx+28} 698 L {cx} 752 Z", skin, 5)  # V neck
    shape(f"M {cx-62} 790 L {cx-22} 790 L {cx-22} 830 L {cx-62} 830 Z", scrub2, 4)  # pocket
    line(f"M {cx-52} 776 L {cx-52} 800", "#c8323a", 5)
    line(f"M {cx-40} 772 L {cx-40} 800", "#2f63b8", 5)
    shape(f"M {cx+24} 784 L {cx+62} 784 L {cx+62} 810 L {cx+24} 810 Z", "#f4f1ea", 4)  # badge
    E(f'<rect x="{cx+30}" y="790" width="12" height="14" fill="{scrub}"/>')
    line(f"M {cx+46} 794 L {cx+56} 794 M {cx+46} 801 L {cx+54} 801", "#555", 2.5)
    # stethoscope
    line(f"M {cx-36} 704 Q {cx-48} 780 {cx-6} 812 Q {cx+10} 822 {cx+14} 840", "#3a3d44", 6)
    line(f"M {cx+36} 704 Q {cx+38} 760 {cx+14} 800", "#3a3d44", 6)
    circle(cx + 16, 848, 10, "#b9bfc9", 4)
    # arms: short sleeves then skin, hands meet at the bag
    for s in (-1, 1):
        tube([(cx + s * 68, 728), (cx + s * 92, 790)], 42, scrub, scrub2)
        tube([(cx + s * 94, 812), (cx + s * 100, 870), (cx + s * 52, 912)], 32, skin, sk2)
        tube([(cx + s * 68, 728), (cx + s * 92, 790)], 42, scrub, scrub2, cap="butt")
    # bag
    line(f"M {cx-34} 908 Q {cx} 862 {cx+34} 908", INK, 6)
    shape(f"M {cx-52} 908 L {cx+52} 908 L {cx+58} 986 L {cx-58} 986 Z", "#8a3a4f")
    line(f"M {cx-50} 930 L {cx+50} 930", "#6a2a3c", 4)
    hand(cx - 44, 912, 10, skin, sk2, 0.85)
    hand(cx + 44, 912, -10, skin, sk2, 0.85)
    # neck + head
    shape(f"M {cx-15} 662 L {cx+15} 662 L {cx+15} 702 L {cx-15} 702 Z", skin, 5)
    top, w, h = 552, 92, 120
    # bun behind
    circle(cx + 4, top - 14, 26, "#8f4224")
    head(cx, top, w, h, skin, sk2, chin=0.28, jaw=0.8)
    shape(f"M {cx-52} {top+64} Q {cx-60} {top-10} {cx} {top-10} Q {cx+58} {top-10} {cx+52} {top+60} "
          f"Q {cx+40} {top+20} {cx+8} {top+16} Q {cx-20} {top+30} {cx-38} {top+28} Q {cx-44} {top+44} {cx-52} {top+64} Z", "#8f4224")
    line(f"M {cx-20} {top+2} Q {cx+10} {top-4} {cx+34} {top+10}", "#6e2f17", 4)
    # glasses + tired eyes
    eyes(cx, top + 57, 11, 0.4, 0.2, lid=0.3, skin=skin)
    E(f'<rect x="{cx-37}" y="{top+44}" width="32" height="26" rx="9" fill="none" stroke="#2f6b5c" stroke-width="4.5"/>')
    E(f'<rect x="{cx+5}" y="{top+44}" width="32" height="26" rx="9" fill="none" stroke="#2f6b5c" stroke-width="4.5"/>')
    line(f"M {cx-5} {top+52} L {cx+5} {top+52}", "#2f6b5c", 4)
    line(f"M {cx-34} {top+32} Q {cx-22} {top+28} {cx-10} {top+34}", "#5a2a16", 5)
    line(f"M {cx+8} {top+34} Q {cx+20} {top+28} {cx+32} {top+32}", "#5a2a16", 5)
    line(f"M {cx-9} {top+100} L {cx+9} {top+100}", INK, 4.5)
    blush(cx - 30, top + 88); blush(cx + 30, top + 88)


# ---------------------------------------------------------------- 5. ЛИЗА
def liza(cx=2400):
    skin, sk2 = "#f3cdb0", "#dcae8e"
    sw, sw2 = "#efe3c4", "#d4c49e"
    hair = "#2b1e19"
    ground_shadow(cx, 110)
    # braids behind
    for s in (-1, 1):
        for i in range(4):
            circle(cx + s * 50, 660 + i * 30, 15, hair, 4.5)
        circle(cx + s * 50, 780, 8, "#c8323a", 3.5)
    # legs in black tights
    tube([(cx - 20, 1060), (cx - 24, 1170), (cx - 26, 1290)], 34, "#2d2a33", "#211f26")
    tube([(cx + 20, 1060), (cx + 24, 1170), (cx + 28, 1290)], 34, "#2d2a33", "#211f26")
    shoe(cx - 30, 1314, "#6b2b3a", "#1a1416", flip=True)
    shoe(cx + 32, 1314, "#6b2b3a", "#1a1416")
    # plaid skirt
    d = f"M {cx-58} 960 L {cx+58} 960 L {cx+78} 1068 L {cx-78} 1068 Z"
    shaded(d, "#8a2b3c", f"M {cx+20} 940 L {cx+120} 940 L {cx+120} 1090 L {cx+18} 1090 Z", "#6e2030")
    cid = nid("c")
    defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    E(f'<g clip-path="url(#{cid})">')
    for i in range(-4, 5):
        line(f"M {cx+i*22} 962 L {cx+i*30} 1068", "#d9a63a", 2.5, 0.7)
    line(f"M {cx-90} 1010 L {cx+90} 1010", "#d9a63a", 2.5, 0.7)
    E("</g>")
    E(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/>')
    # sweater
    d = f"M {cx-58} 762 Q {cx-60} 728 {cx-34} 724 L {cx+34} 724 Q {cx+60} 728 {cx+58} 762 L {cx+56} 972 L {cx-56} 972 Z"
    shaded(d, sw, f"M {cx+18} 680 L {cx+90} 680 L {cx+90} 1000 L {cx+14} 1000 Z", sw2)
    shape(f"M {cx-26} 724 Q {cx} 748 {cx+26} 724 L {cx+20} 716 L {cx-20} 716 Z", sw2, 5)
    line(f"M {cx-56} 948 L {cx+56} 948", sw2, 4)
    # arms hugging the folder
    for s in (-1, 1):
        tube([(cx + s * 52, 756), (cx + s * 74, 862), (cx + s * 30, 892)], 34, sw, sw2)
    # folder
    E(f'<g transform="rotate(-4 {cx} 880)">')
    shape(f"M {cx-46} 812 L {cx+46} 812 L {cx+46} 948 L {cx-46} 948 Z", "#2f5fae")
    shape(f"M {cx-28} 840 L {cx+28} 840 L {cx+28} 868 L {cx-28} 868 Z", "#f4f1ea", 4)
    line(f"M {cx-18} 850 L {cx+18} 850 M {cx-18} 858 L {cx+8} 858", "#777", 2.5)
    E("</g>")
    hand(cx - 26, 892, 20, skin, sk2, 0.8)
    hand(cx + 28, 886, -20, skin, sk2, 0.8)
    # neck + head
    shape(f"M {cx-12} 690 L {cx+12} 690 L {cx+12} 728 L {cx-12} 728 Z", skin, 5)
    top, w, h = 584, 86, 112
    head(cx, top, w, h, skin, sk2, chin=0.3, jaw=0.78)
    # hair cap with middle parting
    shape(f"M {cx-50} {top+70} Q {cx-58} {top-14} {cx} {top-12} Q {cx+58} {top-14} {cx+50} {top+70} "
          f"Q {cx+44} {top+30} {cx+24} {top+18} Q {cx+8} {top+12} {cx} {top+2} Q {cx-8} {top+12} {cx-24} {top+18} Q {cx-44} {top+30} {cx-50} {top+70} Z", hair)
    shape(f"M {cx-36} {top+8} L {cx-14} {top} L {cx-12} {top+10} L {cx-34} {top+18} Z", "#c8323a", 4)
    # worried face, glancing to the side
    eyes(cx, top + 56, 12, -0.9, 0.1)
    line(f"M {cx-32} {top+38} Q {cx-22} {top+34} {cx-8} {top+30}", INK, 5)
    line(f"M {cx+8} {top+30} Q {cx+22} {top+34} {cx+32} {top+38}", INK, 5)
    line(f"M {cx-8} {top+94} Q {cx} {top+91} {cx+8} {top+95}", INK, 4.5)
    blush(cx - 28, top + 84); blush(cx + 28, top + 84)


# ---------------------------------------------------------------- labels
def labels():
    text("СВИДЕТЕЛЬ · ГЕРОИ", 60, W / 2, 112, "#ffffff", 800, track=0.02)
    data = [(330, "ТЫ", "#2a9d8f", "14 лет · видел всё из окна"),
            (870, "СОСЕД", "#5b8ff0", "капитан полиции · днём"),
            (1410, "СОСЕД", "#e5484d", "в 02:47 · с лопатой"),
            (1930, "МАМА", "#7fb6c7", "медсестра · ночные смены"),
            (2400, "ЛИЗА", "#e3b23c", "его дочь · твоя одноклассница")]
    for x, name, col, cap in data:
        tag(name, x, 205, col)
        text(cap, 26, x, 1420, "#c9cbd6", 600)


background()
you(); cop(); night(); mom(); liza()
labels()

svg = (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
       f'<defs>{"".join(defs)}</defs>\n' + "\n".join(out) + "\n</svg>\n")
open("/home/claude/Svidetel_geroi.svg", "w").write(svg)
print(len(svg))
