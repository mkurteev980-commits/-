#!/usr/bin/env python3
# New cast for «Последняя электричка», on the same IK rig as before but fully data-driven.
import math, sys
sys.path.insert(0, "/home/claude")
import prims
from prims import *  # noqa
from rig import ik, ang_of, lerp, ease, face, draw_hand, Char


# ------------------------------------------------------------------ generic assembly
def draw_char2(ch, P):
    cx = ch.cx
    bob = P["bob"]
    E(f'<ellipse cx="{cx}" cy="{GROUND+16}" rx="{70+ch.shdx}" ry="16" fill="#000" opacity="0.3"/>')
    feet = []
    for s in (-1, 1):
        hip = (cx + s * ch.hipdx, ch.hipy + bob)
        adx, ady = P["ank"][s]
        ank = (cx + s * (ch.ankle[0] + adx), ch.ankle[1] + ady)
        L = (ch.ankle[1] - ch.hipy) * 0.506
        knee, ank2 = ik(hip, ank, L, L, -s)
        tube([hip, knee, ank2], ch.legw, ch.pants, ch.pants2)
        if getattr(ch, "boot_top", None):  # tall boots / valenki cover the shin
            col, col2, h = ch.boot_top
            k = max(0.0, 1 - h / max(1, math.dist(knee, ank2)))
            bt = (lerp(knee[0], ank2[0], k), lerp(knee[1], ank2[1], k))
            tube([bt, ank2], ch.legw + 8, col, col2, cap="butt")
        feet.append((s, ank2))
    for s, a in feet:
        if getattr(ch, "feet", None):
            ch.feet(a[0] + s * 6, a[1] + 24, s)
        else:
            col, sole, sn = ch.shoe
            shoe(a[0] + s * 6, a[1] + 24, col, sole, flip=(s < 0), sneaker=sn)
    hg = f'<g transform="translate({P["hdx"]:.1f},{bob + P["hdy"]:.1f}) rotate({P["tilt"]:.1f} {cx} {ch.neck[2]})">'
    if getattr(ch, "head_back", None):
        E(hg); ch.head_back(cx, ch.htop); E("</g>")
    E(f'<g transform="translate(0,{bob:.1f})">')
    if getattr(ch, "back", None):
        ch.back(cx)
    if getattr(ch, "lower", None):
        ch.lower(cx)
    ch.torso(cx)
    E("</g>")
    nw, n0, n1 = ch.neck
    E(f'<g transform="translate(0,{bob:.1f})">')
    shape(f"M {cx-nw} {n0+P['hdy']*0.5:.1f} L {cx+nw} {n0+P['hdy']*0.5:.1f} L {cx+nw} {n1} L {cx-nw} {n1} Z", ch.skin, 5)
    if getattr(ch, "collar", None):
        ch.collar(cx)
    E("</g>")
    E(hg)
    face(ch.cx, ch.htop, ch.hw, ch.hh, ch.skin, ch.sk2, ch.face, P)
    ch.head_over(cx, ch.htop, P)
    E("</g>")
    arms = {}
    for s, key in ((-1, "L"), (1, "R")):
        S = (cx + s * ch.shdx, ch.shy + bob - P["shrug"])
        tx, ty, bend = P[key]
        El, Wr = ik(S, (cx + tx, ty + bob), ch.ua, ch.fa, -s * bend)
        arms[key] = (S, El, Wr)
    hands = {}
    for s, key in ((-1, "L"), (1, "R")):
        S, El, Wr = arms[key]
        tube([S, El], ch.aw + 2, ch.sleeve, ch.sleeve2)
        tube([El, Wr], ch.aw, ch.sleeve, ch.sleeve2)
        v = (Wr[0] - El[0], Wr[1] - El[1])
        Lv = math.hypot(*v) or 1
        if getattr(ch, "cuff", None):
            c0 = (Wr[0] - v[0] / Lv * 18, Wr[1] - v[1] / Lv * 18)
            tube([c0, Wr], ch.aw + 8, ch.cuff, ch.cuff2, cap="butt")
        hands[key] = (Wr[0] + v[0] / Lv * 14, Wr[1] + v[1] / Lv * 14, ang_of(v), s)
    if getattr(ch, "props", None):
        ch.props(hands, P)
    for key in ("L", "R"):
        x, y, a, s = hands[key]
        sk, sd = getattr(ch, "glove", (ch.skin, ch.sk2))
        draw_hand(P["k" + key], x, y, a, sk, sd, ch.hs, mirror=(s < 0))
    if getattr(ch, "front", None):
        E(f'<g transform="translate(0,{bob:.1f})">'); ch.front(cx); E("</g>")


