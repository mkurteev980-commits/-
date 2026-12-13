#!/usr/bin/env python3
# «Свидетель. Часть 1» — vertical 1080x1920 short built from the rigged heroes.
import math, sys, os, random, subprocess
sys.path.insert(0, "/home/claude")
import prims
from prims import E, defs, out, nid, shape, line, dot, circle, shaded, tube, INK, FONTS
import rig
from rig import make_chars, base_pose, pose_at, draw_char, ease, lerp

VW, VH = 1080, 1920
FPS = 25
KID, COP, NIGHT, MOM, LIZA = make_chars()
RED = "#e5484d"


# ------------------------------------------------------------------ helpers
def put(ch, X, Y, s, P, flip=False):
    f = -s if flip else s
    E(f'<g transform="translate({X:.1f},{Y:.1f}) scale({f:.3f},{s:.3f}) translate({-ch.cx},{-prims.GROUND})">')
    draw_char(ch, P)
    E("</g>")


def pose(ch, **kw):
    P = base_pose(ch)
    P.update(kw)
    return P


def glyph_run(s, size, weight=800):
    f = FONTS[weight]
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    sc = size / f["head"].unitsPerEm
    return f, gs, cmap, sc


def text_w(s, size, weight=800, track=0.0):
    f, gs, cmap, sc = glyph_run(s, size, weight)
    return sum(gs[cmap.get(ord(c), ".notdef")].width * sc + track * size for c in s) - track * size


def text_d(s, size, x, base, weight=800, track=0.0):
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f, gs, cmap, sc = glyph_run(s, size, weight)
    parts = []
    for c in s:
        n = cmap.get(ord(c), ".notdef")
        pen = SVGPathPen(gs)
        gs[n].draw(TransformPen(pen, (sc, 0, 0, -sc, x, base)))
        parts.append(pen.getCommands())
        x += gs[n].width * sc + track * size
    return " ".join(parts)


def label(s, size, cx, base, fill="#fff", weight=800, stroke=0, track=0.0, anchor="mid"):
    w = text_w(s, size, weight, track)
    x = cx - w / 2 if anchor == "mid" else cx
    d = text_d(s, size, x, base, weight, track)
    if stroke:
        E(f'<path d="{d}" fill="{INK}" stroke="{INK}" stroke-width="{stroke}" stroke-linejoin="round"/>')
    E(f'<path d="{d}" fill="{fill}"/>')
    return w


def plaque(s, y=170, border=RED, size=36):
    w = text_w(s, size, 800, 0.04) + 60
    E(f'<rect x="{VW/2-w/2:.1f}" y="{y-34}" width="{w:.1f}" height="68" rx="14" fill="#141217" stroke="{border}" stroke-width="5"/>')
    label(s, size, VW / 2, y + 13, "#fff", 800, track=0.04)


