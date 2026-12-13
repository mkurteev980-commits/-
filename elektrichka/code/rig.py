#!/usr/bin/env python3
# Rigged versions of the five "Свидетель" heroes: every limb is solved with two-bone IK
# from a pose dict, so the same characters can be put through a library of moves.
import math, sys
sys.path.insert(0, "/home/claude")
from prims import *  # noqa
import prims

FPS = 25


# ------------------------------------------------------------------ math
def ik(S, T, a, b, bend):
    """two-bone IK: shoulder S, target T, lengths a,b; bend=+1/-1 picks the elbow side"""
    dx, dy = T[0] - S[0], T[1] - S[1]
    d = math.hypot(dx, dy)
    d = max(1e-3, min(d, a + b - 0.5))
    ux, uy = dx / d, dy / d
    x = (a * a - b * b + d * d) / (2 * d)
    hh = math.sqrt(max(0.0, a * a - x * x))
    # perpendicular
    px, py = -uy * bend, ux * bend
    E_ = (S[0] + ux * x + px * hh, S[1] + uy * x + py * hh)
    W_ = (S[0] + ux * d, S[1] + uy * d)
    return E_, W_


def ang_of(v):
    return math.degrees(math.atan2(-v[0], v[1]))


def lerp(a, b, t):
    return a + (b - a) * t


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ hands
def hand_open(x, y, ang, skin, shade, s=1.0, mirror=False):
    m = -1 if mirror else 1
    E(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s*m},{s})">')
    for fx, ln in ((-14, 30), (-4, 36), (6, 34), (15, 27)):
        tube([(fx, 8), (fx * 1.15, 8 + ln)], 10, skin)
    tube([(-20, -2), (-34, 18)], 11, skin)
    d = "M -21 -12 Q -21 -20 -12 -20 L 12 -20 Q 21 -20 21 -12 L 21 12 Q 21 20 12 20 L -12 20 Q -21 20 -21 12 Z"
    shaded(d, skin, "M 6 -30 L 40 -30 L 40 40 L 6 40 Z", shade, lw=5)
    E("</g>")


def hand_point(x, y, ang, skin, shade, s=1.0, mirror=False):
    m = -1 if mirror else 1
    E(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s*m},{s})">')
    tube([(-12, 6), (-14, 46)], 11, skin)
    E("</g>")
    hand(x, y, ang, skin, shade, s) if not mirror else hand_m(x, y, ang, skin, shade, s)


def hand_m(x, y, ang, skin, shade, s=1.0):
    E(f'<g transform="translate({x:.1f},{y:.1f}) scale(-1,1)">')
    hand(0, 0, -ang, skin, shade, s)
    E("</g>")


def draw_hand(kind, x, y, ang, skin, shade, s, mirror):
    if kind == "open":
        hand_open(x, y, ang, skin, shade, s, mirror)
    elif kind == "point":
        hand_point(x, y, ang, skin, shade, s, mirror)
    else:
        (hand_m if mirror else hand)(x, y, ang, skin, shade, s)