def base_pose2(ch):
    b = ch.base
    return dict(bob=0.0, shrug=0.0, hdx=0.0, hdy=0.0, tilt=0.0, gx=b["gx"], gy=b["gy"], blink=0.0, wide=0.0,
                brow=0.0, mouth=None, talk=0.0, L=b["L"], R=b["R"], kL=b.get("kL", "fist"), kR=b.get("kR", "fist"),
                ank={-1: (0, 0), 1: (0, 0)})


# ------------------------------------------------------------------ 1. ТЫ — Костя, 15
def you_torso(cx):
    o, o2 = "#e57a2e", "#bd5d1c"
    d = f"M {cx-66} 792 Q {cx-68} 760 {cx-36} 756 L {cx+36} 756 Q {cx+68} 760 {cx+66} 792 L {cx+64} 1010 L {cx-64} 1010 Z"
    shaded(d, o, f"M {cx+22} 700 L {cx+100} 700 L {cx+100} 1040 L {cx+18} 1040 Z", o2)
    cid = nid("c"); defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    E(f'<g clip-path="url(#{cid})">')
    for y in range(812, 1010, 40):
        line(f"M {cx-80} {y} Q {cx} {y+8} {cx+80} {y}", o2, 4)
    E("</g>")
    line(f"M {cx} 760 L {cx} 1008", INK, 4)
    for y in (790, 860, 930):
        E(f'<rect x="{cx-4}" y="{y}" width="8" height="16" rx="2" fill="#c9c6bf" stroke="{INK}" stroke-width="2.5"/>')
    shape(f"M {cx-70} 995 L {cx+70} 995 L {cx+70} 1022 L {cx-70} 1022 Z", "#2b2d33", 5)
    # backpack straps
    for s in (-1, 1):
        shape(f"M {cx+s*30} 758 L {cx+s*48} 758 L {cx+s*52} 960 L {cx+s*36} 960 Z", "#22252b", 4)
        E(f'<rect x="{cx+s*44-10}" y="890" width="20" height="14" rx="3" fill="#9aa0a8" stroke="{INK}" stroke-width="3"/>')


def you_collar(cx):
    shape(f"M {cx-48} 742 Q {cx} 768 {cx+48} 742 L {cx+44} 770 Q {cx} 790 {cx-44} 770 Z", "#bd5d1c", 5)
    # headphones round the neck
    line(f"M {cx-40} 748 Q {cx} 790 {cx+40} 748", INK, 10)
    line(f"M {cx-40} 748 Q {cx} 790 {cx+40} 748", "#3a3d44", 5)
    circle(cx - 42, 752, 14, "#3a3d44", 5); circle(cx + 42, 752, 14, "#3a3d44", 5)


def you_back(cx):
    shape(f"M {cx-78} 780 Q {cx-88} 760 {cx-60} 752 L {cx+60} 752 Q {cx+88} 760 {cx+78} 780 L {cx+84} 980 L {cx-84} 980 Z", "#2b2f3a")


def you_head(cx, top, P):
    # curly dark hair poking from under a grey beanie with a pompom
    for dx, dy in ((-40, 34), (-22, 30), (-4, 33), (14, 29), (32, 33), (44, 40)):
        circle(cx + dx, top + dy, 11, "#3a2418", 4)
    shape(f"M {cx-56} {top+30} Q {cx-60} {top-46} {cx} {top-48} Q {cx+60} {top-46} {cx+56} {top+30} Z", "#7c8592")
    shape(f"M {cx-60} {top+14} L {cx+60} {top+14} L {cx+60} {top+40} L {cx-60} {top+40} Z", "#5f6773", 5)
    for i in range(-5, 6):
        line(f"M {cx+i*11} {top+18} L {cx+i*11} {top+36}", "#4c535e", 3)
    circle(cx + 4, top - 52, 20, "#e8e3d8", 5)


def you_props(h, P):
    pass


# ------------------------------------------------------------------ 2. КОНТРОЛЁР — Тамара Павловна
def ctrl_lower(cx):
    d = f"M {cx-96} 960 L {cx+96} 960 L {cx+104} 1150 L {cx-104} 1150 Z"
    shaded(d, "#2c3a63", f"M {cx+30} 940 L {cx+140} 940 L {cx+140} 1170 L {cx+26} 1170 Z", "#202b4c")
    line(f"M {cx} 1000 L {cx} 1150", INK, 4)