def bubble(x, y, w, h, s, size=34, tail=(0, 1), who=None):
    E(f'<g>')
    tx = x + w * 0.3
    E(f'<path d="M {x+16} {y} L {x+w-16} {y} Q {x+w} {y} {x+w} {y+16} L {x+w} {y+h-16} Q {x+w} {y+h} {x+w-16} {y+h} '
      f'L {tx+30} {y+h} L {tx+8} {y+h+28} L {tx+10} {y+h} L {x+16} {y+h} Q {x} {y+h} {x} {y+h-16} L {x} {y+16} Q {x} {y} {x+16} {y} Z" '
      f'fill="#fbf8f1" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    lines = s.split("\n")
    for i, ln in enumerate(lines):
        label(ln, size, x + w / 2, y + h / 2 + size * 0.36 + (i - (len(lines) - 1) / 2) * size * 1.2, INK, 800)
    if who:
        ww = text_w(who, 22, 800) + 26
        E(f'<rect x="{x+18}" y="{y-18}" width="{ww}" height="34" rx="9" fill="#2f63b8" stroke="{INK}" stroke-width="4"/>')
        label(who, 22, x + 18 + ww / 2, y + 7, "#fff", 800)
    E("</g>")


def snow(t, n=70, seed=3, area=(0, 0, VW, VH), op=0.6):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = area
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        r = rnd.choice([3, 4, 5, 6])
        sp = rnd.uniform(40, 110)
        yy = y0 + ((y - y0) + t * sp) % (y1 - y0)
        dot(x + 14 * math.sin(t * 0.8 + x), yy, r, "#ffffff", rnd.uniform(0.35, op))


def vignette():
    E('<rect x="0" y="0" width="1080" height="1920" fill="url(#vig)"/>')


def cam(t, z0=1.0, z1=1.06, cx=540, cy=960):
    z = z0 + (z1 - z0) * t
    return f'<g transform="translate({cx},{cy}) scale({z:.4f}) translate({-cx},{-cy})">'


# ------------------------------------------------------------------ backgrounds
def building(x, y, w, h, lit_seed=1, wall="#3a3d4a", lit=0.35, floors=6, cols=4):
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{wall}" stroke="{INK}" stroke-width="6"/>')
    rnd = random.Random(lit_seed)
    ww, wh = w / cols * 0.5, h / floors * 0.52
    for r in range(floors):
        for c in range(cols):
            wx = x + (c + 0.25) * w / cols
            wy = y + (r + 0.22) * h / floors
            on = rnd.random() < lit
            col = "#f3c86b" if on else "#1b2233"
            E(f'<rect x="{wx:.1f}" y="{wy:.1f}" width="{ww:.1f}" height="{wh:.1f}" fill="{col}" stroke="{INK}" stroke-width="5"/>')
            line(f"M {wx+ww/2:.1f} {wy:.1f} L {wx+ww/2:.1f} {wy+wh:.1f} M {wx:.1f} {wy+wh*0.35:.1f} L {wx+ww:.1f} {wy+wh*0.35:.1f}", INK, 3.5)
            E(f'<rect x="{wx-6:.1f}" y="{wy+wh:.1f}" width="{ww+12:.1f}" height="9" fill="#e9eef5" stroke="{INK}" stroke-width="3"/>')


def night_yard(t, look_up=False, dig=True):
    E('<rect x="0" y="0" width="1080" height="1920" fill="#141a2b"/>')
    building(-40, 120, 620, 980, lit_seed=4, wall="#343846", lit=0.2, floors=7, cols=4)
    building(600, 300, 560, 800, lit_seed=9, wall="#2d313d", lit=0.15, floors=5, cols=3)
    # snow ground
    E('<path d="M 0 1100 Q 540 1060 1080 1110 L 1080 1920 L 0 1920 Z" fill="#dfe6f0" stroke="#1d1b22" stroke-width="6"/>')
    E('<path d="M 0 1300 Q 300 1270 700 1320 Q 900 1340 1080 1310 L 1080 1920 L 0 1920 Z" fill="#cfd8e6"/>')
    # lamp + light cone
    E('<path d="M 850 520 L 640 1500 L 1080 1500 L 1080 640 Z" fill="#ffe7a3" opacity="0.13"/>')
    tube([(900, 1420), (900, 520)], 16, "#2a2d36")
    tube([(900, 520), (850, 500)], 12, "#2a2d36")
    shape("M 820 492 L 880 492 L 872 520 L 828 520 Z", "#2a2d36", 5)
    E('<ellipse cx="850" cy="522" rx="26" ry="9" fill="#ffe7a3"/>')
    # hole + dirt mound
    E('<ellipse cx="400" cy="1520" rx="230" ry="60" fill="#2a1f19" stroke="#1d1b22" stroke-width="6"/>')
    E('<ellipse cx="400" cy="1512" rx="200" ry="40" fill="#120d0b"/>')
    shape("M 640 1540 Q 700 1440 790 1470 Q 860 1460 880 1545 Z", "#4e3a2c")
    for i in range(7):
        dot(660 + i * 30, 1520 - (i % 3) * 18, 9, "#3b2b21")
    snow(t, 60, 11, (0, 0, VW, 1500))
    if look_up:
        P = pose(NIGHT, gy=-1.0, gx=-0.5, hdy=-4, tilt=-6, lid=0)
        P["blink"] = 0.0
        put(NIGHT, 560, 1600, 1.05, P)
    elif dig:
        put(NIGHT, 560, 1600, 1.05, pose_at(NIGHT, rig.mv_special, 1.0 + t, 999))


def hole_close(t):
    E('<rect x="0" y="0" width="1080" height="1920" fill="#d9e1ec"/>')
    rnd = random.Random(5)
    for _ in range(40):
        E(f'<ellipse cx="{rnd.uniform(0,1080):.0f}" cy="{rnd.uniform(0,1920):.0f}" rx="{rnd.uniform(20,60):.0f}" ry="8" fill="#c6d0de"/>')
    # top-down grave-shaped hole
    E('<rect x="330" y="420" width="420" height="1080" rx="60" fill="#3b2b21" stroke="#1d1b22" stroke-width="8"/>')
    E('<rect x="360" y="450" width="360" height="1020" rx="44" fill="#140e0b"/>')
    shape("M 760 600 Q 940 560 960 760 Q 990 940 900 1080 Q 820 1100 770 1000 Z", "#4e3a2c")
    # dashed outline of you lying in it
    k = ease(min(1, t * 1.5))
    E(f'<g opacity="{k:.2f}" fill="none" stroke="#ffffff" stroke-width="6" stroke-dasharray="18 14" stroke-linecap="round">'
      '<ellipse cx="540" cy="560" rx="62" ry="74"/>'
      '<path d="M 470 650 L 610 650 L 620 980 L 460 980 Z"/>'
      '<path d="M 470 670 L 430 960 M 610 670 L 650 960"/>'
      '<path d="M 500 980 L 490 1400 M 580 980 L 590 1400"/></g>')
    # tape measure along the side
    E('<rect x="220" y="470" width="44" height="940" fill="#f2c94c" stroke="#1d1b22" stroke-width="5"/>')
    for i in range(0, 48):
        yy = 470 + i * 940 / 47
        ln = 22 if i % 5 == 0 else 12
        line(f"M 220 {yy:.1f} L {220+ln} {yy:.1f}", INK, 3)
    cm = int(164 * ease(min(1, t * 1.2)))
    E('<rect x="70" y="900" width="150" height="72" rx="14" fill="#141217" stroke="#e5484d" stroke-width="5"/>')
    label(f"{cm} СМ", 34, 145, 948, "#fff", 800)


def day_cop(t):
    E('<rect x="0" y="0" width="1080" height="1920" fill="#bcd6e8"/>')
    E('<circle cx="880" cy="260" r="90" fill="#fff1c4"/>')
    building(-60, 260, 700, 1000, lit_seed=2, wall="#d8c3a5", lit=0.0, floors=6, cols=4)
    E('<rect x="0" y="1250" width="1080" height="670" fill="#e8edf3"/>')
    line("M 0 1250 L 1080 1250", INK, 6)
    # notice board with missing-person posters
    shape("M 640 700 L 1040 700 L 1040 1080 L 640 1080 Z", "#7b5a3c")
    label("ПРОПАЛИ", 34, 840, 750, "#fff", 800)
    for i in range(6):
        px, py = 665 + (i % 3) * 125, 775 + (i // 3) * 150
        shape(f"M {px} {py} L {px+105} {py} L {px+105} {py+135} L {px} {py+135} Z", "#f6f2e8", 4)
        E(f'<rect x="{px+22}" y="{py+12}" width="61" height="66" fill="#9aa0a8"/>')
        circle(px + 52, py + 34, 14, "#6e737a", 3)
        line(f"M {px+14} {py+96} L {px+92} {py+96} M {px+14} {py+112} L {px+70} {py+112}", "#777", 3)
    t2 = min(t, 3.0)
    put(COP, 380, 1700, 1.15, pose_at(COP, rig.mv_special, 0.5 + t2, 4.0))


def window_scene(t, shock=True):
    E('<rect x="0" y="0" width="1080" height="1920" fill="#30343f"/>')
    for r in range(4):
        for c in range(3):
            if (r, c) == (1, 1):
                continue
            wx, wy = 60 + c * 360, 120 + r * 470
            E(f'<rect x="{wx}" y="{wy}" width="240" height="300" fill="#1b2233" stroke="{INK}" stroke-width="6"/>')
            E(f'<rect x="{wx-10}" y="{wy+300}" width="260" height="14" fill="#e9eef5" stroke="{INK}" stroke-width="4"/>')
    # your lit window, bigger
    cid = nid("w")
    defs.append(f'<clipPath id="{cid}"><rect x="300" y="520" width="480" height="560"/></clipPath>')
    E('<rect x="300" y="520" width="480" height="560" fill="#f3c86b"/>')
    E(f'<g clip-path="url(#{cid})">')
    E('<rect x="300" y="520" width="80" height="560" fill="#c8323a" opacity="0.8"/><rect x="700" y="520" width="80" height="560" fill="#c8323a" opacity="0.8"/>')
    shape("M 470 540 L 610 540 L 590 600 L 490 600 Z", "#d8a64a", 4)
    if shock:
        P = pose_at(KID, rig.mv_handsup, 0.6 + min(t, 1.5), 99)
    else:
        P = pose(KID, gy=0.8)
    put(KID, 540, 1600, 1.25, P)
    E("</g>")
    E(f'<rect x="300" y="520" width="480" height="560" fill="none" stroke="{INK}" stroke-width="10"/>')
    line("M 540 520 L 540 1080", INK, 8)
    line("M 300 700 L 780 700", INK, 8)
    E('<rect x="280" y="1080" width="520" height="22" fill="#e9eef5" stroke="#1d1b22" stroke-width="5"/>')
    snow(t, 70, 21)


def phone_scene(t, step):
    E('<rect x="0" y="0" width="1080" height="1920" fill="#16141b"/>')
    E('<rect x="200" y="260" width="680" height="1340" rx="70" fill="#22252b" stroke="#1d1b22" stroke-width="8"/>')
    E('<rect x="232" y="300" width="616" height="1260" rx="44" fill="#1f232c"/>')
    E('<rect x="232" y="300" width="616" height="130" rx="44" fill="#2a2f3a"/>')
    circle(310, 365, 30, "#e3a26b", 4)
    label("Мама", 38, 350, 378, "#fff", 800, anchor="left")
    label("на смене", 24, 350, 410, "#9aa3b5", 600, anchor="left")
    msgs = [("Сынок, я на ночной до 8:00.", 0.0), ("Телефоны сдаём в шкафчик.", 0.5), ("Дверь никому не открывай ❤", 1.0)]
    y = 500
    for s, tt in msgs:
        if t >= tt:
            s = s.replace("❤", "")
            w = text_w(s, 30, 600) + 50
            E(f'<rect x="262" y="{y}" width="{w:.0f}" height="74" rx="22" fill="#3a4152"/>')
            label(s, 30, 287, y + 47, "#fff", 600, anchor="left")
            y += 96
    if step:
        E(f'<rect x="262" y="{y+20}" width="300" height="56" rx="18" fill="#2a2f3a"/>')
        label("не в сети", 26, 412, y + 57, "#e5484d", 800)
    label("02:49", 26, 540, 1520, "#9aa3b5", 600)


def hallway(t, knock=False, clock="02:51", kid_pose="shock", key_turn=None):
    sh = 0
    if knock:
        ph = (t * 3.2) % 1.0
        sh = 8 * math.sin(ph * 60) * max(0, 1 - ph * 4)
    E(f'<g transform="translate({sh:.1f},0)">')
    E('<rect x="0" y="0" width="1080" height="1920" fill="#5c4a3a"/>')
    for i in range(0, 1080, 90):
        line(f"M {i} 0 L {i} 1500", "#53432f", 10, 0.8)
    E('<rect x="0" y="1500" width="1080" height="420" fill="#3d2f25"/>')
    line("M 0 1500 L 1080 1500", INK, 6)
    # padded soviet door
    shape("M 360 380 L 820 380 L 820 1500 L 360 1500 Z", "#4a2a22")
    shape("M 395 420 L 785 420 L 785 1470 L 395 1470 Z", "#7a3b2e", 5)
    for r in range(6):
        for c in range(4):
            dot(440 + c * 100 + (r % 2) * 50, 480 + r * 170, 7, "#d9b36a")
    circle(590, 620, 14, "#c9c6bf", 5)
    E('<rect x="720" y="900" width="40" height="70" rx="8" fill="#c9a34a" stroke="#1d1b22" stroke-width="5"/>')
    circle(740, 1000, 12, "#2a2a2f", 4)
    if key_turn is not None:
        E(f'<g transform="rotate({key_turn:.1f} 740 1000)">')
        shape("M 734 1000 L 746 1000 L 746 1040 L 734 1040 Z", "#c9c6bf", 4)
        circle(740, 1060, 22, "#c9c6bf", 5)
        E("</g>")
    # light under the door gap
    E('<rect x="395" y="1488" width="390" height="10" fill="#ffe7a3" opacity="0.8"/>')
    E("</g>")
    # clock on shelf
    E('<rect x="60" y="560" width="230" height="110" rx="14" fill="#141217" stroke="#1d1b22" stroke-width="6"/>')
    label(clock, 60, 175, 637, "#e5484d", 800)
    if kid_pose == "shock":
        put(KID, 200, 1820, 1.25, pose_at(KID, rig.mv_handsup, 0.6 + min(t, 1.4), 99))
    elif kid_pose == "still":
        put(KID, 200, 1820, 1.25, pose(KID, gx=1.0, gy=0, mouth="line"))
    if knock:
        ph = (t * 3.2) % 1.0
        if ph < 0.45:
            s = 1 + 0.2 * (1 - ph / 0.45)
            E(f'<g transform="translate(870,700) scale({s:.2f}) rotate(-8)">')
            label("ТУК!", 92, 0, 0, "#f2c94c", 800, stroke=18)
            E("</g>")
            E(f'<g transform="translate(860,860) scale({s:.2f}) rotate(6)">')
            label("ТУК!", 70, 0, 0, "#f2c94c", 800, stroke=16)
            E("</g>")


def peephole(t):
    E('<rect x="0" y="0" width="1080" height="1920" fill="#0b0a0d"/>')
    cid = nid("p")
    defs.append(f'<clipPath id="{cid}"><circle cx="540" cy="900" r="460"/></clipPath>')
    E(f'<g clip-path="url(#{cid})">')
    E('<rect x="0" y="400" width="1080" height="1000" fill="#5a6b5a"/>')
    E('<rect x="0" y="400" width="1080" height="420" fill="#7d8e78"/>')
    line("M 0 820 L 1080 820", INK, 6)
    E('<ellipse cx="540" cy="460" rx="160" ry="40" fill="#ffe7a3" opacity="0.6"/>')
    P = pose(COP, gx=0, gy=0, mouth="talk", talk=abs(math.sin(t * 9)) * (1 if 0.4 < t < 2.6 else 0),
             L=(-92, 940, 1), R=(150, 600, -1), kR="fist")
    put(COP, 540, 2300, 2.35, P)
    E("</g>")
    E('<circle cx="540" cy="900" r="460" fill="url(#eye)"/>')
    E('<circle cx="540" cy="900" r="460" fill="none" stroke="#000" stroke-width="30"/>')
    if t > 0.4:
        bubble(560, 330, 460, 150, "Открой. Полиция.\nПлановая проверка.", 36, who="СОСЕД")


def boots(t):
    E('<rect x="0" y="0" width="1080" height="1920" fill="#1a1512"/>')
    E('<rect x="0" y="0" width="1080" height="900" fill="#4a2a22"/>')
    line("M 0 900 L 1080 900", INK, 8)
    E('<rect x="0" y="900" width="1080" height="1020" fill="#3a3a33"/>')
    E('<rect x="0" y="900" width="1080" height="40" fill="#ffe7a3" opacity="0.35"/>')
    E(f'<g transform="translate(0,{330+6*math.sin(t*2):.1f})">')
    for bx in (300, 700):
        shape(f"M {bx-130} 1240 L {bx-130} 980 L {bx+60} 980 Q {bx+90} 1150 {bx+230} 1190 Q {bx+260} 1210 {bx+250} 1250 Z", "#17161b")
        shape(f"M {bx-140} 1240 L {bx+260} 1240 L {bx+260} 1290 L {bx-140} 1290 Z", "#0c0b0e", 6)
        line(f"M {bx-130} 1060 L {bx+70} 1060", "#c8323a", 6)
        for i in range(9):
            r = 14 + (i * 7) % 16
            E(f'<ellipse cx="{bx-100+i*40}" cy="{1215+(i%3)*10}" rx="{r}" ry="{r*0.7:.0f}" fill="#5a4636" stroke="#1d1b22" stroke-width="3"/>')
        for i in range(4):
            dot(bx - 60 + i * 50, 1180 - (i % 2) * 30, 8, "#f4f4f4")
    E("</g>")
    rnd = random.Random(1)
    for i in range(14):
        E(f'<ellipse cx="{rnd.uniform(120,960):.0f}" cy="{rnd.uniform(1650,1790):.0f}" rx="{rnd.uniform(8,22):.0f}" ry="6" fill="#5a4636"/>')


def card(x, y, w, h, ok, title, inner):
    col = "#3fbf5a" if ok else "#e5484d"
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#1c2132" stroke="{col}" stroke-width="7"/>')
    E(f'<path d="M {x} {y+22} Q {x} {y} {x+22} {y} L {x+w-22} {y} Q {x+w} {y} {x+w} {y+22} L {x+w} {y+64} L {x} {y+64} Z" fill="{col}"/>')
    circle(x + 40, y + 32, 18, "#141217", 0)
    if ok:
        line(f"M {x+31} {y+32} L {x+38} {y+40} L {x+50} {y+24}", "#3fbf5a", 5)
    else:
        line(f"M {x+32} {y+24} L {x+48} {y+40} M {x+48} {y+24} L {x+32} {y+40}", "#e5484d", 5)
    label(title, 30, x + w / 2 + 16, y + 44, "#141217", 800)
    cid = nid("k")
    defs.append(f'<clipPath id="{cid}"><rect x="{x+7}" y="{y+64}" width="{w-14}" height="{h-71}" rx="16"/></clipPath>')
    E(f'<g clip-path="url(#{cid})">')
    inner(x, y + 64, w, h - 64)
    E("</g>")


def rule_screen(t, n, title_bad, inner_bad, title_good, inner_good):
    E('<rect x="0" y="0" width="1080" height="1920" fill="#141a2b"/>')
    E('<circle cx="540" cy="900" r="700" fill="#1b2236"/>')
    snow(t, 40, 31, op=0.35)
    k = ease(min(1, t * 3))
    w = text_w(f"ПРАВИЛО {n}", 54, 800) + 80
    E(f'<g transform="translate(540,170) scale({0.6+0.4*k:.2f}) translate(-540,-170)">')
    E(f'<rect x="{540-w/2:.0f}" y="125" width="{w:.0f}" height="92" rx="24" fill="#f2c94c" stroke="#1d1b22" stroke-width="7"/>')
    label(f"ПРАВИЛО {n}", 54, 540, 190, "#141217", 800)
    E("</g>")
    card(70, 270, 940, 420, False, title_bad, inner_bad)
    if t > 1.6:
        card(70, 1270, 940, 420, True, title_good, inner_good)
        E(f'<rect x="0" y="0" width="0" height="0"/>')


# ----- mini scenes inside rule cards
def mini_door_open(x, y, w, h):
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5c4a3a"/>')
    E(f'<rect x="{x+380}" y="{y+40}" width="220" height="{h-40}" fill="#7d8e78" stroke="#1d1b22" stroke-width="6"/>')
    shape(f"M {x+600} {y+40} L {x+700} {y+70} L {x+700} {y+h} L {x+600} {y+h} Z", "#7a3b2e")
    put(COP, x + 490, y + h + 170, 0.55, pose(COP, gx=-0.8, mouth="smile", R=(60, 640, 1)))
    put(KID, x + 230, y + h + 170, 0.55, pose_at(KID, rig.mv_handsup, 1.0, 99))
    big_x(x + w - 120, y + h / 2)


def mini_dark_room(x, y, w, h):
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#10131c"/>')
    shape(f"M {x+520} {y+60} L {x+680} {y+60} L {x+680} {y+h} L {x+520} {y+h} Z", "#2a1a16")
    put(KID, x + 300, y + h + 220, 0.6, pose(KID, gx=1.0, gy=0, mouth="line", R=(10, 720, 1), kR="point"))
    shape(f"M {x+150} {y+h-90} L {x+460} {y+h-90} L {x+470} {y+h} L {x+140} {y+h} Z", "#3a3046")
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#000" opacity="0.35"/>')
    big_check(x + w - 120, y + h / 2)


def mini_phone(text1, text2, bad):
    def f(x, y, w, h):
        E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1c2132"/>')
        E(f'<rect x="{x+330}" y="{y+30}" width="200" height="{h-60}" rx="26" fill="#22252b" stroke="#1d1b22" stroke-width="6"/>')
        E(f'<rect x="{x+344}" y="{y+50}" width="172" height="{h-100}" rx="14" fill="#8fd3e8"/>')
        label(text1, 54, x + 430, y + 140, INK, 800)
        label(text2, 15, x + 430, y + 185, INK, 800)
        circle(x + 430, y + h - 100, 26, "#3fbf5a" if not bad else "#e5484d", 5)
        if bad:
            label("ЕГО ОТДЕЛ", 34, x + 190, y + h / 2 + 12, "#e5484d", 800)
            big_x(x + w - 120, y + h / 2)
        else:
            label("ПОСТ", 34, x + 190, y + h / 2 - 10, "#3fbf5a", 800)
            label("МЕДСЕСТЁР", 26, x + 190, y + h / 2 + 30, "#3fbf5a", 800)
            big_check(x + w - 120, y + h / 2)
    return f


def mini_liza(answer, bad):
    def f(x, y, w, h):
        E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#4d5a6e"/>')
        put(LIZA, x + 170, y + h + 200, 0.6, pose(LIZA, gx=0.8, mouth="talk", talk=0.5))
        put(KID, x + 360, y + h + 220, 0.6, pose(KID, gx=-0.9, mouth="talk", talk=0.4))
        bubble(x + 440, y + 40, 390, 110, answer, 28)
        if bad:
            big_x(x + w - 90, y + h - 90)
        else:
            big_check(x + w - 90, y + h - 90)
    return f


def big_x(x, y):
    E(f'<g transform="translate({x},{y}) rotate(-8)">')
    line("M -50 -50 L 50 50 M 50 -50 L -50 50", INK, 34)
    line("M -50 -50 L 50 50 M 50 -50 L -50 50", "#e5484d", 20)
    E('<rect x="-48" y="44" width="96" height="30" rx="6" fill="#e5484d" stroke="#1d1b22" stroke-width="4"/>')
    label("НЕЛЬЗЯ", 18, 0, 66, "#fff", 800)
    E("</g>")


def big_check(x, y):
    circle(x, y, 50, "#3fbf5a", 6)
    line(f"M {x-22} {y} L {x-6} {y+18} L {x+24} {y-18}", "#fff", 12)


def choice(t):
    E('<rect x="0" y="0" width="1080" height="1920" fill="#141a2b"/>')
    E('<circle cx="540" cy="900" r="700" fill="#1b2236"/>')
    snow(t, 40, 41, op=0.35)
    label("ЧТО ТЫ СДЕЛАЕШЬ?", 66, 540, 220, "#fff", 800, stroke=14)

    def opt(y, letter, title, col, inner):
        E(f'<rect x="70" y="{y}" width="940" height="430" rx="26" fill="#1c2132" stroke="{col}" stroke-width="7"/>')
        circle(150, y + 80, 52, col, 6)
        label(letter, 64, 150, y + 104, "#141217", 800)
        label(title, 44, 600, y + 100, "#fff", 800)
        cid = nid("o")
        defs.append(f'<clipPath id="{cid}"><rect x="80" y="{y+150}" width="920" height="270" rx="18"/></clipPath>')
        E(f'<g clip-path="url(#{cid})">')
        inner(80, y + 150)
        E("</g>")

    def wardrobe(x, y):
        E(f'<rect x="{x}" y="{y}" width="920" height="270" fill="#2a2032"/>')
        shape(f"M {x+300} {y+20} L {x+620} {y+20} L {x+620} {y+300} L {x+300} {y+300} Z", "#6b4a33")
        line(f"M {x+460} {y+20} L {x+460} {y+300}", INK, 6)
        E(f'<rect x="{x+462}" y="{y+23}" width="90" height="280" fill="#120d0b"/>')
        circle(x + 505, y + 120, 12, "#fff", 4); circle(x + 530, y + 120, 12, "#fff", 4)
        dot(x + 508, y + 120, 5, INK); dot(x + 533, y + 120, 5, INK)

    def call_liza(x, y):
        E(f'<rect x="{x}" y="{y}" width="920" height="270" fill="#26324a"/>')
        put(KID, x + 300, y + 560, 0.62, pose(KID, R=(54, 812, 1), gy=0.6, gx=0.4, mouth="line"))
        bubble(x + 520, y + 60, 330, 110, "Лиза, ты не спишь?", 28)

    opt(380, "А", "ПРЯЧЕШЬСЯ В ШКАФ", "#5b8ff0", wardrobe)
    opt(900, "Б", "ЗВОНИШЬ ЛИЗЕ", "#e3b23c", call_liza)
    left = max(0, 5 - int(t))
    circle(540, 1520, 70, "#141217", 7)
    frac = min(1, (t % 1.0)) if t < 5 else 1
    E(f'<circle cx="540" cy="1520" r="70" fill="none" stroke="#e5484d" stroke-width="10" stroke-dasharray="{440*(1-frac):.0f} 440" transform="rotate(-90 540 1520)"/>')
    label(str(left), 70, 540, 1546, "#fff", 800)
    label("ПИШИ В КОММЕНТАХ: А ИЛИ Б", 40, 540, 1700, "#f2c94c", 800, stroke=12)
    label("ЧАСТЬ 2 — ПО ВАШЕМУ ВЫБОРУ", 30, 540, 1760, "#c9cbd6", 800)


# ------------------------------------------------------------------ timeline
# (duration, scene(t), plaque or None, [(t0, t1, "subtitle", {red words})])
def SC(d, fn, plq, subs):
    return dict(d=d, fn=fn, plq=plq, subs=subs)


TL = [
    SC(3.6, lambda t: night_yard(t), "ДВОР · 02:47",
       [(0.0, 1.8, "СОСЕД КОПАЕТ", {}), (1.8, 3.6, "ЯМУ ВО ДВОРЕ.", {"ЯМУ"})]),
    SC(3.4, hole_close, "ЯМА · 164 СМ",
       [(0.0, 1.1, "ДЛИННУЮ.", {}), (1.1, 3.4, "РОВНО В ТВОЙ РОСТ.", {"РОСТ."})]),
    SC(4.2, day_cop, "ДНЁМ",
       [(0.0, 2.1, "СОСЕД — КАПИТАН ПОЛИЦИИ.", {"КАПИТАН"}), (2.1, 4.2, "ДНЁМ ОН ИЩЕТ ПРОПАВШИХ.", {"ПРОПАВШИХ."})]),
    SC(3.8, lambda t: night_yard(t, look_up=t > 1.4), "ДВОР · 02:48",
       [(0.0, 1.6, "ТЫ СМОТРИШЬ ИЗ ОКНА —", {}), (1.6, 3.8, "И ОН ПОДНИМАЕТ ГОЛОВУ.", {"ГОЛОВУ."})]),
    SC(2.4, window_scene, "3 ЭТАЖ · ТВОЁ ОКНО",
       [(0.0, 2.4, "ОН ТЕБЯ ВИДЕЛ.", {"ВИДЕЛ."})]),
    SC(4.0, lambda t: phone_scene(t, t > 2.2), "МАМА НА СМЕНЕ",
       [(0.0, 2.0, "МАМА НА НОЧНОЙ СМЕНЕ.", {}), (2.0, 4.0, "ТЕЛЕФОН — ДО УТРА В ШКАФЧИКЕ.", {"ДО", "УТРА"})]),
    SC(5.0, lambda t: hallway(t, knock=t > 1.1), "ПРИХОЖАЯ · 02:51",
       [(0.0, 1.2, "В 02:51 —", {}), (1.2, 3.0, "СТУК В ДВЕРЬ.", {"СТУК"}), (3.0, 5.0, "ТЫ ОДИН ДОМА.", {"ОДИН"})]),
    SC(4.0, peephole, "ДВЕРНОЙ ГЛАЗОК",
       [(0.0, 1.8, "В ГЛАЗКЕ — КАПИТАН.", {}), (1.8, 4.0, "УЖЕ В ФОРМЕ.", {"ФОРМЕ."})]),
    SC(2.8, boots, "ЩЕЛЬ ПОД ДВЕРЬЮ",
       [(0.0, 2.8, "А НА САПОГАХ — СВЕЖАЯ ЗЕМЛЯ.", {"ЗЕМЛЯ."})]),
    SC(6.6, lambda t: rule_screen(t, 1, "ОТКРЫТЬ ДВЕРЬ", mini_door_open, "СВЕТ НЕ ВКЛЮЧАТЬ · МОЛЧАТЬ", mini_dark_room), None,
       [(0.0, 1.9, "НЕ ОТВЕЧАЙ ЧЕРЕЗ ДВЕРЬ.", {"НЕ"}), (1.9, 4.4, "ОН ПРОВЕРЯЕТ, ДОМА ЛИ ТЫ.", {"ДОМА"}),
        (4.4, 6.6, "ВЫКЛЮЧИ СВЕТ И МОЛЧИ.", {})]),
    SC(6.2, lambda t: rule_screen(t, 2, "ЗВОНИТЬ 02", mini_phone("02", "ДЕЖУРНАЯ ЧАСТЬ", True),
                                  "ЗВОНИТЬ В БОЛЬНИЦУ", mini_phone("03", "ГОРБОЛЬНИЦА №3", False)), None,
       [(0.0, 1.6, "НЕ ЗВОНИ 02.", {"НЕ"}), (1.6, 3.9, "НОЧЬЮ ДЕЖУРИТ ЕГО ОТДЕЛ.", {"ЕГО"}),
        (3.9, 6.2, "ЗВОНИ НА ПОСТ К МАМЕ.", {})]),
    SC(6.4, lambda t: rule_screen(t, 3, "СКАЗАТЬ ПРАВДУ", mini_liza("В 11, а что?", True),
                                  "СОВРАТЬ", mini_liza("Я ночую у бабушки", False)), None,
       [(0.0, 1.8, "УТРОМ ЛИЗА СПРОСИТ:", {}), (1.8, 4.0, "«ВО СКОЛЬКО ТЫ СПИШЬ?»", {}),
        (4.0, 6.4, "ЭТО СПРАШИВАЕТ ЕЁ ПАПА.", {"ПАПА."})]),
    SC(3.4, lambda t: hallway(t, False, "03:00", "still"), "ПРИХОЖАЯ · 03:00",
       [(0.0, 3.4, "03:00. СТУК ЗАТИХ.", {})]),
    SC(4.6, lambda t: hallway(t, False, "03:00", "shock", key_turn=min(90, max(0, (t - 0.4) * 70))), "ЗАМОК",
       [(0.0, 2.3, "В ЗАМКЕ ПОВОРАЧИВАЕТСЯ КЛЮЧ.", {"КЛЮЧ."}), (2.3, 4.6, "МАМА ОСТАВЛЯЛА ЕМУ ЗАПАСНОЙ.", {"ЗАПАСНОЙ."})]),
    SC(6.0, choice, None, []),
]


def subtitle(t, subs):
    for t0, t1, s, red in subs:
        if t0 <= t < t1:
            words = s.split(" ")
            size = 84
            # wrap to lines of max width
            lines, cur = [], []
            for w in words:
                test = " ".join(cur + [w])
                if cur and text_w(test, size) > 940:
                    lines.append(cur); cur = [w]
                else:
                    cur.append(w)
            lines.append(cur)
            n = len(words)
            spoken = int((t - t0) / max(0.01, (t1 - t0) * 0.8) * n) + 1
            pop = ease(min(1, (t - t0) / 0.12))
            E(f'<g transform="translate(540,1180) scale({0.9+0.1*pop:.3f}) translate(-540,-1180)">')
            idx = 0
            for li, ln in enumerate(lines):
                y = 1180 + (li - (len(lines) - 1) / 2) * size * 1.08 + size * 0.36
                tw = text_w(" ".join(ln), size)
                x = 540 - tw / 2
                for w in ln:
                    ww = text_w(w, size)
                    col = "#ffffff" if idx < spoken else "#8e97aa"
                    if idx < spoken and (w in red or w.strip("«».,:—") in red):
                        col = RED
                    d = text_d(w, size, x, y)
                    E(f'<path d="{d}" fill="{INK}" stroke="{INK}" stroke-width="16" stroke-linejoin="round" transform="translate(0,6)"/>')
                    E(f'<path d="{d}" fill="{INK}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>')
                    E(f'<path d="{d}" fill="{col}"/>')
                    x += ww + text_w(" ", size)
                    idx += 1
            E("</g>")
            return


def frame(gt):
    prims.reset()
    defs.append('<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
                '<stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>')
    defs.append('<radialGradient id="eye" cx="50%" cy="50%" r="50%"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
                '<stop offset="1" stop-color="#000" stop-opacity="0.85"/></radialGradient>')
    acc = 0
    for sc in TL:
        if gt < acc + sc["d"] or sc is TL[-1]:
            t = gt - acc
            E(cam(min(1, t / sc["d"]), 1.0, 1.05))
            sc["fn"](t)
            E("</g>")
            vignette()
            if sc["plq"]:
                plaque(sc["plq"])
            subtitle(t, sc["subs"])
            break
        acc += sc["d"]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{VW}" height="{VH}" viewBox="0 0 {VW} {VH}">'
            f'<defs>{"".join(defs)}</defs>' + "".join(out) + "</svg>")


TOTAL = sum(s["d"] for s in TL)

if __name__ == "__main__":
    mode = sys.argv[1]
    os.makedirs("/home/claude/vf", exist_ok=True)
    if mode == "stills":
        acc = 0
        for i, sc in enumerate(TL):
            t = acc + sc["d"] * 0.7
            open(f"/home/claude/vf/s_{i:02d}.svg", "w").write(frame(t))
            subprocess.run(["rsvg-convert", "-w", "540", f"/home/claude/vf/s_{i:02d}.svg", "-o", f"/home/claude/vf/s_{i:02d}.png"], check=True)
            acc += sc["d"]
        print("total", TOTAL)
    else:
        a, b = int(sys.argv[2]), int(sys.argv[3])
        for n in range(a, b):
            p = f"/home/claude/vf/f_{n:05d}.svg"
            open(p, "w").write(frame(n / FPS))
            subprocess.run(["rsvg-convert", "-w", str(VW), "-h", str(VH), p, "-o", f"/home/claude/vf/f_{n:05d}.png"], check=True)
            os.remove(p)