# ------------------------------------------------------------------ face
def face(cx, top, w, h, skin, sk2, sp, P):
    head(cx, top, w, h, skin, sk2, chin=0.2, jaw=sp.get("jaw", 0.9))
    if sp.get("stubble"):
        for i in range(26):
            a = i * 2.399
            rr = 0.5 + 0.5 * ((i * 37) % 11) / 11
            dot(cx + math.cos(a) * 38 * rr, top + h - 22 + math.sin(a) * 12 * rr, 2, "#6d5a4e", 0.7)
    if sp.get("bags"):
        line(f"M {cx-32} {top+h*0.6} Q {cx-20} {top+h*0.64} {cx-8} {top+h*0.6}", "#9b7a66", 3)
        line(f"M {cx+8} {top+h*0.6} Q {cx+20} {top+h*0.64} {cx+32} {top+h*0.6}", "#9b7a66", 3)
    if prims.DETAIL[0]:
        E(f'<ellipse cx="{cx-w*0.22:.1f}" cy="{top+h*0.3:.1f}" rx="{w*0.18:.1f}" ry="{h*0.12:.1f}" fill="#ffffff" opacity="0.16"/>')
        nx, ny = cx + 2, top + h * 0.66
        E(f'<path d="M {nx-8} {ny} Q {nx} {ny+7} {nx+8} {ny}" fill="none" stroke="{sk2}" stroke-width="3.5" stroke-linecap="round"/>')
        dot(nx - 5, ny + 1, 2.2, prims.INK, 0.5); dot(nx + 5, ny + 1, 2.2, prims.INK, 0.5)
    lid = max(sp.get("lid", 0.0) * (1 - P["wide"]), P["blink"])
    ey = top + h * 0.47
    eyes(cx, ey, sp.get("er", 13), P["gx"], P["gy"], lid=lid, skin=skin)
    # brows
    by = ey - 22 - P["brow"] * 8
    bc = sp.get("brow_c", INK)
    st = sp.get("brow", "flat")
    if st == "angry" and P["wide"] < 0.5:
        line(f"M {cx-38} {by-4} L {cx-8} {by+5}", bc, 7)
        line(f"M {cx+8} {by+5} L {cx+38} {by-4}", bc, 7)
    elif st == "worried" or P["wide"] >= 0.5:
        line(f"M {cx-34} {by+2} Q {cx-22} {by-2} {cx-8} {by-6}", bc, 6)
        line(f"M {cx+8} {by-6} Q {cx+22} {by-2} {cx+34} {by+2}", bc, 6)
    else:
        line(f"M {cx-36} {by} Q {cx-22} {by-6} {cx-8} {by}", bc, 6)
        line(f"M {cx+8} {by} Q {cx+22} {by-6} {cx+36} {by}", bc, 6)
    if sp.get("blush"):
        blush(cx - w * 0.33, top + h * 0.72); blush(cx + w * 0.33, top + h * 0.72)
    if sp.get("freckles"):
        for fx, fy in ((-38, 0.66), (-31, 0.71), (31, 0.66), (37, 0.72)):
            dot(cx + fx, top + h * fy, 2, "#b5654e")
    my = top + h * 0.83
    mouth = P["mouth"] or sp.get("mouth", "line")
    if sp.get("moustache"):
        mc = sp["moustache"]
        yy = top + h * 0.76
        shape(f"M {cx-26} {yy} Q {cx-14} {yy-10} {cx} {yy-4} Q {cx+14} {yy-10} {cx+26} {yy} Q {cx+12} {yy+4} {cx} {yy} Q {cx-12} {yy+4} {cx-26} {yy} Z", mc, 4)
        my = top + h * 0.87
    if mouth == "o":
        E(f'<ellipse cx="{cx}" cy="{my+2}" rx="7" ry="9" fill="#5a1a20" stroke="{INK}" stroke-width="4"/>')
    elif mouth == "talk":
        o = P["talk"]
        E(f'<ellipse cx="{cx}" cy="{my+o*3}" rx="{8+o*2}" ry="{1.5+o*7}" fill="#5a1a20" stroke="{INK}" stroke-width="4"/>')
    elif mouth == "smile":
        E(f'<path d="M {cx-12} {my-2} Q {cx} {my+12} {cx+12} {my-2} Z" fill="#5a1a20" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    elif mouth == "smirk":
        line(f"M {cx-12} {my+2} Q {cx+4} {my} {cx+16} {my-4}", INK, 4.5)
    elif mouth == "sad":
        line(f"M {cx-9} {my+2} Q {cx} {my-3} {cx+9} {my+3}", INK, 4.5)
    else:
        line(f"M {cx-9} {my} L {cx+9} {my}", INK, 4.5)
    if prims.DETAIL[0]:
        for ex in (-1, 1):
            exx = cx + ex * (sp.get("er", 13) * 1.2 + 3)
            line(f"M {exx-12:.1f} {ey-15:.1f} Q {exx:.1f} {ey-20:.1f} {exx+12:.1f} {ey-15:.1f}", sk2, 2.5)
        if mouth in ("line", "sad", "smirk", "none"):
            line(f"M {cx-6} {my+7} Q {cx} {my+10} {cx+6} {my+7}", sk2, 3)
    if sp.get("glasses"):
        g = sp["glasses"]
        E(f'<rect x="{cx-37}" y="{ey-13}" width="32" height="26" rx="9" fill="none" stroke="{g}" stroke-width="4.5"/>')
        E(f'<rect x="{cx+5}" y="{ey-13}" width="32" height="26" rx="9" fill="none" stroke="{g}" stroke-width="4.5"/>')
        line(f"M {cx-5} {ey-5} L {cx+5} {ey-5}", g, 4)


# ------------------------------------------------------------------ characters
class Char:
    pass


def make_chars():
    C = []

    # ----- ТЫ
    k = Char(); k.name = "ТЫ"; k.col = "#2a9d8f"; k.cx = 330
    k.skin, k.sk2 = "#f0c9a5", "#d9ab86"
    k.sleeve, k.sleeve2 = "#2a9d8f", "#1f7a70"
    k.fore, k.fore2 = k.sleeve, k.sleeve2
    k.pants, k.pants2 = "#3b4a6e", "#2c3856"
    k.hipy, k.hipdx, k.legw = 1010, 22, 42
    k.ankle = (30, 1290); k.shoe = ("#d0392f", "#f4f1ea", True)
    k.shy, k.shdx, k.ua, k.fa, k.aw = 785, 56, 108, 100, 35
    k.hs = 0.9
    k.neck = (14, 730, 760); k.htop, k.hw, k.hh = 612, 92, 118
    k.face = dict(er=13, mouth="o", blush=True, freckles=True, brow_c="#a0782e", jaw=0.86)
    k.base = dict(L=(-70, 1000, 1), R=(22, 872, 1), kL="fist", kR="fist", gx=0, gy=-0.2)
    C.append(k)

    # ----- КАПИТАН
    c = Char(); c.name = "СОСЕД"; c.col = "#5b8ff0"; c.cx = 870
    c.skin, c.sk2 = "#e9bd98", "#cf9f7b"
    c.sleeve, c.sleeve2 = "#40568c", "#30426f"
    c.fore, c.fore2 = c.sleeve, c.sleeve2
    c.pants, c.pants2 = "#2f3a5e", "#242d4a"
    c.hipy, c.hipdx, c.legw = 990, 34, 60
    c.ankle = (40, 1288); c.shoe = ("#17161b", "#0c0b0e", False)
    c.shy, c.shdx, c.ua, c.fa, c.aw = 690, 92, 145, 125, 52
    c.hs = 1.0
    c.neck = (20, 615, 656); c.htop, c.hw, c.hh = 510, 104, 128
    c.face = dict(er=13, moustache="#5a3b26", jaw=1.0)
    c.base = dict(L=(-92, 940, 1), R=(44, 806, 1), kL="fist", kR="fist", gx=-0.7, gy=0)
    C.append(c)

    # ----- НОЧЬ
    n = Char(); n.name = "СОСЕД"; n.col = "#e5484d"; n.cx = 1410
    n.skin, n.sk2 = "#d8b392", "#b99475"
    n.sleeve, n.sleeve2 = "#4b4e56", "#383a41"
    n.fore, n.fore2 = n.sleeve, n.sleeve2
    n.pants, n.pants2 = "#2c2e34", "#212227"
    n.hipy, n.hipdx, n.legw = 990, 34, 60
    n.ankle = (40, 1288); n.shoe = ("#1c1b20", "#0c0b0e", False)
    n.shy, n.shdx, n.ua, n.fa, n.aw = 690, 92, 130, 125, 52
    n.hs = 1.0; n.glove = ("#2b2a2e", "#1c1b1f")
    n.neck = (20, 615, 656); n.htop, n.hw, n.hh = 510, 104, 128
    n.face = dict(er=13, moustache="#5c5550", stubble=True, bags=True, lid=0.4, brow="angry", mouth="smirk", jaw=1.0)
    n.base = dict(L=(-102, 905, 1), R=(46, 742, 1), kL="fist", kR="fist", gx=1.0, gy=0.1)
    C.append(n)

    # ----- МАМА
    m = Char(); m.name = "МАМА"; m.col = "#7fb6c7"; m.cx = 1930
    m.skin, m.sk2 = "#efc8a6", "#d5a985"
    m.sleeve, m.sleeve2 = "#7fb6c7", "#5f95a7"
    m.fore, m.fore2 = m.skin, m.sk2
    m.pants, m.pants2 = m.sleeve, m.sleeve2
    m.hipy, m.hipdx, m.legw = 1000, 26, 46
    m.ankle = (29, 1290); m.shoe = ("#f1efe9", "#c9c6bf", True)
    m.shy, m.shdx, m.ua, m.fa, m.aw = 728, 68, 100, 100, 32
    m.hs = 0.85; m.short_sleeve = True
    m.neck = (15, 662, 702); m.htop, m.hw, m.hh = 552, 92, 120
    m.face = dict(er=11, lid=0.3, glasses="#2f6b5c", blush=True, brow_c="#5a2a16", jaw=0.8)
    m.base = dict(L=(-20, 930, 1), R=(20, 930, 1), kL="fist", kR="fist", gx=0.4, gy=0.2)
    C.append(m)

    # ----- ЛИЗА
    z = Char(); z.name = "ЛИЗА"; z.col = "#e3b23c"; z.cx = 2400
    z.skin, z.sk2 = "#f3cdb0", "#dcae8e"
    z.sleeve, z.sleeve2 = "#efe3c4", "#d4c49e"
    z.fore, z.fore2 = z.sleeve, z.sleeve2
    z.pants, z.pants2 = "#2d2a33", "#211f26"
    z.hipy, z.hipdx, z.legw = 1060, 20, 34
    z.ankle = (27, 1290); z.shoe = ("#6b2b3a", "#1a1416", False)
    z.shy, z.shdx, z.ua, z.fa, z.aw = 756, 52, 100, 92, 33
    z.hs = 0.8
    z.neck = (12, 690, 728); z.htop, z.hw, z.hh = 584, 86, 112
    z.face = dict(er=12, mouth="sad", blush=True, brow="worried", jaw=0.78)
    z.base = dict(L=(-26, 892, 1), R=(28, 886, 1), kL="fist", kR="fist", gx=-0.9, gy=0.1)
    C.append(z)
    return C


# ------------------------------------------------------------------ torsos / heads / props (relative to cx, shifted by bob)
def torso_kid(cx):
    hood, hood2 = "#2a9d8f", "#1f7a70"
    d = f"M {cx-62} 790 Q {cx-62} 762 {cx-34} 758 L {cx+34} 758 Q {cx+62} 762 {cx+62} 790 L {cx+60} 1000 L {cx-60} 1000 Z"
    shaded(d, hood, f"M {cx+22} 700 L {cx+90} 700 L {cx+90} 1040 L {cx+18} 1040 Z", hood2)
    shape(f"M {cx-62} 988 L {cx+62} 988 L {cx+62} 1018 L {cx-62} 1018 Z", hood2, 5)
    shape(f"M {cx-40} 905 L {cx+40} 905 L {cx+48} 970 L {cx-48} 970 Z", hood2, 4)
    shape(f"M {cx-46} 762 Q {cx} 800 {cx+46} 762 Q {cx+40} 742 {cx} 744 Q {cx-40} 742 {cx-46} 762 Z", hood2, 5)
    line(f"M {cx-12} 782 L {cx-14} 838", "#f4f1ea", 4)
    line(f"M {cx+12} 782 L {cx+14} 838", "#f4f1ea", 4)
    dot(cx - 14, 840, 4, "#f4f1ea"); dot(cx + 14, 840, 4, "#f4f1ea")


def hair_kid(cx, top):
    shape(f"M {cx-52} {top+46} Q {cx-58} {top-14} {cx-8} {top-16} Q {cx+50} {top-22} {cx+54} {top+40} "
          f"L {cx+40} {top+30} L {cx+32} {top+44} L {cx+18} {top+26} L {cx+6} {top+40} L {cx-8} {top+24} "
          f"L {cx-20} {top+40} L {cx-30} {top+26} L {cx-40} {top+44} Z", "#e7c160")
    shape(f"M {cx-4} {top-14} Q {cx+6} {top-42} {cx+22} {top-36} Q {cx+8} {top-30} {cx+10} {top-14}", "#e7c160", 5)
    line(f"M {cx-30} {top+4} Q {cx-12} {top-6} {cx+4} {top+4}", "#c9a043", 4)


def torso_cop(cx):
    blue, blue2 = "#40568c", "#30426f"
    d = f"M {cx-100} 700 Q {cx-104} 660 {cx-62} 652 L {cx+62} 652 Q {cx+104} 660 {cx+100} 700 L {cx+90} 1000 L {cx-90} 1000 Z"
    shaded(d, blue, f"M {cx+40} 600 L {cx+140} 600 L {cx+140} 1040 L {cx+34} 1040 Z", blue2)
    shape(f"M {cx-34} 652 L {cx+34} 652 L {cx} 730 Z", "#c9d6ea", 5)
    shape(f"M {cx-9} 664 L {cx+9} 664 L {cx+8} 712 L {cx} 726 L {cx-8} 712 Z", "#1f2843", 4)
    shape(f"M {cx-34} 652 L {cx-52} 668 L {cx-6} 742 L {cx} 730 Z", blue, 5)
    shape(f"M {cx+34} 652 L {cx+52} 668 L {cx+6} 742 L {cx} 730 Z", blue2, 5)
    for y in (770, 830, 890):
        circle(cx + 4, y, 6, "#e2b33d", 3)
    shape(f"M {cx-78} 770 L {cx-28} 770 L {cx-28} 800 L {cx-78} 800 Z", blue2, 4)
    shape(f"M {cx+30} 770 L {cx+80} 770 L {cx+80} 800 L {cx+30} 800 Z", blue2, 4)
    shape(f"M {cx-64} 712 L {cx-40} 712 L {cx-40} 732 Q {cx-52} 744 {cx-64} 732 Z", "#e2b33d", 4)
    dot(cx - 52, 724, 4, "#c8323a")
    shape(f"M {cx-92} 950 L {cx+92} 950 L {cx+91} 976 L {cx-91} 976 Z", "#1f1d22", 5)
    shape(f"M {cx-14} 948 L {cx+14} 948 L {cx+14} 978 L {cx-14} 978 Z", "#b9bfc9", 4)


def epaulettes(cx, dy):
    E(f'<g transform="translate(0,{dy:.1f})">')
    shape(f"M {cx-96} 664 L {cx-50} 660 L {cx-50} 682 L {cx-98} 686 Z", "#2a375c", 4)
    shape(f"M {cx+96} 664 L {cx+50} 660 L {cx+50} 682 L {cx+98} 686 Z", "#2a375c", 4)
    for ex in (-84, -70, -60, 60, 70, 84):
        dot(cx + ex, 673, 3.5, "#e2b33d")
    E("</g>")


def cap(cx, top):
    shape(f"M {cx-58} {top+18} Q {cx-70} {top-30} {cx-30} {top-40} L {cx+34} {top-40} Q {cx+74} {top-30} {cx+60} {top+18} Z", "#2c3a63")
    shape(f"M {cx-58} {top+4} L {cx+60} {top+4} L {cx+60} {top+24} L {cx-58} {top+24} Z", "#c8323a", 5)
    shape(f"M {cx-56} {top+24} Q {cx} {top+48} {cx+58} {top+24} L {cx+52} {top+20} L {cx-50} {top+20} Z", "#141318", 5)
    shape(f"M {cx-10} {top-18} L {cx+10} {top-18} L {cx+10} {top+2} L {cx} {top+10} L {cx-10} {top+2} Z", "#e2b33d", 4)


def torso_night(cx):
    jac, jac2 = "#4b4e56", "#383a41"
    d = f"M {cx-100} 700 Q {cx-104} 660 {cx-62} 652 L {cx+62} 652 Q {cx+104} 660 {cx+100} 700 L {cx+94} 1010 L {cx-94} 1010 Z"
    shaded(d, jac, f"M {cx+40} 600 L {cx+140} 600 L {cx+140} 1050 L {cx+34} 1050 Z", jac2)
    cid = nid("c")
    defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    E(f'<g clip-path="url(#{cid})">')
    for y in range(720, 1010, 46):
        line(f"M {cx-110} {y} L {cx+110} {y}", "#2b2d33", 3.5)
    E("</g>")
    line(f"M {cx} 660 L {cx} 1008", INK, 4)
    shape(f"M {cx-46} 650 L {cx+46} 650 L {cx+52} 676 Q {cx} 694 {cx-52} 676 Z", "#3a3c43", 5)
    for sx, sy, rx, ry in ((-50, 880, 16, 10), (40, 940, 13, 9), (-20, 975, 9, 6), (62, 800, 8, 6)):
        E(f'<ellipse cx="{cx+sx}" cy="{sy}" rx="{rx}" ry="{ry}" fill="#6b4a33" opacity="0.85"/>')


def hair_night(cx, top):
    shape(f"M {cx-54} {top+52} Q {cx-60} {top+14} {cx-34} {top+4} L {cx-30} {top+22} Q {cx-44} {top+30} {cx-42} {top+52} Z", "#8e8a86", 5)
    shape(f"M {cx+54} {top+52} Q {cx+60} {top+14} {cx+34} {top+4} L {cx+30} {top+22} Q {cx+44} {top+30} {cx+42} {top+52} Z", "#8e8a86", 5)
    line(f"M {cx-18} {top+4} Q {cx} {top-6} {cx+16} {top+6}", "#6f6b67", 3)
    line(f"M {cx-10} {top+10} Q {cx+6} {top+2} {cx+20} {top+12}", "#6f6b67", 3)


def shovel(A, B, blade_at_B=True, ext=120, back=60):
    """handle through grip points A→B, blade beyond B (or beyond A)"""
    if not blade_at_B:
        A, B = B, A
    dx, dy = B[0] - A[0], B[1] - A[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    p1 = (A[0] - ux * back, A[1] - uy * back)
    p2 = (B[0] + ux * ext, B[1] + uy * ext)
    tube([p1, p2], 14, "#8a5a32")
    ang = math.degrees(math.atan2(ux, -uy))
    E(f'<g transform="translate({p2[0]:.1f},{p2[1]:.1f}) rotate({ang:.1f})">')
    shape("M -14 -8 L 14 -8 L 12 -30 L -12 -30 Z", "#7c8087", 5)
    shape("M -34 -30 L 34 -30 L 30 -96 Q 0 -120 -30 -96 Z", "#9aa0a8")
    E('<path d="M -30 -40 Q 0 -30 30 -44 L 28 -70 Q 0 -60 -28 -70 Z" fill="#5a4636" opacity="0.85"/>')
    line("M 0 -36 L 0 -100", "#6e737a", 3)
    E("</g>")


def torso_mom(cx):
    scrub, scrub2, skin = "#7fb6c7", "#5f95a7", "#efc8a6"
    d = f"M {cx-74} 735 Q {cx-76} 702 {cx-44} 698 L {cx+44} 698 Q {cx+76} 702 {cx+74} 735 L {cx+68} 1010 L {cx-68} 1010 Z"
    shaded(d, scrub, f"M {cx+26} 650 L {cx+110} 650 L {cx+110} 1050 L {cx+22} 1050 Z", scrub2)
    shape(f"M {cx-28} 698 L {cx+28} 698 L {cx} 752 Z", skin, 5)
    shape(f"M {cx-62} 790 L {cx-22} 790 L {cx-22} 830 L {cx-62} 830 Z", scrub2, 4)
    line(f"M {cx-52} 776 L {cx-52} 800", "#c8323a", 5)
    line(f"M {cx-40} 772 L {cx-40} 800", "#2f63b8", 5)
    shape(f"M {cx+24} 784 L {cx+62} 784 L {cx+62} 810 L {cx+24} 810 Z", "#f4f1ea", 4)
    E(f'<rect x="{cx+30}" y="790" width="12" height="14" fill="{scrub}"/>')
    line(f"M {cx+46} 794 L {cx+56} 794 M {cx+46} 801 L {cx+54} 801", "#555", 2.5)
    line(f"M {cx-36} 704 Q {cx-48} 780 {cx-6} 812 Q {cx+10} 822 {cx+14} 840", "#3a3d44", 6)
    line(f"M {cx+36} 704 Q {cx+38} 760 {cx+14} 800", "#3a3d44", 6)
    circle(cx + 16, 848, 10, "#b9bfc9", 4)


def bag_mom(cx):
    # shoulder bag on the right hip, strap across the chest
    line(f"M {cx-50} 706 L {cx+92} 960", INK, 11)
    line(f"M {cx-50} 706 L {cx+92} 960", "#6a2a3c", 6)
    shape(f"M {cx+50} 950 L {cx+134} 950 L {cx+140} 1022 L {cx+44} 1022 Z", "#8a3a4f")
    line(f"M {cx+52} 972 L {cx+132} 972", "#6a2a3c", 4)


def hair_mom_back(cx, top):
    circle(cx + 4, top - 14, 26, "#8f4224")


def hair_mom(cx, top):
    shape(f"M {cx-52} {top+64} Q {cx-60} {top-10} {cx} {top-10} Q {cx+58} {top-10} {cx+52} {top+60} "
          f"Q {cx+40} {top+20} {cx+8} {top+16} Q {cx-20} {top+30} {cx-38} {top+28} Q {cx-44} {top+44} {cx-52} {top+64} Z", "#8f4224")
    line(f"M {cx-20} {top+2} Q {cx+10} {top-4} {cx+34} {top+10}", "#6e2f17", 4)


def legs_extra_liza(cx):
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


def torso_liza(cx):
    sw, sw2 = "#efe3c4", "#d4c49e"
    d = f"M {cx-58} 762 Q {cx-60} 728 {cx-34} 724 L {cx+34} 724 Q {cx+60} 728 {cx+58} 762 L {cx+56} 972 L {cx-56} 972 Z"
    shaded(d, sw, f"M {cx+18} 680 L {cx+90} 680 L {cx+90} 1000 L {cx+14} 1000 Z", sw2)
    shape(f"M {cx-26} 724 Q {cx} 748 {cx+26} 724 L {cx+20} 716 L {cx-20} 716 Z", sw2, 5)
    line(f"M {cx-56} 948 L {cx+56} 948", sw2, 4)


def braids(cx, top):
    for s in (-1, 1):
        for i in range(4):
            circle(cx + s * 50, top + 76 + i * 30, 15, "#2b1e19", 4.5)
        circle(cx + s * 50, top + 196, 8, "#c8323a", 3.5)


def hair_liza(cx, top):
    shape(f"M {cx-50} {top+70} Q {cx-58} {top-14} {cx} {top-12} Q {cx+58} {top-14} {cx+50} {top+70} "
          f"Q {cx+44} {top+30} {cx+24} {top+18} Q {cx+8} {top+12} {cx} {top+2} Q {cx-8} {top+12} {cx-24} {top+18} Q {cx-44} {top+30} {cx-50} {top+70} Z", "#2b1e19")
    shape(f"M {cx-36} {top+8} L {cx-14} {top} L {cx-12} {top+10} L {cx-34} {top+18} Z", "#c8323a", 4)


def folder(x, y, ang):
    E(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">')
    shape("M -46 -70 L 46 -70 L 46 66 L -46 66 Z", "#2f5fae")
    shape("M -28 -42 L 28 -42 L 28 -14 L -28 -14 Z", "#f4f1ea", 4)
    line("M -18 -32 L 18 -32 M -18 -24 L 8 -24", "#777", 2.5)
    E("</g>")


def phone(x, y, ang):
    E(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">')
    shape("M -14 -34 L 14 -34 Q 18 -34 18 -30 L 18 30 Q 18 34 14 34 L -14 34 Q -18 34 -18 30 L -18 -30 Q -18 -34 -14 -34 Z", "#22252b", 5)
    E('<rect x="-12" y="-27" width="24" height="50" rx="3" fill="#8fd3e8"/>')
    E("</g>")


# ------------------------------------------------------------------ assemble one character in a pose
def draw_char(ch, P):
    cx = ch.cx
    bob = P["bob"]
    E(f'<ellipse cx="{cx}" cy="{GROUND+16}" rx="{70+ch.shdx}" ry="16" fill="#000" opacity="0.28"/>')
    # ---- legs (IK from hips to ankles)
    feet = []
    for s in (-1, 1):
        hip = (cx + s * ch.hipdx, ch.hipy + bob)
        adx, ady = P["ank"][s]
        ank = (cx + s * (ch.ankle[0] + adx), ch.ankle[1] + ady)
        L = (ch.ankle[1] - ch.hipy) * 0.506
        knee, ank2 = ik(hip, ank, L, L, -s)
        tube([hip, knee, ank2], ch.legw, ch.pants, ch.pants2)
        if ch.name == "СОСЕД" and ch.cx == 870:  # red lampas on the outer side
            o = s * (ch.legw / 2 - 5)
            line(f"M {hip[0]+o:.1f} {hip[1]+10:.1f} L {knee[0]+o:.1f} {knee[1]:.1f} L {ank2[0]+o:.1f} {ank2[1]-8:.1f}", "#c8323a", 6)
        if ch.cx == 1410:
            E(f'<ellipse cx="{knee[0]:.1f}" cy="{knee[1]:.1f}" rx="20" ry="12" fill="#5a4636" opacity="0.8"/>')
        feet.append((s, ank2))
    for s, a in feet:
        col, sole, sn = ch.shoe
        shoe(a[0] + s * 6, a[1] + 24, col, sole, flip=(s < 0), sneaker=sn)
    if ch.cx == 2400:
        E(f'<g transform="translate(0,{bob:.1f})">'); legs_extra_liza(cx); E("</g>")
    # ---- back layers of head (bun, braids) follow the head
    hx, hy, tilt = P["hdx"], bob + P["hdy"], P["tilt"]
    pivot = (cx, ch.neck[2] + bob)
    hg = f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({tilt:.1f} {cx} {ch.neck[2]})">'
    if ch.cx == 2400:
        E(hg); braids(cx, ch.htop); E("</g>")
    if ch.cx == 1930:
        E(hg); hair_mom_back(cx, ch.htop); E("</g>")
    # ---- torso
    E(f'<g transform="translate(0,{bob:.1f})">')
    {330: torso_kid, 870: torso_cop, 1410: torso_night, 1930: torso_mom, 2400: torso_liza}[cx](cx)
    if cx == 1930:
        bag_mom(cx)
    E("</g>")
    if cx == 870:
        epaulettes(cx, bob - P["shrug"])
    # ---- neck + head
    nw, n0, n1 = ch.neck
    E(f'<g transform="translate(0,{bob:.1f})">')
    shape(f"M {cx-nw} {n0+P['hdy']*0.5:.1f} L {cx+nw} {n0+P['hdy']*0.5:.1f} L {cx+nw} {n1} L {cx-nw} {n1} Z", ch.skin, 5)
    E("</g>")
    E(hg)
    face(cx, ch.htop, ch.hw, ch.hh, ch.skin, ch.sk2, ch.face, P)
    if cx == 330: hair_kid(cx, ch.htop)
    if cx == 870: cap(cx, ch.htop)
    if cx == 1410: hair_night(cx, ch.htop)
    if cx == 1930: hair_mom(cx, ch.htop)
    if cx == 2400: hair_liza(cx, ch.htop)
    E("</g>")
    # ---- arms
    hands = {}
    arms = {}
    for s, key in ((-1, "L"), (1, "R")):
        S = (cx + s * ch.shdx, ch.shy + bob - P["shrug"])
        tx, ty, bend = P[key]
        T = (cx + tx, ty + bob)
        El, Wr = ik(S, T, ch.ua, ch.fa, -s * bend)
        arms[key] = (S, El, Wr)
    # night: shovel behind the arms when held
    if cx == 1410:
        sh = P.get("shovel", "held")
        if sh == "held":
            shovel(arms["L"][2], arms["R"][2], True, 230, 50)
        elif sh == "dig":
            shovel(arms["R"][2], arms["L"][2], True, 150, 60)
        else:
            shovel((cx + 175, 1040), (cx + 190, 700), False, 0, 0)
    for s, key in ((-1, "L"), (1, "R")):
        S, El, Wr = arms[key]
        if getattr(ch, "short_sleeve", False):
            tube([S, El, Wr], ch.aw, ch.fore, ch.fore2)
            mid = (lerp(S[0], El[0], 0.6), lerp(S[1], El[1], 0.6))
            tube([S, mid], ch.aw + 10, ch.sleeve, ch.sleeve2)
        else:
            tube([S, El], ch.aw + 2, ch.sleeve, ch.sleeve2)
            tube([El, Wr], ch.aw, ch.fore, ch.fore2)
        if cx == 870 and key == "R":  # wristwatch
            wx, wy = lerp(El[0], Wr[0], 0.82), lerp(El[1], Wr[1], 0.82)
            circle(wx, wy, 10, "#f4f1ea", 4)
        v = (Wr[0] - El[0], Wr[1] - El[1])
        L = math.hypot(*v) or 1
        hx_, hy_ = Wr[0] + v[0] / L * 14, Wr[1] + v[1] / L * 14
        hands[key] = (hx_, hy_, ang_of(v), s)
    # props held in hands, drawn under the fists
    if cx == 330:
        x, y, a, s = hands["R"]
        phone(x - 6, y - 30, a + 170 if P.get("phone_up") else -14 + (a * 0.2))
    if cx == 2400:
        x, y, a, s = hands["L"]
        folder(x + 30, y - 10, -4 + (a * 0.15))
    for key in ("L", "R"):
        x, y, a, s = hands[key]
        sk, sd = getattr(ch, "glove", (ch.skin, ch.sk2))
        draw_hand(P["k" + key], x, y, a, sk, sd, ch.hs, mirror=(s < 0))


# ------------------------------------------------------------------ pose library
def base_pose(ch):
    b = ch.base
    return dict(bob=0.0, shrug=0.0, hdx=0.0, hdy=0.0, tilt=0.0, gx=b["gx"], gy=b["gy"], blink=0.0, wide=0.0,
                brow=0.0, mouth=None, talk=0.0,
                L=(b["L"][0], b["L"][1], 1), R=(b["R"][0], b["R"][1], 1),
                kL=b["kL"], kR=b["kR"], ank={-1: (0, 0), 1: (0, 0)}, shovel="held")


def arm_rel(ch, side, ax, ay):
    """hand target from shoulder in units of arm reach; ax outward for that side"""
    R = ch.ua + ch.fa
    return (side * ch.shdx + side * ax * R, ch.shy + ay * R)


def blink_at(t, t0):
    d = abs(t - t0)
    return max(0.0, 1 - d / 0.08)


def mv_idle(ch, t, D):
    P = {}
    P["bob"] = 3 * math.sin(t * 2.4)
    P["blink"] = blink_at(t, 1.6)
    return P


def mv_look(ch, t, D):
    g = math.sin(t / D * 2 * math.pi)
    return dict(gx=g * 1.0, hdx=g * 5, tilt=g * 3, blink=blink_at(t, D / 2))


def mv_talk(ch, t, D):
    o = abs(math.sin(t * 11)) * (0.6 + 0.4 * math.sin(t * 3.1))
    x, y = arm_rel(ch, 1, 0.05, 0.42 + 0.05 * math.sin(t * 5))
    return dict(mouth="talk", talk=o, hdy=2 * math.sin(t * 6), R=(x, y, 1), kR="open", gx=0, gy=0,
                bob=2 * math.sin(t * 3))


def mv_nod(ch, t, D):
    k = math.sin(t * 7)
    return dict(hdy=6 * max(0, k), tilt=0, gy=0.6 * max(0, k), blink=blink_at(t, D * 0.7))


def mv_shake(ch, t, D):
    k = math.sin(t * 9)
    return dict(hdx=7 * k, tilt=-3 * k, gx=-k, mouth="sad" if ch.cx != 330 else "o")


def mv_wave(ch, t, D):
    sw = math.sin(t * 9)
    x, y = arm_rel(ch, 1, 0.42 + 0.12 * sw, -0.55)
    return dict(R=(x, y, -1), kR="open", mouth="smile", gx=0, gy=0, tilt=2 * sw, shovel="ground")


def mv_handsup(ch, t, D):
    j = max(0.0, math.sin(min(1.0, t / 0.5) * math.pi)) * -14
    xl, yl = arm_rel(ch, -1, 0.42, -0.62)
    xr, yr = arm_rel(ch, 1, 0.42, -0.62)
    sh = 1.5 * math.sin(t * 30)
    return dict(L=(xl + sh, yl, -1), R=(xr - sh, yr, -1), kL="open", kR="open", wide=1.0, mouth="o",
                brow=1.0, bob=j, gx=0, gy=0, shovel="ground")


def mv_point(ch, t, D):
    x, y = arm_rel(ch, 1, 0.97, -0.12 + 0.02 * math.sin(t * 4))
    return dict(R=(x, y, 1), kR="point", gx=1.0, gy=0, hdx=4, tilt=4, shovel="ground",
                mouth="talk", talk=abs(math.sin(t * 8)) * (1 if t > D * 0.4 else 0))


def mv_shrug(ch, t, D):
    k = ease(min(1, t / 0.6)) * (1 - ease((t - (D - 0.9)) / 0.6) if t > D - 0.9 else 1)
    xl, yl = arm_rel(ch, -1, 0.34, 0.22)
    xr, yr = arm_rel(ch, 1, 0.34, 0.22)
    return dict(shrug=14 * k, L=(xl, yl, 1), R=(xr, yr, 1), kL="open", kR="open", tilt=-5 * k, hdy=6 * k,
                brow=0.8 * k, mouth="sad", gx=0, shovel="ground")


def mv_walk(ch, t, D):
    ph = t * 2 * math.pi * 1.4
    a = math.sin(ph)
    lift_l = max(0, a) * 38
    lift_r = max(0, -a) * 38
    sw = a * 0.08
    xl, yl = arm_rel(ch, -1, 0.04, 0.96 - abs(sw))
    xr, yr = arm_rel(ch, 1, 0.04, 0.96 - abs(sw))
    return dict(ank={-1: (8 * lift_l / 38, -lift_l), 1: (8 * lift_r / 38, -lift_r)},
                bob=-6 * abs(math.cos(ph)) + 3, L=(xl, yl - 30 * max(0, -a), 1), R=(xr, yr - 30 * max(0, a), 1),
                tilt=2 * a, shovel="ground")


def mv_special(ch, t, D):
    cx = ch.cx
    if cx == 330:  # looks at the phone, then gasps
        x, y = cx + 30 - cx, ch.htop + 175
        shock = t > D * 0.55
        return dict(R=(54, 812, 1), gy=1.0, gx=0.4, tilt=6, hdy=6, mouth="o" if shock else "line",
                    wide=1.0 if shock else 0, brow=1.0 if shock else 0)
    if cx == 870:  # salute
        return dict(R=(66, ch.htop + 20, 1), kR="open", gx=0, gy=0, mouth="line", hdy=-2)
    if cx == 1410:  # digging
        k = math.sin(t * 4.5)
        return dict(shovel="dig", L=(-40 + 10 * k, 820 + 60 * k, 1), R=(40 + 25 * k, 960 + 70 * k, -1),
                    bob=8 + 8 * k, tilt=4 * k, gy=1.0, gx=0.3, hdy=6)
    if cx == 1930:  # pushes up her glasses
        k = abs(math.sin(t * 2.2))
        return dict(R=(14, ch.htop + 64 - 6 * k, 1), kR="point", gx=0, gy=0, mouth="line", blink=blink_at(t, D * 0.75))
    if cx == 2400:  # hides behind the folder and peeks
        g = math.sin(t / D * 4 * math.pi)
        return dict(L=(-26, 760, 1), R=(30, 790, 1), gx=g, gy=0, brow=0.6)
    return {}


MOVES = [
    ("СТОИТ · ДЫШИТ", mv_idle, 3.0),
    ("СМОТРИТ ПО СТОРОНАМ", mv_look, 3.4),
    ("ГОВОРИТ", mv_talk, 3.4),
    ("КИВАЕТ «ДА»", mv_nod, 2.8),
    ("МОТАЕТ ГОЛОВОЙ «НЕТ»", mv_shake, 2.8),
    ("МАШЕТ РУКОЙ", mv_wave, 3.2),
    ("РУКИ ВВЕРХ · ИСПУГ", mv_handsup, 3.2),
    ("ПОКАЗЫВАЕТ ПАЛЬЦЕМ", mv_point, 3.2),
    ("ПОЖИМАЕТ ПЛЕЧАМИ", mv_shrug, 3.2),
    ("ИДЁТ (ШАГ НА МЕСТЕ)", mv_walk, 3.6),
    ("СВОЁ ДВИЖЕНИЕ", mv_special, 4.0),
]
SPECIAL = {330: "смотрит в телефон", 870: "отдаёт честь", 1410: "копает", 1930: "поправляет очки", 2400: "прячется за папкой"}
NUM = ["bob", "shrug", "hdx", "hdy", "tilt", "gx", "gy", "blink", "wide", "brow", "talk"]


def pose_at(ch, mv, t, D):
    base = base_pose(ch)
    m = mv(ch, t, D)
    T = 0.35
    env = ease(t / T) * ease((D - t) / T)
    P = dict(base)
    for k in NUM:
        if k in m:
            P[k] = lerp(base[k], m[k], env) if k not in ("blink",) else m[k]
    for k in ("L", "R"):
        if k in m:
            P[k] = (lerp(base[k][0], m[k][0], env), lerp(base[k][1], m[k][1], env), m[k][2] if env > 0.5 else base[k][2])
    P["ank"] = dict(base["ank"])
    if "ank" in m:
        for s in (-1, 1):
            P["ank"][s] = (m["ank"][s][0] * env, m["ank"][s][1] * env)
    for k in ("kL", "kR", "mouth", "shovel", "phone_up"):
        if k in m and env > 0.5:
            P[k] = m[k]
    # night man: when the move needs his arms, the shovel is planted in the snow
    if ch.cx == 1410 and mv is not mv_special and ("L" in m or "R" in m) and env > 0.5:
        P["shovel"] = "ground"
    return P


def frame_svg(chars, title, sub, mv, t, D):
    reset()
    import random
    E(f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#bg)"/>')
    defs.append('<radialGradient id="bg" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#3a3540"/>'
                '<stop offset="0.65" stop-color="#26232b"/><stop offset="1" stop-color="#151318"/></radialGradient>')
    E(f'<rect x="0" y="{GROUND}" width="{W}" height="{H-GROUND}" fill="#1b191f"/>')
    E(f'<path d="M 0 {GROUND} L {W} {GROUND}" stroke="#4a4552" stroke-width="4"/>')
    rnd = random.Random(7)
    for _ in range(90):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, GROUND), rnd.choice([3, 4, 5])
        sp = rnd.uniform(30, 70)
        dot(x + 20 * math.sin(t + x), (y + t * sp) % GROUND, r, "#ffffff", rnd.uniform(0.25, 0.55))
    # title tag in the reference style
    tag(title, W / 2, 120, "#e5484d")
    for ch in chars:
        draw_char(ch, pose_at(ch, mv, t, D))
        text(ch.name, 34, ch.cx, 1405, "#ffffff", 800, track=0.04)
        if sub:
            text(SPECIAL[ch.cx], 26, ch.cx, 1450, "#c9cbd6", 600)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 {W} {H}">'
            f'<defs>{"".join(defs)}</defs>' + "".join(out) + "</svg>")


if __name__ == "__main__":
    import subprocess, os
    chars = make_chars()
    mode = sys.argv[1] if len(sys.argv) > 1 else "test"
    os.makedirs("/home/claude/fr", exist_ok=True)
    if mode == "test":
        # one still from the middle of each move
        for i, (title, mv, D) in enumerate(MOVES):
            svg = frame_svg(chars, title, mv is mv_special, mv, D * 0.5, D)
            open(f"/home/claude/fr/test_{i:02d}.svg", "w").write(svg)
    else:
        a, b = int(sys.argv[2]), int(sys.argv[3])
        n = 0
        jobs = []
        for title, mv, D in MOVES:
            for f in range(int(D * FPS)):
                if a <= n < b:
                    jobs.append((n, title, mv, f / FPS, D))
                n += 1
        for n, title, mv, t, D in jobs:
            svg = frame_svg(chars, title, mv is mv_special, mv, t, D)
            p = f"/home/claude/fr/f_{n:05d}.svg"
            open(p, "w").write(svg)
            subprocess.run(["rsvg-convert", "-w", "1920", "-h", "1080", p, "-o", f"/home/claude/fr/f_{n:05d}.png"], check=True)
            os.remove(p)
        print("total frames", n)