def ctrl_torso(cx):
    b, b2 = "#344878", "#26365e"
    d = f"M {cx-104} 712 Q {cx-108} 668 {cx-64} 662 L {cx+64} 662 Q {cx+108} 668 {cx+104} 712 L {cx+108} 990 Q {cx} 1010 {cx-108} 990 Z"
    shaded(d, b, f"M {cx+40} 610 L {cx+150} 610 L {cx+150} 1040 L {cx+34} 1040 Z", b2)
    shape(f"M {cx-30} 662 L {cx+30} 662 L {cx} 720 Z", "#e9eef5", 5)
    shape(f"M {cx-30} 662 L {cx-50} 676 L {cx-8} 760 L {cx} 720 Z", b, 5)
    shape(f"M {cx+30} 662 L {cx+50} 676 L {cx+8} 760 L {cx} 720 Z", b2, 5)
    for y in (790, 850, 910):
        circle(cx - 16, y, 7, "#e2b33d", 3); circle(cx + 16, y, 7, "#e2b33d", 3)
    # badge «КОНТРОЛЁР»
    shape(f"M {cx-92} 740 L {cx-34} 740 L {cx-34} 770 L {cx-92} 770 Z", "#e2b33d", 4)
    line(f"M {cx-84} 755 L {cx-42} 755", "#7a5a1a", 4)
    # bag strap + leather bag on the hip
    line(f"M {cx+70} 668 L {cx-96} 960", INK, 14)
    line(f"M {cx+70} 668 L {cx-96} 960", "#7a4a2a", 8)


def ctrl_front(cx):
    shape(f"M {cx-150} 930 L {cx-60} 930 L {cx-54} 1030 L {cx-156} 1030 Z", "#8a5530")
    shape(f"M {cx-150} 930 L {cx-60} 930 L {cx-62} 966 L {cx-148} 966 Z", "#6e4224", 4)
    circle(cx - 105, 966, 6, "#e2b33d", 3)
    E(f'<path d="M {cx-140} 990 L {cx-70} 990" stroke="#6e4224" stroke-width="3"/>')


def ctrl_head_back(cx, top):
    for dx, dy in ((-62, 40), (-66, 70), (-58, 96), (62, 40), (66, 70), (58, 96)):
        circle(cx + dx, top + dy, 20, "#efd27a", 5)


def ctrl_head(cx, top, P):
    for dx in range(-44, 50, 22):
        circle(cx + dx, top + 8, 17, "#efd27a", 5)
    # conductor cap
    shape(f"M {cx-62} {top-4} Q {cx-74} {top-44} {cx-30} {top-52} L {cx+32} {top-52} Q {cx+76} {top-44} {cx+62} {top-4} Z", "#2c3a63")
    shape(f"M {cx-62} {top-14} L {cx+62} {top-14} L {cx+62} {top+4} L {cx-62} {top+4} Z", "#1f2843", 5)
    shape(f"M {cx-60} {top+4} Q {cx} {top+26} {cx+60} {top+4} L {cx+54} {top} L {cx-54} {top} Z", "#141318", 5)
    shape(f"M {cx-14} {top-40} L {cx+14} {top-40} L {cx+10} {top-18} L {cx-10} {top-18} Z", "#e2b33d", 4)
    dot(cx + 34, top + 34, 4.5, "#5a3a26")  # mole
    if P["mouth"] is None:  # wide lipstick grin with a gold tooth
        my = top + ch_ctrl.hh * 0.83
        E(f'<path d="M {cx-24} {my-4} Q {cx} {my+18} {cx+24} {my-4} Q {cx} {my+2} {cx-24} {my-4} Z" fill="#fff" stroke="#b0222c" stroke-width="6" stroke-linejoin="round"/>')
        E(f'<rect x="{cx+4}" y="{my-2}" width="8" height="8" fill="#e2b33d"/>')


def ctrl_props(h, P):
    x, y, a, s = h["R"]
    E(f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.1f})">')
    shape("M -8 10 L 8 10 L 12 60 L 4 60 L 0 24 L -4 60 L -12 60 Z", "#9aa0a8", 4)
    shape("M -14 -4 L 14 -4 L 14 14 L -14 14 Z", "#5f6773", 4)
    E("</g>")


# ------------------------------------------------------------------ 3. ДЕД С ГРИБАМИ — Михалыч
def ded_lower(cx):
    d = f"M {cx-92} 960 L {cx+92} 960 L {cx+108} 1110 L {cx-108} 1110 Z"
    shaded(d, "#8a5a3a", f"M {cx+30} 940 L {cx+140} 940 L {cx+140} 1130 L {cx+26} 1130 Z", "#6e4529")
    shape(f"M {cx-110} 1100 L {cx+110} 1100 L {cx+112} 1124 L {cx-112} 1124 Z", "#efe6d6", 5)
    line(f"M {cx+6} 960 L {cx+8} 1110", INK, 4)


def ded_torso(cx):
    t, t2 = "#8a5a3a", "#6e4529"
    d = f"M {cx-98} 708 Q {cx-102} 668 {cx-60} 662 L {cx+60} 662 Q {cx+102} 668 {cx+98} 708 L {cx+94} 980 L {cx-94} 980 Z"
    shaded(d, t, f"M {cx+36} 610 L {cx+140} 610 L {cx+140} 1010 L {cx+30} 1010 Z", t2)
    shape(f"M {cx+6} 690 L {cx+18} 690 L {cx+18} 980 L {cx+6} 980 Z", "#efe6d6", 4)
    shape(f"M {cx-96} 930 L {cx+96} 930 L {cx+96} 956 L {cx-96} 956 Z", "#3a2a1e", 5)  # rope belt
    for y in (760, 830, 900):
        shape(f"M {cx-12} {y} L {cx+4} {y} L {cx+4} {y+8} L {cx-12} {y+8} Z", "#3a2a1e", 3)
    for sx, sy in ((-60, 780), (50, 860), (-40, 900)):
        E(f'<rect x="{cx+sx}" y="{sy}" width="26" height="18" fill="#a5754e" stroke="{INK}" stroke-width="3" transform="rotate(8 {cx+sx} {sy})"/>')


def ded_collar(cx):
    shape(f"M {cx-70} 660 Q {cx} 640 {cx+70} 660 Q {cx+80} 700 {cx+40} 712 Q {cx} 690 {cx-40} 712 Q {cx-80} 700 {cx-70} 660 Z", "#efe6d6")


def ded_head(cx, top, P):
    # big white beard over the chin
    open_ = P["mouth"] == "talk"
    shape(f"M {cx-50} {top+80} Q {cx-58} {top+150} {cx-20} {top+176} Q {cx} {top+196} {cx+20} {top+176} Q {cx+58} {top+150} {cx+50} {top+80} "
          f"Q {cx+30} {top+96} {cx} {top+94} Q {cx-30} {top+96} {cx-50} {top+80} Z", "#eeeae2")
    line(f"M {cx-20} {top+120} Q {cx-10} {top+150} {cx-14} {top+170} M {cx+18} {top+120} Q {cx+10} {top+150} {cx+12} {top+168}", "#c9c3b6", 3)
    shape(f"M {cx-34} {top+92} Q {cx-18} {top+80} {cx} {top+88} Q {cx+18} {top+80} {cx+34} {top+92} Q {cx+18} {top+100} {cx} {top+94} Q {cx-18} {top+100} {cx-34} {top+92} Z", "#e4dfd5", 4)
    if open_:
        E(f'<ellipse cx="{cx}" cy="{top+106}" rx="9" ry="{2+P["talk"]*7:.1f}" fill="#5a1a20" stroke="{INK}" stroke-width="3.5"/>')
    E(f'<ellipse cx="{cx+4}" cy="{top+74}" rx="12" ry="9" fill="#d9776c" stroke="{INK}" stroke-width="4"/>')  # red nose
    # ushanka
    shape(f"M {cx-60} {top+20} Q {cx-66} {top-50} {cx} {top-52} Q {cx+66} {top-50} {cx+60} {top+20} Z", "#6b4a33")
    shape(f"M {cx-66} {top-4} L {cx+66} {top-4} L {cx+66} {top+22} L {cx-66} {top+22} Z", "#9a7a5a", 5)
    for s in (-1, 1):
        shape(f"M {cx+s*56} {top+12} L {cx+s*72} {top+12} L {cx+s*70} {top+84} Q {cx+s*62} {top+92} {cx+s*54} {top+84} Z", "#9a7a5a", 5)


def ded_props(h, P):
    x, y, a, s = h["L"]
    E(f'<g transform="translate({x:.1f},{y+8:.1f})">')
    line("M -46 28 Q 0 -40 46 28", INK, 12)
    line("M -46 28 Q 0 -40 46 28", "#b88a4a", 6)
    for i, (mx, my, col) in enumerate(((-30, 24, "#9b4a2a"), (-6, 18, "#c8323a"), (20, 22, "#8a5a2a"), (34, 30, "#9b4a2a"))):
        E(f'<rect x="{mx-4}" y="{my}" width="9" height="18" fill="#f1e8d6" stroke="{INK}" stroke-width="3"/>')
        E(f'<path d="M {mx-16} {my+4} Q {mx} {my-16} {mx+16} {my+4} Z" fill="{col}" stroke="{INK}" stroke-width="3.5"/>')
        if col == "#c8323a":
            dot(mx - 4, my - 2, 2.5, "#fff"); dot(mx + 5, my, 2.5, "#fff")
    shape("M -56 30 L 56 30 L 46 96 L -46 96 Z", "#c89a5a")
    for yy in (48, 66, 84):
        line(f"M -52 {yy} L 52 {yy}", "#9a7038", 3)
    for xx in range(-40, 50, 16):
        line(f"M {xx} 32 L {xx*0.85:.0f} 94", "#9a7038", 3)
    E("</g>")


def valenok(x, y, s):
    E(f'<g transform="translate({x},{y}) scale({-1 if s < 0 else 1},1)">')
    shape("M -30 2 L -30 -40 L 14 -40 Q 22 -16 44 -10 Q 52 -4 48 2 Z", "#8d8f96")
    shape("M -32 0 L 50 0 L 50 8 L -32 8 Z", "#2a2a2f", 4)
    E("</g>")


# ------------------------------------------------------------------ 4. СТУДЕНТКА — Ира
def ira_back(cx):
    # guitar case behind
    shape(f"M {cx+40} 600 Q {cx+70} 590 {cx+86} 620 L {cx+112} 860 Q {cx+150} 900 {cx+138} 990 Q {cx+120} 1060 {cx+40} 1050 Q {cx-10} 1000 {cx+20} 920 L {cx+30} 620 Z", "#4a3f55")


def ira_lower(cx):
    d = f"M {cx-74} 960 L {cx+74} 960 L {cx+84} 1130 L {cx-84} 1130 Z"
    shaded(d, "#eef0f4", f"M {cx+22} 940 L {cx+120} 940 L {cx+120} 1150 L {cx+18} 1150 Z", "#c9ced8")
    line(f"M {cx} 960 L {cx} 1128", INK, 4)


def ira_torso(cx):
    w, w2 = "#eef0f4", "#c9ced8"
    d = f"M {cx-74} 736 Q {cx-76} 704 {cx-44} 700 L {cx+44} 700 Q {cx+76} 704 {cx+74} 736 L {cx+74} 990 L {cx-74} 990 Z"
    shaded(d, w, f"M {cx+26} 650 L {cx+110} 650 L {cx+110} 1020 L {cx+22} 1020 Z", w2)
    cid = nid("c"); defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    E(f'<g clip-path="url(#{cid})">')
    for y in range(760, 990, 46):
        line(f"M {cx-90} {y} Q {cx} {y+10} {cx+90} {y}", w2, 4)
    E("</g>")
    line(f"M {cx} 704 L {cx} 988", INK, 4)
    shape(f"M {cx-54} 880 L {cx-20} 880 L {cx-20} 930 L {cx-54} 930 Z", w2, 4)
    shape(f"M {cx+20} 880 L {cx+54} 880 L {cx+54} 930 L {cx+20} 930 Z", w2, 4)
    # strap of the guitar case
    line(f"M {cx+50} 702 L {cx-60} 960", INK, 12)
    line(f"M {cx+50} 702 L {cx-60} 960", "#3a3d44", 6)


def ira_collar(cx):
    # long red knitted scarf
    shape(f"M {cx-50} 690 Q {cx} 720 {cx+50} 690 L {cx+52} 728 Q {cx} 758 {cx-52} 728 Z", "#c8323a")
    shape(f"M {cx+8} 730 L {cx+44} 726 L {cx+50} 880 L {cx+14} 884 Z", "#c8323a")
    for i in range(5):
        line(f"M {cx+14} {760+i*24} L {cx+46} {756+i*24}", "#a3242b", 3)
    for i in range(4):
        line(f"M {cx+18+i*9} 884 L {cx+18+i*9} 904", "#c8323a", 4)


def ira_head_back(cx, top):
    shape(f"M {cx-56} {top+20} Q {cx-70} {top+130} {cx-58} {top+210} L {cx+58} {top+210} Q {cx+70} {top+130} {cx+56} {top+20} Z", "#17151a")


def ira_head(cx, top, P):
    shape(f"M {cx-52} {top+80} Q {cx-60} {top-12} {cx} {top-12} Q {cx+60} {top-12} {cx+52} {top+80} "
          f"Q {cx+46} {top+30} {cx+20} {top+14} Q {cx} {top+30} {cx-30} {top+18} Q {cx-46} {top+34} {cx-52} {top+80} Z", "#17151a")
    # big pink headphones
    line(f"M {cx-58} {top+50} Q {cx-60} {top-30} {cx} {top-32} Q {cx+60} {top-30} {cx+58} {top+50}", INK, 16)
    line(f"M {cx-58} {top+50} Q {cx-60} {top-30} {cx} {top-32} Q {cx+60} {top-30} {cx+58} {top+50}", "#e98aa8", 8)
    for s in (-1, 1):
        shape(f"M {cx+s*48} {top+34} Q {cx+s*76} {top+30} {cx+s*76} {top+62} Q {cx+s*76} {top+92} {cx+s*48} {top+88} Z", "#e98aa8", 5)


# ------------------------------------------------------------------ 5. МАШИНИСТ — Захарыч
def mash_torso(cx):
    j, j2 = "#2f3a52", "#232b3e"
    d = f"M {cx-100} 704 Q {cx-104} 664 {cx-62} 658 L {cx+62} 658 Q {cx+104} 664 {cx+100} 704 L {cx+92} 1000 L {cx-92} 1000 Z"
    shaded(d, j, f"M {cx+40} 610 L {cx+140} 610 L {cx+140} 1040 L {cx+34} 1040 Z", j2)
    # orange signal vest with reflective stripes
    v = f"M {cx-84} 690 L {cx-30} 670 L {cx-16} 1000 L {cx-90} 1000 Z M {cx+84} 690 L {cx+30} 670 L {cx+16} 1000 L {cx+90} 1000 Z"
    E(f'<path d="{v}" fill="#f07c22" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    for y in (860, 910):
        E(f'<rect x="{cx-90}" y="{y}" width="74" height="14" fill="#e8ecef" stroke="{INK}" stroke-width="3"/>')
        E(f'<rect x="{cx+16}" y="{y}" width="74" height="14" fill="#e8ecef" stroke="{INK}" stroke-width="3"/>')
    shape(f"M {cx-74} 760 L {cx-36} 760 L {cx-34} 800 L {cx-72} 800 Z", "#d86a18", 4)
    E(f'<rect x="{cx+40}" y="740" width="8" height="40" fill="#2f63b8" stroke="{INK}" stroke-width="2.5"/>')
    shape(f"M {cx-92} 968 L {cx+92} 968 L {cx+92} 990 L {cx-92} 990 Z", "#1f1d22", 5)


def mash_head(cx, top, P):
    for i in range(30):
        a = i * 2.399
        rr = 0.5 + 0.5 * ((i * 37) % 11) / 11
        dot(cx + math.cos(a) * 40 * rr, top + 124 - 22 + math.sin(a) * 12 * rr, 2, "#6d5a4e", 0.6)
    shape(f"M {cx-60} {top+18} Q {cx-68} {top-34} {cx-26} {top-40} L {cx+28} {top-40} Q {cx+70} {top-34} {cx+62} {top+18} Z", "#2f3a52")
    shape(f"M {cx-58} {top+18} Q {cx} {top+44} {cx+60} {top+18} L {cx+54} {top+12} L {cx-52} {top+12} Z", "#141318", 5)
    shape(f"M {cx-18} {top-26} L {cx+18} {top-26} L {cx+18} {top-4} L {cx-18} {top-4} Z", "#e2b33d", 4)
    line(f"M {cx-10} {top-15} L {cx+10} {top-15}", "#8a5a1a", 3)


def mash_props(h, P):
    x, y, a, s = h["R"]
    E(f'<g transform="translate({x:.1f},{y+10:.1f})">')
    line("M 0 -6 L 0 22", INK, 6)
    shape("M -24 22 L 24 22 L 28 92 L -28 92 Z", "#c8323a")
    E('<rect x="-18" y="34" width="36" height="40" rx="6" fill="#ffd36b" stroke="#1d1b22" stroke-width="4"/>')
    E('<circle cx="0" cy="54" r="40" fill="#ffd36b" opacity="0.18"/>')
    E("</g>")


# ------------------------------------------------------------------ cast
ch_ctrl = None


def make_cast():
    global ch_ctrl
    C = []
    k = Char(); k.key = "you"; k.name = "ТЫ"; k.col = "#e57a2e"; k.cx = 330
    k.skin, k.sk2 = "#ecc29c", "#d1a27c"
    k.sleeve, k.sleeve2 = "#e57a2e", "#bd5d1c"
    k.pants, k.pants2 = "#3c3f48", "#2c2e35"
    k.hipy, k.hipdx, k.legw = 1012, 24, 42
    k.ankle = (30, 1290); k.shoe = ("#f2f2f0", "#22252b", True)
    k.shy, k.shdx, k.ua, k.fa, k.aw = 786, 62, 106, 100, 40
    k.hs = 0.9; k.cuff, k.cuff2 = "#2b2d33", "#1f2026"
    k.neck = (14, 730, 760); k.htop, k.hw, k.hh = 614, 92, 118
    k.face = dict(er=13, mouth="line", brow_c="#3a2418", jaw=0.86, blush=True)
    k.base = dict(L=(-74, 1004, 1), R=(74, 1004, 1), gx=0.6, gy=0)
    k.torso, k.collar, k.back, k.head_over = you_torso, you_collar, you_back, you_head
    C.append(k)

    c = Char(); c.key = "ctrl"; c.name = "КОНТРОЛЁР"; c.col = "#5b8ff0"; c.cx = 870
    c.skin, c.sk2 = "#efc3a0", "#d4a07d"
    c.sleeve, c.sleeve2 = "#344878", "#26365e"
    c.pants, c.pants2 = "#3a3138", "#2a2329"
    c.hipy, c.hipdx, c.legw = 1060, 44, 62
    c.ankle = (46, 1290); c.shoe = ("#17161b", "#0c0b0e", False)
    c.shy, c.shdx, c.ua, c.fa, c.aw = 700, 98, 140, 120, 56
    c.hs = 1.0
    c.neck = (22, 630, 666); c.htop, c.hw, c.hh = 514, 116, 126
    c.face = dict(er=12, lid=0.35, jaw=0.96, blush=True, brow_c="#8a6a3a")
    c.base = dict(L=(-60, 960, 1), R=(118, 900, 1), gx=-0.5, gy=0)
    c.lower, c.torso, c.front, c.head_back, c.head_over, c.props = ctrl_lower, ctrl_torso, ctrl_front, ctrl_head_back, ctrl_head, ctrl_props
    ch_ctrl = c
    C.append(c)

    d = Char(); d.key = "ded"; d.name = "ДЕД МИХАЛЫЧ"; d.col = "#e3b23c"; d.cx = 1410
    d.skin, d.sk2 = "#e2b08e", "#c48f6e"
    d.sleeve, d.sleeve2 = "#8a5a3a", "#6e4529"
    d.pants, d.pants2 = "#4a4a52", "#38383f"
    d.hipy, d.hipdx, d.legw = 1000, 36, 54
    d.ankle = (42, 1288); d.feet = valenok
    d.boot_top = ("#8d8f96", "#6f7178", 120)
    d.shy, d.shdx, d.ua, d.fa, d.aw = 696, 94, 135, 120, 54
    d.hs = 1.0; d.cuff, d.cuff2 = "#efe6d6", "#d6ccb9"
    d.neck = (20, 620, 662); d.htop, d.hw, d.hh = 512, 104, 124
    d.face = dict(er=12, lid=0.25, jaw=0.95, brow="worried", brow_c="#e8e3d8", mouth="none")
    d.base = dict(L=(-104, 930, 1), R=(150, 640, -1), kR="point", gx=0.8, gy=0)
    d.lower, d.torso, d.collar, d.head_over, d.props = ded_lower, ded_torso, ded_collar, ded_head, ded_props
    C.append(d)

    i = Char(); i.key = "ira"; i.name = "ИРА"; i.col = "#e98aa8"; i.cx = 1930
    i.skin, i.sk2 = "#f1d3bd", "#d6b29a"
    i.sleeve, i.sleeve2 = "#eef0f4", "#c9ced8"
    i.pants, i.pants2 = "#2d3448", "#222838"
    i.hipy, i.hipdx, i.legw = 1010, 26, 40
    i.ankle = (28, 1290); i.shoe = ("#1c1b20", "#0c0b0e", False)
    i.boot_top = ("#1c1b20", "#121115", 110)
    i.shy, i.shdx, i.ua, i.fa, i.aw = 732, 70, 100, 98, 40
    i.hs = 0.85
    i.neck = (14, 668, 704); i.htop, i.hw, i.hh = 560, 90, 118
    i.face = dict(er=13, jaw=0.8, brow_c="#17151a", mouth="line")
    i.base = dict(L=(-70, 960, 1), R=(70, 960, 1), gx=0, gy=0)
    i.back, i.lower, i.torso, i.collar, i.head_back, i.head_over = ira_back, ira_lower, ira_torso, ira_collar, ira_head_back, ira_head
    C.append(i)

    m = Char(); m.key = "mash"; m.name = "МАШИНИСТ"; m.col = "#f07c22"; m.cx = 2400
    m.skin, m.sk2 = "#e6b693", "#c99573"
    m.sleeve, m.sleeve2 = "#2f3a52", "#232b3e"
    m.pants, m.pants2 = "#2b3344", "#212736"
    m.hipy, m.hipdx, m.legw = 994, 34, 58
    m.ankle = (40, 1288); m.shoe = ("#17161b", "#0c0b0e", False)
    m.shy, m.shdx, m.ua, m.fa, m.aw = 692, 94, 140, 122, 52
    m.hs = 1.0; m.glove = ("#3a3d44", "#2a2c31")
    m.neck = (20, 618, 660); m.htop, m.hw, m.hh = 512, 104, 124
    m.face = dict(er=12, lid=0.45, jaw=1.0, moustache="#4a3324", brow="angry", mouth="line")
    m.base = dict(L=(-100, 930, 1), R=(108, 930, 1), gx=-0.3, gy=0.1)
    m.torso, m.head_over, m.props = mash_torso, mash_head, mash_props
    C.append(m)
    return C


if __name__ == "__main__":
    import subprocess
    cast = make_cast()
    reset()
    prims.DETAIL[0] = True
    defs.append(prims.DETAIL_DEFS)
    defs.append('<radialGradient id="bg" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#3a3540"/>'
                '<stop offset="0.65" stop-color="#26232b"/><stop offset="1" stop-color="#151318"/></radialGradient>')
    import base64
    b64 = base64.b64encode(open("/home/claude/bg_wide.jpg", "rb").read()).decode()
    defs.append('<filter id="bgblur"><feGaussianBlur stdDeviation="5"/></filter>')
    E(f'<image href="data:image/jpeg;base64,{b64}" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice" filter="url(#bgblur)"/>')
    E(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#0a0c14" opacity="0.45"/>')
    E(f'<rect x="0" y="{GROUND}" width="{W}" height="{H-GROUND}" fill="#1b191f" opacity="0.6"/>')
    E(f'<path d="M 0 {GROUND} L {W} {GROUND}" stroke="#4a4552" stroke-width="4"/>')
    import random
    rnd = random.Random(7)
    for _ in range(0):
        dot(rnd.uniform(0, W), rnd.uniform(0, GROUND - 20), rnd.choice([2.5, 3, 4, 5]), "#ffffff", rnd.uniform(0.2, 0.55))
    text("ПОСЛЕДНЯЯ ЭЛЕКТРИЧКА · ГЕРОИ", 60, W / 2, 112, "#ffffff", 800, track=0.02)
    caps = {"you": "15 лет · уснул в последней электричке", "ctrl": "проверяет не билеты",
            "ded": "знает правила вагона", "ira": "спит с открытыми глазами", "mash": "объявляет станцию, которой нет"}
    for ch in cast:
        P = base_pose2(ch)
        E(f'<g filter="url(#bgblur)" opacity="0.45"><ellipse cx="{ch.cx}" cy="{GROUND+18}" rx="{110+ch.shdx}" ry="26" fill="#000"/></g>')
        draw_char2(ch, P)
        tag(ch.name, ch.cx, 205, ch.col)
        text(caps[ch.key], 26, ch.cx, 1420, "#c9cbd6", 600)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{"".join(defs)}</defs>' + "".join(out) + "</svg>")
    open("/home/claude/cast.svg", "w").write(svg)
    subprocess.run(["rsvg-convert", "-w", "2700", "/home/claude/cast.svg", "-o", "/home/claude/cast.png"], check=True)
