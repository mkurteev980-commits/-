#!/usr/bin/env python3
# Detailed, "lived-in" 1080x1920 backgrounds for «Последняя электричка» (v2).
import math, random, sys, subprocess
sys.path.insert(0, "/home/claude")
import prims
from prims import E, defs, out, nid, line, dot, circle, INK, tube

VW, VH = 1080, 1920
text = prims.text


# ------------------------------------------------------------------ helpers
def poly(pts, fill, lw=5, op=1):
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    E(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round" opacity="{op}"/>' if lw else
      f'<path d="{d}" fill="{fill}" opacity="{op}"/>')


def fpoly(pts, fill, op=1):
    poly(pts, fill, 0, op)


def rect(x, y, w, h, fill, lw=5, rx=0, op=1):
    st = f'stroke="{INK}" stroke-width="{lw}"' if lw else ""
    E(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" {st} opacity="{op}"/>')


def lin(stops, x1=0, y1=0, x2=0, y2=1, units="objectBoundingBox"):
    gid = nid("g")
    st = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    defs.append(f'<linearGradient id="{gid}" gradientUnits="{units}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient>')
    return f"url(#{gid})"


def glow(x, y, rx, ry, col, op):
    gid = nid("r")
    defs.append(f'<radialGradient id="{gid}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
                f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
    E(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="url(#{gid})"/>')


def prims_mix(a, b, t):
    a = [int(a[i:i+2], 16) for i in (1, 3, 5)]
    b = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x+(y-x)*t):02x}" for x, y in zip(a, b))


def text_w(s_, size, weight=600):
    f = prims.FONTS[weight]; gs = f.getGlyphSet(); cm = f.getBestCmap()
    return sum(gs[cm.get(ord(c), ".notdef")].width for c in s_) * size / f["head"].unitsPerEm


def common_defs():
    defs.append('<filter id="noise" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/>'
                '<feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.55"/></feComponentTransfer></filter>')
    defs.append('<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>')
    defs.append('<filter id="blur2" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2"/></filter>')
    defs.append('<filter id="blur4" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4"/></filter>')
    defs.append('<filter id="blur10" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>')
    defs.append('<pattern id="fab" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M 11 0 L 22 11 L 11 22 L 0 11 Z" fill="none" stroke="#000" stroke-opacity="0.18" stroke-width="2"/><circle cx="11" cy="11" r="1.8" fill="#000" fill-opacity="0.25"/></pattern>')
    defs.append('<pattern id="stip" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="2" cy="3" r="1" fill="#000" fill-opacity="0.10"/><circle cx="7" cy="7" r="0.8" fill="#fff" fill-opacity="0.08"/></pattern>')
    defs.append('<pattern id="lino" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="30" height="30" fill="#000" fill-opacity="0.07"/><rect x="30" y="30" width="30" height="30" fill="#000" fill-opacity="0.07"/></pattern>')
    defs.append('<filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>')
    defs.append('<radialGradient id="vig2" cx="50%" cy="48%" r="72%"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
                '<stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>')


def finish(night_tint=0.1):
    E(f'<rect x="0" y="0" width="{VW}" height="{VH}" fill="#0a1022" opacity="{night_tint}"/>')
    E(f'<rect x="0" y="0" width="{VW}" height="{VH}" fill="{lin([(0, "#2a4a8a", 0.10), (0.6, "#000000", 0), (1, "#8a5a2a", 0.10)])}"/>')
    E(f'<rect x="0" y="0" width="{VW}" height="{VH}" filter="url(#noise)" opacity="0.10"/>')
    E(f'<rect x="0" y="0" width="{VW}" height="{VH}" fill="url(#vig2)"/>')


def pine(x, y, h, col="#1d2a2a", snow=True, lw=4, sn="#e6edf5"):
    w = h * 0.42
    for i in range(4):
        t = i / 4
        yy = y - h * t * 0.85
        ww = w * (1 - t * 0.72)
        tip = yy - h * 0.36
        poly([(x - ww, yy), (x - ww * 0.5, yy - h * 0.04), (x, tip), (x + ww * 0.5, yy - h * 0.05), (x + ww, yy)], col, lw)
        if snow:
            fpoly([(x - ww * 0.75, yy - h * 0.06), (x - ww * 0.3, yy - h * 0.12), (x, tip + 2), (x + ww * 0.15, yy - h * 0.24), (x - ww * 0.2, yy - h * 0.08)], sn, 0.9)
    if lw:
        rect(x - h * 0.025, y - 2, h * 0.05, h * 0.08, "#3a2a1e", min(lw, 3))


def head_sil(x, y, s, kind, col, tilt):
    """sleeping passenger peeking above a seat back"""
    E(f'<g transform="translate({x:.1f},{y:.1f}) rotate({tilt}) scale({s:.3f})">')
    poly([(-34, 40), (-36, -20), (-24, -46), (24, -46), (36, -20), (34, 40)], "#c9a184", 5)
    if kind == "ushanka":
        poly([(-44, -10), (-40, -70), (40, -70), (44, -10), (44, 30), (30, 30), (30, -20), (-30, -20), (-30, 30), (-44, 30)], col, 5)
    elif kind == "hood":
        poly([(-50, 50), (-52, -40), (0, -80), (52, -40), (50, 50), (30, 50), (30, -26), (-30, -26), (-30, 50)], col, 5)
    elif kind == "scarf":
        poly([(-40, -20), (-36, -64), (36, -64), (40, -20), (0, -34)], col, 5)
        circle(0, -74, 12, col, 4)
    else:  # hair bun
        poly([(-38, -6), (-38, -56), (38, -56), (38, -6), (0, -30)], col, 5)
        circle(0, -66, 16, col, 4)
    E("</g>")


# ============================================================ 1. ВАГОН
VPX, VPY = 540, 830


def P(X, Y, d):
    f = 1 / (1 + d)
    return (VPX + X * f, VPY + Y * f)


def wagon(t=0.0, flicker=False):
    common_defs()
    D = 4.0
    XW, YF, YC = 600, 1090, -860
    E(f'<rect x="0" y="0" width="{VW}" height="{VH}" fill="#1e1d1a"/>')
    # ceiling (curved look via bands)
    poly([P(-XW, YC, 0), P(XW, YC, 0), P(XW, YC, D), P(-XW, YC, D)], lin([(0, "#e8e4cf", 1), (1, "#a9a68f", 1)]), 0)
    for X in (-420, -230, 230, 420):
        a, b = P(X, YC, 0), P(X, YC, D)
        line(f"M {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f}", "#b7b39c", 4)
    # vent strip
    fpoly([P(-26, YC, 0), P(26, YC, 0), P(26, YC, D), P(-26, YC, D)], "#9b9884")
    for k in range(24):
        d = k * D / 24
        a, b = P(-26, YC, d), P(26, YC, d)
        line(f"M {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f}", "#7e7b69", 2)
    # floor
    poly([P(-XW, YF, 0), P(XW, YF, 0), P(XW, YF, D), P(-XW, YF, D)], lin([(0, "#3f3731", 1), (1, "#6b5e52", 1)]), 0)
    for X in range(-600, 601, 100):
        a, b = P(X, YF, 0), P(X, YF, D)
        line(f"M {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f}", "#5a4f45", 2, 0.6)
    fpoly([P(-80, YF, 0), P(80, YF, 0), P(80, YF, D), P(-80, YF, D)], "#7a6c5f", 0.7)
    # walls with light falloff
    poly([P(-XW, YC, 0), P(-XW, YC, D), P(-XW, YF, D), P(-XW, YF, 0)], lin([(0, "#cfcab0", 1), (0.55, "#b2ae94", 1), (1, "#7f7c68", 1)], 0, 0, 1, 0), 0)
    poly([P(XW, YC, 0), P(XW, YC, D), P(XW, YF, D), P(XW, YF, 0)], lin([(0, "#a9a58c", 1), (0.55, "#959179", 1), (1, "#6b6856", 1)], 1, 0, 0, 0), 0)
    E(f'<path d="M {P(-XW,YF,0)[0]:.1f} {P(-XW,YF,0)[1]:.1f} L {P(XW,YF,0)[0]:.1f} {P(XW,YF,0)[1]:.1f} L {P(XW,YF,D)[0]:.1f} {P(XW,YF,D)[1]:.1f} L {P(-XW,YF,D)[0]:.1f} {P(-XW,YF,D)[1]:.1f} Z" fill="url(#lino)"/>')
    E(f'<rect x="0" y="0" width="{VW}" height="{VH}" fill="url(#stip)"/>')
    # lower wall panelling (dark painted dado with vertical seams)
    for X, col in ((-XW, "#6f7360"), (XW, "#5d604f")):
        fpoly([P(X, 0, 0), P(X, 0, D), P(X, YF, D), P(X, YF, 0)], col)
        for k in range(17):
            q0, q1 = P(X, 0, k * 0.25), P(X, YF, k * 0.25)
            line(f"M {q0[0]:.1f} {q0[1]:.1f} L {q1[0]:.1f} {q1[1]:.1f}", "#4c4f41", 2)
        q0, q1 = P(X, 0, 0), P(X, 0, D)
        line(f"M {q0[0]:.1f} {q0[1]:.1f} L {q1[0]:.1f} {q1[1]:.1f}", "#c9c4a6", 5)
    # wall-floor dirt strips
    for X in (-XW, XW):
        fpoly([P(X, YF - 60, 0), P(X, YF - 60, D), P(X, YF, D), P(X, YF, 0)], "#4a4a3e", 0.8)
    # end wall + gangway door with the next car visible
    a, b = P(-XW, YC, D), P(XW, YF, D)
    rect(a[0], a[1], b[0] - a[0], b[1] - a[1], "#b3b29b", 4)
    da, db = P(-160, -420, D), P(160, YF, D)
    rect(da[0], da[1], db[0] - da[0], db[1] - da[1], "#6f7d6a", 4)
    wa, wb = P(-115, -370, D), P(115, 40, D)
    rect(wa[0], wa[1], wb[0] - wa[0], wb[1] - wa[1], "#f0d88c", 3)
    for k in range(3):  # next car's seats through the glass
        rect(wa[0] + 4 + k * 3, wa[1] + (wb[1] - wa[1]) * (0.55 + k * 0.1), (wb[0] - wa[0]) * (0.36 - k * 0.06), 10 - k * 2, "#8b3b2c", 0)
        rect(wb[0] - 4 - k * 3 - (wb[0] - wa[0]) * (0.36 - k * 0.06), wa[1] + (wb[1] - wa[1]) * (0.55 + k * 0.1), (wb[0] - wa[0]) * (0.36 - k * 0.06), 10 - k * 2, "#8b3b2c", 0)
    # dark figure standing in the next car (контролёр, far away)
    fx, fy = (wa[0] + wb[0]) / 2 + 8, wb[1]
    fpoly([(fx - 7, fy), (fx - 8, fy - 26), (fx - 5, fy - 34), (fx + 5, fy - 34), (fx + 8, fy - 26), (fx + 7, fy)], "#26365e")
    circle(fx, fy - 40, 5.5, "#26365e", 0)
    rect(wa[0], wa[1], wb[0] - wa[0], wb[1] - wa[1], "none", 3)
    sa, sb = P(-120, -560, D), P(120, -460, D)
    rect(sa[0], sa[1], sb[0] - sa[0], sb[1] - sa[1], "#2e9e4a", 3, 3)
    text("ВЫХОД", 16, (sa[0] + sb[0]) / 2, sb[1] - 6, "#fff", 800)
    glow((sa[0] + sb[0]) / 2, (sa[1] + sb[1]) / 2, 50, 26, "#5de07a", 0.35)
    ma, mb = P(-440, -760, D), P(440, -600, D)
    rect(ma[0], ma[1], mb[0] - ma[0], mb[1] - ma[1], "#f1ede0", 3)
    yy = (ma[1] + mb[1]) / 2 + 4
    line(f"M {ma[0]+8:.1f} {yy:.1f} L {mb[0]-8:.1f} {yy:.1f}", "#c8323a", 3)
    for i in range(10):
        x = ma[0] + 10 + i * (mb[0] - ma[0] - 20) / 9
        dot(x, yy, 3, "#c8323a")
    dot(ma[0] + 10 + 7.5 * (mb[0] - ma[0] - 20) / 9, yy + 10, 3.5, INK)  # an extra stop nobody printed
    rnd = random.Random(4)
    # side windows, racks, heaters, ads
    for side, X in ((-1, -XW), (1, XW)):
        for i in range(4):
            d0, d1 = i + 0.15, i + 0.85
            fr = [P(X, -500, d0), P(X, -500, d1), P(X, -40, d1), P(X, -40, d0)]
            poly(fr, "#d9d6c4", 4)
            wp = [P(X, -470, d0 + 0.05), P(X, -470, d1 - 0.05), P(X, -70, d1 - 0.05), P(X, -70, d0 + 0.05)]
            dd = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in wp) + " Z"
            cid = nid("wn")
            defs.append(f'<clipPath id="{cid}"><path d="{dd}"/></clipPath>')
            E(f'<path d="{dd}" fill="{lin([(0, "#0b1124", 1), (1, "#1a2436", 1)])}"/>')
            E(f'<g clip-path="url(#{cid})">')
            x0, x1 = min(p[0] for p in wp), max(p[0] for p in wp)
            yb, ytop = max(p[1] for p in wp), min(p[1] for p in wp)
            hh = yb - ytop
            off = (t * 700 * (1 if side > 0 else -1)) % 300
            for k in range(-2, 9):
                px = x0 + ((k * 70 + off) % (x1 - x0 + 200)) - 100
                pine(px, yb, hh * (0.55 + 0.25 * ((k * 7) % 3) / 2), "#121d24", True, 0, "#6d7a8a")
            # reflection of the lamp + frost in the corners
            glow((x0 + x1) / 2, ytop + hh * 0.25, (x1 - x0) * 0.35, hh * 0.12, "#fff2c0", 0.35)
            for cx_, cy_ in ((x0, ytop), (x1, ytop), (x0, yb), (x1, yb)):
                glow(cx_, cy_, (x1 - x0) * 0.4, hh * 0.25, "#dfe9f5", 0.55)
            E("</g>")
            E(f'<path d="{dd}" fill="none" stroke="{INK}" stroke-width="4"/>')
            ta, tb = P(X, -340, d0 + 0.05), P(X, -340, d1 - 0.05)
            line(f"M {ta[0]:.1f} {ta[1]:.1f} L {tb[0]:.1f} {tb[1]:.1f}", "#d9d6c4", max(3, 10 / (1 + i)))
            line(f"M {ta[0]:.1f} {ta[1]:.1f} L {tb[0]:.1f} {tb[1]:.1f}", INK, 2)
            # luggage rack with bags
            r0, r1 = P(X, -580, i), P(X, -580, i + 1)
            r2, r3 = P(X - side * 150, -580, i + 1), P(X - side * 150, -580, i)
            fpoly([r0, r1, r2, r3], "#8c8e86", 0.75)
            for k in range(6):
                q0, q1 = P(X, -580, i + k / 6), P(X - side * 150, -580, i + k / 6)
                line(f"M {q0[0]:.1f} {q0[1]:.1f} L {q1[0]:.1f} {q1[1]:.1f}", "#5f615a", 1.5)
            line(f"M {r3[0]:.1f} {r3[1]:.1f} L {r2[0]:.1f} {r2[1]:.1f}", "#c9ccd1", max(2, 6 / (1 + i)))
            for _ in range(rnd.choice([1, 2])):
                bd = i + 0.15 + rnd.random() * 0.6
                f = 1 / (1 + bd)
                bx, by = P(X - side * 75, -580, bd)
                kind = rnd.choice(["bag", "bag", "box", "sack"])
                col = rnd.choice(["#6b3a2a", "#2f5fae", "#4a6b3a", "#8a6a3a", "#5a4a6a", "#a3824e"])
                if kind == "box":
                    rect(bx - 60 * f, by - 80 * f, 120 * f, 80 * f, "#b08a5a", max(1.5, 5 * f))
                    line(f"M {bx-60*f:.1f} {by-40*f:.1f} L {bx+60*f:.1f} {by-40*f:.1f}", "#7a5a32", max(1, 4 * f))
                elif kind == "sack":
                    E(f'<ellipse cx="{bx:.1f}" cy="{by-40*f:.1f}" rx="{70*f:.1f}" ry="{42*f:.1f}" fill="#d9cfb2" stroke="{INK}" stroke-width="{max(1.5,5*f):.1f}"/>')
                else:
                    rect(bx - 75 * f, by - 85 * f, 150 * f, 85 * f, col, max(1.5, 5 * f), 8 * f)
                    line(f"M {bx-30*f:.1f} {by-85*f:.1f} Q {bx:.1f} {by-120*f:.1f} {bx+30*f:.1f} {by-85*f:.1f}", INK, max(1.5, 5 * f))
            # ads / stickers between windows
            sx, sy = P(X, -260, i + 0.95)
            f = 1 / (1 + i + 0.95)
            kind = (i + (side > 0)) % 3
            if kind == 0:
                rect(sx - 26 * f, sy - 40 * f, 52 * f, 80 * f, "#f2c94c", max(1.5, 3 * f))
                text("НЕ", max(6, 14 * f), sx, sy - 8 * f, INK, 800)
                text("КУРИТЬ", max(5, 10 * f), sx, sy + 10 * f, INK, 800)
            elif kind == 1:
                rect(sx - 28 * f, sy - 44 * f, 56 * f, 88 * f, "#f6f2e8", max(1.5, 3 * f))
                text("ПРОПАЛ", max(5, 11 * f), sx, sy - 26 * f, "#c8323a", 800)
                rect(sx - 14 * f, sy - 20 * f, 28 * f, 30 * f, "#9aa0a8", 0)
            else:
                rect(sx - 26 * f, sy - 36 * f, 52 * f, 72 * f, "#cfe3f0", max(1.5, 3 * f))
                text("ОКНА", max(5, 12 * f), sx, sy - 12 * f, "#2f63b8", 800)
                text("ПВХ", max(5, 12 * f), sx, sy + 6 * f, "#2f63b8", 800)
    # handrails along the ceiling
    for X in (-330, 330):
        a, b = P(X, -700, 0), P(X, -700, D)
        line(f"M {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f}", INK, 10)
        line(f"M {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f}", "#d3d6db", 5)
        for k in range(5):
            q0, q1 = P(X, YC, k), P(X, -700, k)
            line(f"M {q0[0]:.1f} {q0[1]:.1f} L {q1[0]:.1f} {q1[1]:.1f}", "#9aa0a8", 3)
    # ceiling lamps with glow
    for i in range(5):
        d = i + 0.45
        if d > D:
            continue
        on = 1.0
        if flicker and i == 2 and int(t * 12) % 5 == 0:
            on = 0.2
        for X0 in (-200, 120):
            a, b, c, e = P(X0, YC + 2, d - 0.2), P(X0 + 80, YC + 2, d - 0.2), P(X0 + 80, YC + 2, d + 0.2), P(X0, YC + 2, d + 0.2)
            poly([a, b, c, e], "#fff8dc" if on > 0.5 else "#8a8778", 3)
        cxy = P(0, YC + 120, d)
        glow(cxy[0], cxy[1], 420 / (1 + d), 260 / (1 + d), "#fff1c0", 0.28 * on)
    # benches far to near, with sleeping passengers
    # bays, far to near: bench facing us (with staring passengers) + bench facing away
    riders = {
        (0, -1): [dict(coat="#3f4a3a", hat="ushanka", hatcol="#5a4a3a", item="paper", moustache="#5a4a3a", wrinkles=True)],
        (0, 1): [dict(coat="#7a2f3a", hat="kerchief", hatcol="#4a5fa0", item="basket", wrinkles=True, skin="#e2b897", glasses=True)],
        (1, -1): [dict(coat="#8a3a4f", hat="hair", hatcol="#2b1e19", item="flowers", lips=True, skin="#f0cdb4"),
                  dict(coat="#4a4a52", hat="cap", hatcol="#3a3d44", item="bag", itemcol="#2b2d33", beard="#5a4a3a")],
        (1, 1): [dict(coat="#5a5f66", hat="knit", hatcol="#c8323a", scarf="#e2b33d", item="bag", itemcol="#2f63b8", skin="#efc8a6")],
        (2, -1): [dict(coat="#2f3a52", hat="papakha", hatcol="#6b5a4a", item=None, glasses=True, moustache="#8a8a8a", wrinkles=True)],
        (2, 1): [dict(coat="#8a6a3a", hat="hair", hatcol="#c9a04a", lips=True, item="bag", itemcol="#8a3a4f")],
        (3, 1): [dict(coat="#3a3d44", hat="cap", hatcol="#2a2d36", item=None)],
        (3, -1): [dict(coat="#4a6b3a", hat="ushanka", hatcol="#3a3d44", item=None)],
    }
    backs = {(0, 1): ("hood", "#6b3a2a"), (1, -1): ("ushanka", "#5a4a3a"), (2, 1): ("bun", "#2b1e19")}
    for i in reversed(range(4)):
        for side in (-1, 1):
            bench_front(side, i + 0.8, riders.get((i, side), []), rnd)
        for side in (-1, 1):
            if (i, side) in backs:
                k, col = backs[(i, side)]
                d = i + 0.3
                hx, hy = P(side * 360, 170, d + 0.12)
                back_head(hx, hy, 1 / (1 + d), k, col, side * -10)
            bench(side, i + 0.3)
    # dust in the lamp light
    for _ in range(70):
        x, y = rnd.uniform(200, 880), rnd.uniform(150, 1300)
        dot(x, (y + t * 12) % 1400, rnd.choice([1.2, 1.8, 2.4]), "#fff6d6", rnd.uniform(0.15, 0.45))
    # lamp reflections on the floor
    for i in range(4):
        d = i + 0.45
        a = P(-60, YF, d)
        E(f'<ellipse cx="{a[0]+60/(1+d):.1f}" cy="{a[1]:.1f}" rx="{90/(1+d):.1f}" ry="{14/(1+d):.1f}" fill="#fff1c0" opacity="0.18"/>')
    # floor details: wet footprints, puddle, husks, ticket, bottle
    for k in range(9):
        d = 0.25 + k * 0.38
        f = 1 / (1 + d)
        for s in (-1, 1):
            px, py = P(s * 26 + (k % 2) * 18 - 9, YF, d + s * 0.05)
            E(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{16*f:.1f}" ry="{7*f:.1f}" fill="#2d2621" opacity="0.6"/>')
    px, py = P(60, YF, 0.25)
    E(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="140" ry="34" fill="#4f5a66" opacity="0.6"/>')
    glow(px - 20, py - 4, 80, 12, "#fff1c0", 0.45)
    for _ in range(40):
        d = rnd.uniform(0.1, 2.5)
        x, y = P(rnd.uniform(-500, 500), YF, d)
        E(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{5/(1+d):.1f}" ry="{2.4/(1+d):.1f}" fill="#1a1714" transform="rotate({rnd.uniform(0,180):.0f} {x:.1f} {y:.1f})"/>')
    tx_, ty_ = P(-120, YF, 0.3)
    E(f'<g transform="translate({tx_:.1f},{ty_:.1f}) rotate(14)">')
    rect(-34, -14, 68, 28, "#e8e0c8", 3, 3)
    line("M -24 -4 L 20 -4 M -24 5 L 6 5", "#8a8579", 2.5)
    dot(22, 4, 5, "#c8323a")
    E("</g>")
    bx, by = P(180, YF, 0.7)
    E(f'<g transform="translate({bx:.1f},{by-16:.1f}) rotate(72)">')
    poly([(-13, -42), (13, -42), (15, 32), (-15, 32)], "#3f7a4a", 4)
    poly([(-6, -60), (6, -60), (6, -42), (-6, -42)], "#2f5f38", 3)
    rect(-12, -14, 24, 26, "#e8e0c8", 0)
    E("</g>")
    # newspaper on the near seat
    nx, ny = P(-340, 590, 0.35)
    E(f'<g transform="translate({nx:.1f},{ny:.1f}) rotate(-8)">')
    poly([(-64, -14), (64, -18), (66, 24), (-62, 28)], "#ece6d3", 4)
    text("ПРАВДА", 13, -12, -22, INK, 800)
    for k in range(4):
        line(f"M -52 {-4+k*8} L 48 {-8+k*8}", "#8a8579", 2.5)
    E("</g>")
    # depth haze towards the far end + lamp bloom
    E(f'<g filter="url(#blur10)">')
    glow(VPX, VPY - 40, 260, 200, "#d9d2b0", 0.35)
    for i in range(5):
        d = i + 0.45
        for X0 in (-200, 120):
            a_ = P(X0 + 40, YC + 2, d)
            E(f'<ellipse cx="{a_[0]:.1f}" cy="{a_[1]:.1f}" rx="{70/(1+d):.1f}" ry="{30/(1+d):.1f}" fill="#fff8dc" opacity="0.8"/>')
    E("</g>")
    finish(0.08)


def bench(side, d):
    SEAT, SEAT2, WOOD = "#8b3b2c", "#6a2a20", "#7a5338"
    X0, X1 = 130 * side, 595 * side
    f = 1 / (1 + d)
    a, b = P(X0, 200, d), P(X1, 200, d)
    c = P(X1, 660, d)
    xs = sorted([a[0], b[0]])
    w, h = xs[1] - xs[0], c[1] - a[1]
    lw = max(2, 6 * f)
    # seat cushion seen at the aisle edge (gives depth)
    s0, s1 = P(X0, 560, d - 0.35), P(X0, 560, d)
    s2, s3 = P(X0, 620, d), P(X0, 620, d - 0.35)
    poly([s0, s1, s2, s3], SEAT2, lw)
    # backrest
    E(f'<rect x="{xs[0]:.1f}" y="{a[1]:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{16*f:.1f}" fill="{lin([(0, "#9c4534", 1), (1, "#6e2c21", 1)])}" stroke="{INK}" stroke-width="{lw:.1f}"/>')
    E(f'<rect x="{xs[0]:.1f}" y="{a[1]:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{16*f:.1f}" fill="url(#fab)" transform="translate({xs[0]:.1f},{a[1]:.1f}) scale({f:.3f}) translate({-xs[0]:.1f},{-a[1]:.1f})" opacity="0.9"/>' if False else
      f'<g transform="translate({xs[0]:.1f},{a[1]:.1f}) scale({f:.3f})"><rect x="0" y="0" width="{w/f:.1f}" height="{h/f:.1f}" rx="16" fill="url(#fab)"/></g>')
    E(f'<rect x="{xs[0]:.1f}" y="{a[1]:.1f}" width="{w:.1f}" height="{h*0.18:.1f}" rx="{14*f:.1f}" fill="#ffffff" opacity="0.08"/>')
    for k in (0.25, 0.5, 0.75):
        xx = xs[0] + w * k
        line(f"M {xx:.1f} {a[1]+10*f:.1f} L {xx:.1f} {c[1]-10*f:.1f}", SEAT2, max(1.5, 4 * f))
    # scuffs + scratched initials
    line(f"M {xs[0]+w*0.3:.1f} {a[1]+h*0.4:.1f} l {20*f:.1f} {-6*f:.1f} M {xs[0]+w*0.62:.1f} {a[1]+h*0.6:.1f} l {28*f:.1f} {4*f:.1f}", "#c26a55", max(1, 3 * f))
    # wooden top rail + handle
    E(f'<rect x="{xs[0]-4*f:.1f}" y="{a[1]-14*f:.1f}" width="{w+8*f:.1f}" height="{22*f:.1f}" rx="{8*f:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="{lw:.1f}"/>')
    hx = P(X0 + 50 * side, 200, d)[0]
    line(f"M {hx:.1f} {a[1]-12*f:.1f} Q {hx:.1f} {a[1]-52*f:.1f} {hx+side*46*f:.1f} {a[1]-52*f:.1f} L {hx+side*96*f:.1f} {a[1]-52*f:.1f} Q {hx+side*120*f:.1f} {a[1]-52*f:.1f} {hx+side*120*f:.1f} {a[1]-12*f:.1f}", INK, max(3, 12 * f))
    line(f"M {hx:.1f} {a[1]-12*f:.1f} Q {hx:.1f} {a[1]-52*f:.1f} {hx+side*46*f:.1f} {a[1]-52*f:.1f} L {hx+side*96*f:.1f} {a[1]-52*f:.1f} Q {hx+side*120*f:.1f} {a[1]-52*f:.1f} {hx+side*120*f:.1f} {a[1]-12*f:.1f}", "#d3d6db", max(1.5, 6 * f))
    # frame + legs + heater box under the seat
    E(f'<rect x="{xs[0]:.1f}" y="{c[1]:.1f}" width="{w:.1f}" height="{26*f:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="{lw:.1f}"/>')
    hb0 = P(X1 - side * 40, 760, d)
    hb1 = P(X1 - side * 300, 1000, d)
    hx0, hx1 = sorted([hb0[0], hb1[0]])
    E(f'<rect x="{hx0:.1f}" y="{hb0[1]:.1f}" width="{hx1-hx0:.1f}" height="{hb1[1]-hb0[1]:.1f}" fill="#4a4c50" stroke="{INK}" stroke-width="{lw:.1f}"/>')
    for k in range(6):
        yy = hb0[1] + (hb1[1] - hb0[1]) * (k + 0.5) / 6
        line(f"M {hx0+4:.1f} {yy:.1f} L {hx1-4:.1f} {yy:.1f}", "#2a2c30", max(1, 3 * f))
    lg0, lg1 = P(X0 + 30 * side, 686, d), P(X0 + 30 * side, 1090, d)
    line(f"M {lg0[0]:.1f} {lg0[1]:.1f} L {lg1[0]:.1f} {lg1[1]:.1f}", INK, max(3, 14 * f))
    line(f"M {lg0[0]:.1f} {lg0[1]:.1f} L {lg1[0]:.1f} {lg1[1]:.1f}", "#7c8087", max(1.5, 8 * f))
    # shadow under the bench
    sh0, sh1 = P(X0, 1090, d), P(X1, 1090, d)
    E(f'<ellipse cx="{(sh0[0]+sh1[0])/2:.1f}" cy="{sh0[1]:.1f}" rx="{abs(sh1[0]-sh0[0])*0.55:.1f}" ry="{18*f:.1f}" fill="#000" opacity="0.35"/>')


def back_head(x, y, s, kind, col, tilt):
    """back of a head above a backrest (we see hair / hat only)"""
    E(f'<g transform="translate({x:.1f},{y:.1f}) rotate({tilt}) scale({s:.3f})">')
    poly([(-60, 70), (-56, 30), (56, 30), (60, 70)], "#3a3d44", 5)
    if kind == "hood":
        poly([(-50, 40), (-52, -40), (0, -78), (52, -40), (50, 40)], col, 5)
        line("M 0 -70 L 0 30", INK, 3)
    elif kind == "ushanka":
        poly([(-42, 30), (-40, -10), (40, -10), (42, 30)], "#c9a184", 5)
        poly([(-46, -4), (-42, -64), (42, -64), (46, -4)], col, 5)
        poly([(-46, -4), (46, -4), (46, 14), (-46, 14)], col, 5)
    else:
        poly([(-40, 32), (-42, -30), (-24, -52), (24, -52), (42, -30), (40, 32)], col, 5)
        circle(0, -60, 18, col, 4)
    E("</g>")


def rider(x, y, s, R, gaze):
    """seated passenger facing us: coat, arms on the lap, a thing in the hands, staring face"""
    skin = R.get("skin", "#d8b392")
    sk2 = prims_mix(skin, "#5a3a2a", 0.25)
    coat = R["coat"]
    c2 = prims_mix(coat, "#000000", 0.25)
    E(f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">')
    # torso + lapels + buttons
    poly([(-84, 150), (-78, 44), (-48, 24), (48, 24), (78, 44), (84, 150)], coat, 5)
    fpoly([(12, 24), (48, 24), (78, 44), (84, 150), (18, 150)], "#000", 0.16)
    poly([(-26, 24), (0, 70), (26, 24)], R.get("shirt", "#e9e4d8"), 4)
    poly([(-26, 24), (-40, 32), (-6, 92), (0, 70)], c2, 4)
    poly([(26, 24), (40, 32), (6, 92), (0, 70)], c2, 4)
    for yy in (96, 124):
        circle(0, yy, 4, "#1d1b22", 0)
    if R.get("scarf"):
        poly([(-30, 18), (30, 18), (34, 38), (-34, 38)], R["scarf"], 4)
        poly([(8, 34), (26, 34), (30, 96), (12, 98)], R["scarf"], 4)
        for k in range(3):
            line(f"M 10 {50+k*14} L 28 {48+k*14}", "#000", 2, 0.25)
    # arms down to the lap
    for sd in (-1, 1):
        tube([(sd * 70, 46), (sd * 82, 118), (sd * 30, 138)], 30, coat, c2)
    # item on the lap
    it = R.get("item")
    if it == "bag":
        poly([(-46, 126), (46, 126), (52, 176), (-52, 176)], R.get("itemcol", "#6b3a2a"), 5)
        E('<path d="M -24 126 Q 0 96 24 126" fill="none" stroke="#1d1b22" stroke-width="5"/>')
    elif it == "basket":
        poly([(-50, 130), (50, 130), (42, 176), (-42, 176)], "#c89a5a", 5)
        for k in (-30, -10, 10, 30):
            line(f"M {k} 132 L {k*0.85:.0f} 174", "#9a7038", 3)
        E('<path d="M -40 130 Q 0 84 40 130" fill="none" stroke="#1d1b22" stroke-width="6"/>')
        circle(-14, 124, 10, "#c8323a", 3); circle(10, 122, 9, "#e2b33d", 3)
    elif it == "paper":
        poly([(-60, 112), (60, 108), (64, 172), (-56, 176)], "#ece6d3", 5)
        for k in range(4):
            line(f"M -46 {124+k*11} L 48 {120+k*11}", "#8a8579", 2.5)
    elif it == "flowers":
        poly([(-20, 160), (20, 160), (44, 70), (-44, 70)], "#e9eef5", 4)
        for fx, fy, fc in ((-20, 66, "#c8323a"), (0, 56, "#e98aa8"), (20, 66, "#c8323a"), (-8, 78, "#f2c94c"), (12, 78, "#e98aa8")):
            circle(fx, fy, 10, fc, 3)
    hk = R.get("hands", (skin, sk2))
    for sd in (-1, 1):
        E(f'<ellipse cx="{sd*24}" cy="140" rx="17" ry="14" fill="{hk[0]}" stroke="#1d1b22" stroke-width="4"/>')
    # neck + head
    poly([(-14, 0), (14, 0), (14, 28), (-14, 28)], skin, 4)
    for sd in (-1, 1):
        E(f'<path d="M {sd*38} -54 Q {sd*56} -56 {sd*54} -40 Q {sd*54} -24 {sd*38} -26 Z" fill="{skin}" stroke="#1d1b22" stroke-width="4"/>')
    head = "M -40 -76 Q -40 -104 -12 -104 L 12 -104 Q 40 -104 40 -76 L 40 -36 C 40 -8 22 8 0 8 C -22 8 -40 -8 -40 -36 Z"
    cid = nid("rh")
    defs.append(f'<clipPath id="{cid}"><path d="{head}"/></clipPath>')
    E(f'<path d="{head}" fill="{skin}"/>')
    E(f'<g clip-path="url(#{cid})"><rect x="-60" y="-20" width="120" height="40" fill="{prims_mix(skin, sk2, 0.45)}"/>'
      f'<path d="M 8 -110 L 60 -110 L 60 20 L 8 20 L 8 -20 L -8 -20 L 2 -54 Z" fill="{sk2}" opacity="0.8"/></g>')
    E(f'<path d="{head}" fill="none" stroke="#1d1b22" stroke-width="5"/>')
    if R.get("wrinkles"):
        line("M -30 -84 L -10 -86 M 10 -86 L 30 -84", prims_mix(skin, "#5a3a2a", 0.4), 2.5)
        line("M -34 -34 Q -30 -26 -26 -30 M 34 -34 Q 30 -26 26 -30", prims_mix(skin, "#5a3a2a", 0.4), 2.5)
    # wide staring eyes
    for ex in (-16, 16):
        E(f'<ellipse cx="{ex}" cy="-54" rx="13" ry="10" fill="#fff" stroke="#1d1b22" stroke-width="4"/>')
        dot(ex + gaze * 3, -54, 3.4, "#1d1b22")
    bc = R.get("brow", "#3a2a20")
    line("M -28 -72 L -6 -70 M 6 -70 L 28 -72", bc, 5)
    if R.get("glasses"):
        E('<circle cx="-16" cy="-54" r="17" fill="none" stroke="#2a2a2f" stroke-width="4"/><circle cx="16" cy="-54" r="17" fill="none" stroke="#2a2a2f" stroke-width="4"/>')
        line("M -1 -56 L 1 -56", "#2a2a2f", 4)
    if R.get("beard"):
        E(f'<path d="M -38 -34 Q -36 10 0 16 Q 36 10 38 -34 Q 20 -18 0 -20 Q -20 -18 -38 -34 Z" fill="{R["beard"]}" stroke="#1d1b22" stroke-width="4"/>')
    if R.get("moustache"):
        E(f'<path d="M -22 -24 Q -10 -34 0 -28 Q 10 -34 22 -24 Q 10 -20 0 -24 Q -10 -20 -22 -24 Z" fill="{R["moustache"]}" stroke="#1d1b22" stroke-width="3"/>')
    mc = "#a8323a" if R.get("lips") else "#1d1b22"
    line("M -9 -14 L 9 -14", mc, 4.5 if R.get("lips") else 4)
    if R.get("lips"):
        E('<ellipse cx="-30" cy="-30" rx="8" ry="5" fill="#e8606a" opacity="0.45"/><ellipse cx="30" cy="-30" rx="8" ry="5" fill="#e8606a" opacity="0.45"/>')
    # headwear
    hat, hc = R.get("hat"), R.get("hatcol", "#5a4a3a")
    if hat == "ushanka":
        poly([(-48, -70), (-44, -128), (44, -128), (48, -70)], hc, 5)
        poly([(-50, -86), (50, -86), (50, -68), (-50, -68)], prims_mix(hc, "#ffffff", 0.2), 5)
        for sd in (-1, 1):
            poly([(sd * 40, -74), (sd * 56, -74), (sd * 54, -22), (sd * 42, -20)], prims_mix(hc, "#ffffff", 0.2), 4)
    elif hat == "knit":
        E(f'<path d="M -46 -66 Q -50 -142 0 -142 Q 50 -142 46 -66 Z" fill="{hc}" stroke="#1d1b22" stroke-width="5"/>')
        poly([(-48, -82), (48, -82), (48, -64), (-48, -64)], prims_mix(hc, "#000000", 0.2), 4)
        circle(0, -148, 14, "#e9e4d8", 4)
    elif hat == "kerchief":
        E(f'<path d="M -52 -10 Q -60 -120 0 -124 Q 60 -120 52 -10 L 40 -10 Q 44 -96 0 -98 Q -44 -96 -40 -10 Z" fill="{hc}" stroke="#1d1b22" stroke-width="5"/>')
        poly([(-10, 4), (10, 4), (16, 30), (-16, 30)], hc, 4)
        for k in range(5):
            dot(-30 + k * 15, -104 + (k % 2) * 8, 3, "#f2e6c9")
    elif hat == "papakha":
        poly([(-48, -72), (-46, -136), (46, -136), (48, -72)], hc, 5)
        for k in range(7):
            line(f"M {-40+k*13} -132 Q {-34+k*13} -104 {-40+k*13} -76", prims_mix(hc, "#ffffff", 0.25), 3)
    elif hat == "cap":
        poly([(-44, -78), (-40, -122), (40, -122), (44, -78)], hc, 5)
        poly([(-46, -84), (46, -84), (58, -72), (-46, -72)], "#141318", 4)
    else:  # hair
        E(f'<path d="M -44 -50 Q -50 -116 0 -116 Q 50 -116 44 -50 Q 40 -86 20 -92 Q 0 -80 -26 -90 Q -40 -80 -44 -50 Z" fill="{hc}" stroke="#1d1b22" stroke-width="5"/>')
    E("</g>")


def bench_front(side, d, riders_, rnd):
    """bench facing the viewer: backrest front, cushion, staring passengers"""
    SEAT, SEAT2, WOOD = "#9c4534", "#6a2a20", "#7a5338"
    X0, X1 = 130 * side, 595 * side
    f = 1 / (1 + d)
    lw = max(2, 6 * f)
    a, c = P(X0, 160, d), P(X1, 560, d)
    xs = sorted([a[0], c[0]])
    w = xs[1] - xs[0]
    E(f'<rect x="{xs[0]:.1f}" y="{a[1]:.1f}" width="{w:.1f}" height="{c[1]-a[1]:.1f}" rx="{14*f:.1f}" fill="{lin([(0, "#a54a38", 1), (1, "#7a3024", 1)])}" stroke="{INK}" stroke-width="{lw:.1f}"/>')
    E(f'<g transform="translate({xs[0]:.1f},{a[1]:.1f}) scale({f:.3f})"><rect x="0" y="0" width="{w/f:.1f}" height="{(c[1]-a[1])/f:.1f}" rx="14" fill="url(#fab)"/></g>')
    for k in range(1, 4):
        xx = xs[0] + w * k / 4
        line(f"M {xx:.1f} {a[1]+12*f:.1f} L {xx:.1f} {c[1]-6*f:.1f}", SEAT2, max(1.5, 4 * f))
    for k in range(4):
        dot(xs[0] + w * (k + 0.5) / 4, a[1] + (c[1] - a[1]) * 0.45, max(1, 4 * f), SEAT2)
    # riders
    for j, R_ in enumerate(riders_):
        rx_ = X0 + side * (130 + j * 200)
        px, py = P(rx_, 60, d)
        rider(px, py, f * 1.15, R_, -side)
    # cushion top surface coming towards us, then its front face
    s0, s1 = P(X0, 560, d), P(X1, 560, d)
    s2, s3 = P(X1, 590, d - 0.3), P(X0, 590, d - 0.3)
    poly([s0, s1, s2, s3], "#b0503d", lw)
    s4, s5 = P(X1, 650, d - 0.3), P(X0, 650, d - 0.3)
    poly([s3, s2, s5, s4], SEAT2, lw)
    # stuff left on the seat
    if rnd.random() < 0.6:
        q = P(X0 + side * 380, 575, d - 0.15)
        ff = 1 / (1 + d - 0.15)
        rect(q[0] - 40 * ff, q[1] - 34 * ff, 80 * ff, 44 * ff, rnd.choice(["#2f63b8", "#4a6b3a", "#5a4a6a"]), max(1.5, 4 * ff), 6 * ff)
    sh0, sh1 = P(X0, 1090, d - 0.3), P(X1, 1090, d - 0.3)
    E(f'<ellipse cx="{(sh0[0]+sh1[0])/2:.1f}" cy="{sh0[1]:.1f}" rx="{abs(sh1[0]-sh0[0])*0.5:.1f}" ry="{16*f:.1f}" fill="#000" opacity="0.35"/>')
    lg0, lg1 = P(X0 + 30 * side, 650, d - 0.3), P(X0 + 30 * side, 1090, d - 0.3)
    line(f"M {lg0[0]:.1f} {lg0[1]:.1f} L {lg1[0]:.1f} {lg1[1]:.1f}", INK, max(3, 14 * f))
    line(f"M {lg0[0]:.1f} {lg0[1]:.1f} L {lg1[0]:.1f} {lg1[1]:.1f}", "#7c8087", max(1.5, 8 * f))


# ============================================================ 2. ТАМБУР
def tambour(t=0.0):
    common_defs()
    E(f'<rect x="0" y="0" width="{VW}" height="{VH}" fill="{lin([(0, "#a4ae98", 1), (0.6, "#8a957f", 1), (1, "#6d7763", 1)])}"/>')
    rnd = random.Random(6)
    for x in range(0, VW, 135):
        line(f"M {x} 120 L {x} 1520", "#7a856f", 5)
        for y in range(160, 1500, 120):
            dot(x + 10, y, 3, "#6a745f")
    E(f'<rect x="0" y="0" width="{VW}" height="{VH}" fill="url(#stip)"/>')
    for x in range(0, VW, 135):  # rust streaks under the rivet rows
        for y in range(160, 1500, 120):
            E(f'<rect x="{x+8}" y="{y+2}" width="4" height="{40+(x+y)%50}" fill="{lin([(0, "#8a5a2a", 0.45), (1, "#8a5a2a", 0)])}"/>')
    for _ in range(30):  # scratches
        x, y = rnd.uniform(0, VW), rnd.uniform(200, 1450)
        line(f"M {x:.0f} {y:.0f} l {rnd.uniform(-40,40):.0f} {rnd.uniform(-8,8):.0f}", "#6d7763", 2, 0.7)
    for _ in range(6):  # torn sticker remnants
        x, y = rnd.uniform(40, 1000), rnd.uniform(1100, 1450)
        poly([(x, y), (x + 40, y - 6), (x + 44, y + 22), (x + 6, y + 28)], "#e8e0c8", 0, 0.6)
    # ceiling + caged lamp
    rect(0, 0, VW, 120, "#cfccb8", 0)
    line("M 0 120 L 1080 120", INK, 5)
    rect(440, 26, 200, 60, "#fff6d6", 5, 10)
    for k in range(5):
        line(f"M {460+k*40} 26 L {460+k*40} 86", "#5a5f66", 4)
    glow(540, 200, 460, 300, "#fff1c0", 0.35)
    # vent grille
    rect(70, 160, 220, 90, "#5d665a", 5, 6)
    for k in range(6):
        line(f"M 84 {172+k*13} L 276 {172+k*13}", "#3b4239", 4)
    # floor: ribbed rubber, wet snow, butts
    rect(0, 1520, VW, 400, "#33302c", 0)
    for x in range(-60, VW + 60, 34):
        line(f"M {x} 1520 L {x-70} 1920", "#2a2724", 7)
    line("M 0 1520 L 1080 1520", INK, 6)
    for k in range(5):
        E(f'<ellipse cx="{300+k*120+rnd.uniform(-20,20):.0f}" cy="{1620+rnd.uniform(0,200):.0f}" rx="{rnd.uniform(40,90):.0f}" ry="{rnd.uniform(14,26):.0f}" fill="#5f6a74" opacity="0.55"/>')
    glow(560, 1700, 220, 40, "#fff1c0", 0.18)
    for _ in range(7):
        x, y = rnd.uniform(80, 1000), rnd.uniform(1560, 1880)
        E(f'<g transform="translate({x:.0f},{y:.0f}) rotate({rnd.uniform(0,180):.0f})"><rect x="-14" y="-4" width="28" height="8" fill="#efe6d6" stroke="#1d1b22" stroke-width="2"/><rect x="6" y="-4" width="8" height="8" fill="#d0884a"/></g>')
    for _ in range(14):
        dot(rnd.uniform(60, 1020), rnd.uniform(1540, 1900), rnd.choice([4, 6, 8]), "#e6edf5", 0.7)
    # outer doors
    for dx in (0, 1):
        x0 = 250 + dx * 300
        poly([(x0, 330), (x0 + 290, 330), (x0 + 290, 1520), (x0, 1520)], lin([(0, "#7d8b77", 1), (1, "#5c6957", 1)]), 6)
        E(f'<rect x="{x0}" y="330" width="290" height="1190" fill="url(#stip)"/>')
        rect(x0 + 16, 350, 258, 1150, "none", 4, 10)                 # inner panel edge
        E(f'<rect x="{x0+18}" y="352" width="254" height="20" fill="#ffffff" opacity="0.10"/>')
        rect(x0 + 16, 1380, 258, 120, "#55604f", 4, 6)                # kick plate
        for k in range(5):
            line(f"M {x0+26} {1394+k*22} L {x0+264} {1394+k*22}", "#46503f", 3)
        E(f'<rect x="{x0+16}" y="1440" width="258" height="60" fill="{lin([(0, "#2a2418", 0), (1, "#2a2418", 0.5)])}"/>')
        for k in range(6):                                            # scuffs
            line(f"M {x0+40+k*36} {1300+(k*37)%60} l {14+(k%3)*6} {-4+(k%2)*8}", "#46503f", 2.5)
        tube([(x0 + (284 if dx == 0 else 6), 340), (x0 + (284 if dx == 0 else 6), 1510)], 10, "#1a1c1e")  # rubber seal
        rect(x0 + 200, 980, 60, 44, "#f6f2e8", 3, 4)
        text(str(dx + 1), 30, x0 + 230, 1013, INK, 800)
        cid = nid("tw")
        defs.append(f'<clipPath id="{cid}"><rect x="{x0+40}" y="420" width="210" height="520" rx="18"/></clipPath>')
        E(f'<rect x="{x0+40}" y="420" width="210" height="520" rx="18" fill="{lin([(0, "#05080f", 1), (1, "#17202e", 1)])}"/>')
        E(f'<g clip-path="url(#{cid})">')
        E(f'<circle cx="{x0+190}" cy="500" r="30" fill="#eef1d8"/>')
        glow(x0 + 190, 500, 90, 90, "#eef1d8", 0.3)
        off = (t * 700) % 400
        for k in range(-1, 7):
            pine(x0 + 40 + ((k * 80 - off) % 480) - 80, 960, 240 + (k % 3) * 70, "#0f1a20", True, 0, "#56657a")
        fpoly([(x0 + 40, 420), (x0 + 130, 420), (x0 + 40, 640)], "#ffffff", 0.08)
        for cx_, cy_ in ((x0 + 40, 420), (x0 + 250, 420), (x0 + 40, 940), (x0 + 250, 940)):
            glow(cx_, cy_, 110, 110, "#e4edf7", 0.7)
        snow_ = random.Random(dx)
        for _ in range(16):
            dot(x0 + 40 + snow_.uniform(0, 210), 420 + (snow_.uniform(0, 520) + t * 300) % 520, 3, "#fff", 0.6)
        E("</g>")
        E(f'<rect x="{x0+40}" y="420" width="210" height="520" rx="18" fill="none" stroke="{INK}" stroke-width="6"/>')
        E(f'<rect x="{x0+30}" y="410" width="230" height="540" rx="24" fill="none" stroke="#2a2c30" stroke-width="8" opacity="0.6"/>')
        rect(x0 + 26, 975, 166, 54, "#f2c94c", 4, 6)
        text("НЕ ПРИСЛОНЯТЬСЯ", 12.5, x0 + 109, 1007, INK, 800)
        rect(x0 + 120, 1150, 50, 120, lin([(0, "#c9ccd1", 1), (1, "#7c8087", 1)], 0, 0, 1, 0), 4, 8)  # handle
        if dx == 1:
            rect(x0 + 40, 1050, 210, 64, "#f6f2e8", 4, 6)
            text("АВАРИЙНОЕ ОТКРЫТИЕ", 15, x0 + 145, 1074, "#c8323a", 800)
            text("ПОВЕРНУТЬ РУЧКУ ВНИЗ", 13, x0 + 145, 1098, INK, 800)
    line("M 540 330 L 540 1520", INK, 12)
    line("M 540 330 L 540 1520", "#1e1e1e", 5)
    # a handprint on the outside of the frosted glass
    E('<g transform="translate(700,700) rotate(-12)" opacity="0.55" fill="#e8f0fa">')
    E('<ellipse cx="0" cy="20" rx="34" ry="40"/>')
    for fx, fl in ((-26, 46), (-10, 60), (8, 62), (24, 50)):
        E(f'<rect x="{fx-6}" y="{-20-fl}" width="12" height="{fl+10}" rx="6"/>')
    E('<rect x="30" y="0" width="12" height="40" rx="6" transform="rotate(-40 36 20)"/>')
    E("</g>")
    # cables along the ceiling
    for k in range(3):
        E(f'<path d="M 0 {140+k*10} Q 300 {170+k*12} 540 {150+k*8} T 1080 {145+k*10}" fill="none" stroke="#2a2c30" stroke-width="{5-k}"/>')
    # broom + bucket in the corner
    line("M 230 1510 L 300 1080", INK, 12); line("M 230 1510 L 300 1080", "#b88a4a", 7)
    poly([(196, 1520), (262, 1520), (250, 1430), (214, 1440)], "#c9a85a", 5)
    for k in range(5):
        line(f"M {204+k*12} 1515 L {222+k*7} 1446", "#9a7a3a", 2)
    poly([(810, 1420), (880, 1420), (872, 1515), (818, 1515)], "#7c8a96", 5)
    E('<path d="M 812 1420 Q 845 1380 878 1420" fill="none" stroke="#1d1b22" stroke-width="4"/>')
    # scratched graffiti on the door
    E('<g opacity="0.75">')
    text("НЕ ВЫХОДИ НА", 24, 695, 1310, "#2b2f2a", 800)
    text("СОСНОВОМ БОРУ", 24, 695, 1344, "#2b2f2a", 800)
    line("M 605 1356 L 785 1352", "#2b2f2a", 3)
    E("</g>")
    # stop crane box
    poly([(60, 520), (200, 520), (200, 760), (60, 760)], lin([(0, "#d84a3f", 1), (1, "#a8282a", 1)]), 6)
    text("СТОП-КРАН", 22, 130, 560, "#fff", 800)
    poly([(110, 600), (150, 600), (150, 720), (110, 720)], "#7a1a20", 4)
    circle(130, 690, 18, "#f4f1ea", 4)
    line("M 120 740 L 140 600", "#e4e4e4", 2, 0.6)  # broken seal wire
    rect(40, 772, 180, 62, "#f6f2e8", 3, 4)
    text("ШТРАФ ЗА", 14, 130, 794, "#c8323a", 800)
    text("НЕОБОСНОВАННУЮ", 14, 130, 810, INK, 800)
    text("ОСТАНОВКУ", 14, 130, 826, INK, 800)
    # extinguisher
    poly([(80, 1180), (160, 1180), (160, 1440), (80, 1440)], lin([(0, "#e34a3c", 1), (1, "#a8282a", 1)], 0, 0, 1, 0), 6)
    poly([(100, 1140), (140, 1140), (140, 1180), (100, 1180)], "#2a2a2f", 4)
    line("M 140 1150 Q 210 1170 180 1270", INK, 8)
    rect(90, 1250, 60, 70, "#f4f1ea", 3)
    text("ОУ-2", 14, 120, 1290, INK, 800)
    # ash bin, wagon plate, timetable, missing poster, electric box
    trash_bin(950, 1515, 1.25, "#8a9096", seed=3)
    rect(880, 200, 150, 100, "#f1ede0", 5, 10)
    text("ВАГОН", 22, 955, 238, INK, 800)
    text("7", 44, 955, 288, "#c8323a", 800)
    poly([(840, 500), (1060, 500), (1060, 820), (840, 820)], "#f6f2e8", 5)
    text("РАСПИСАНИЕ", 18, 950, 530, INK, 800)
    line("M 852 540 L 1048 540", INK, 3)
    rows = [("23:58", "МОСКВА"), ("00:41", "ХОТЬКОВО"), ("01:17", "АБРАМЦЕВО"), ("01:52", "БЕЛЫЕ СТОЛБЫ"), ("02:30", "СОСНОВЫЙ БОР")]
    for k, (tm, st) in enumerate(rows):
        text(tm, 16, 880, 566 + k * 34, INK, 800)
        text(st, 15, 905, 566 + k * 34, INK, 600, anchor="left") if False else text(st, 15, 985, 566 + k * 34, INK, 600)
    text("03:00", 16, 880, 742, "#c8323a", 800)
    text("СОСН. БОР-2", 15, 985, 742, "#c8323a", 800)
    E('<path d="M 852 720 Q 950 708 1050 724 Q 1046 752 1048 760 Q 950 770 854 758 Z" fill="none" stroke="#c8323a" stroke-width="3"/>')
    text("остановки нет в графике", 13, 950, 790, "#777", 600)
    E('<g transform="rotate(3 950 950)">')
    poly([(860, 860), (1050, 860), (1050, 1060), (860, 1060)], "#f2c94c", 5)
    text("ВНИМАНИЕ!", 22, 955, 896, "#c8323a", 800)
    text("БЕЗБИЛЕТНЫЙ", 17, 955, 930, INK, 800)
    text("ПРОЕЗД —", 17, 955, 954, INK, 800)
    text("ШТРАФ", 26, 955, 992, INK, 800)
    text("КОНТРОЛЬ В ПУТИ", 13, 955, 1030, INK, 800)
    E("</g>")
    rect(60, 880, 120, 160, "#5d665a", 5, 6)
    poly([(100, 920), (130, 920), (112, 960), (138, 960), (100, 1010), (112, 968), (92, 968)], "#f2c94c", 3)
    E('<g filter="url(#blur10)">')
    E('<rect x="450" y="30" width="180" height="50" rx="10" fill="#fff6d6" opacity="0.9"/>')
    E("</g>")
    E('<g filter="url(#blur4)" opacity="0.6">')
    for x0 in (250, 550):
        E(f'<rect x="{x0+40}" y="420" width="210" height="520" rx="18" fill="none" stroke="#eef4fb" stroke-width="22"/>')
    E("</g>")
    missing_poster(268, 1040)
    E('<g filter="url(#blur10)" opacity="0.5">')
    E('<rect x="0" y="1490" width="1080" height="60" fill="#000"/>')
    E('<rect x="0" y="110" width="1080" height="40" fill="#000"/>')
    E("</g>")
    finish(0.12)


def park_bench(cx, base, s):
    """soviet platform bench: cast-iron scroll legs, painted wooden slats, worn paint, snow on top"""
    rnd = random.Random(11)
    W = 330
    E(f'<g transform="translate({cx},{base}) scale({s})">')
    E(f'<ellipse cx="0" cy="4" rx="{W*0.62:.0f}" ry="16" fill="#000" opacity="0.3"/>')
    E('<g filter="url(#blur4)" opacity="0.25"><path d="M -150 6 L 170 6 L 230 60 L -90 60 Z" fill="#3a4a66"/></g>')
    wood, wood2, wood3 = "#8a5a36", "#6b4226", "#a8744a"
    # back legs (behind), cast iron
    for sx in (-W / 2 + 34, W / 2 - 34):
        E(f'<path d="M {sx-6} -30 L {sx+10} -196 L {sx+24} -196 L {sx+10} -30 Z" fill="#1f2226" stroke="#1d1b22" stroke-width="4"/>')
    # back rest: two slats
    for k, y in enumerate((-186, -146)):
        x0, x1 = -W / 2 - 6, W / 2 + 6
        E(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="30" rx="5" fill="{lin([(0, wood3, 1), (1, wood2, 1)])}" stroke="#1d1b22" stroke-width="5"/>')
        for g in range(4):  # wood grain
            gy = y + 7 + g * 6
            E(f'<path d="M {x0+10} {gy} Q {x0+90} {gy-3} {x0+170} {gy+1} T {x1-10} {gy}" fill="none" stroke="{wood2}" stroke-width="1.6" opacity="0.7"/>')
        for _ in range(3):  # chipped paint showing old green
            px = rnd.uniform(x0 + 20, x1 - 40)
            E(f'<path d="M {px:.0f} {y+6} l 14 -2 l 6 10 l -10 8 l -12 -4 Z" fill="#4a7a4a" opacity="0.8"/>')
        for bx in (-W / 2 + 20, W / 2 - 20):  # bolts
            circle(bx, y + 15, 4, "#2a2c30", 2)
        E(f'<rect x="{x0}" y="{y-8}" width="{x1-x0}" height="12" rx="6" fill="#f6f9fc" stroke="#c9d3e2" stroke-width="2"/>')
    # seat: top surface (perspective) made of three slats
    for k in range(3):
        y0 = -100 + k * 18
        inset = 14 - k * 7
        E(f'<path d="M {-W/2-6+inset} {y0} L {W/2+6-inset} {y0} L {W/2+12-inset+4} {y0+14} L {-W/2-12+inset-4} {y0+14} Z" fill="{lin([(0, wood3, 1), (1, wood, 1)])}" stroke="#1d1b22" stroke-width="4"/>')
        line(f"M {-W/2+10} {y0+7} Q 0 {y0+4} {W/2-10} {y0+8}", wood2, 1.6, 0.7)
    # snow lying on the seat with a hand-print swept off
    E(f'<path d="M {-W/2-12} -102 Q -60 -118 0 -108 Q 60 -118 {W/2+12} -102 L {W/2+14} -88 Q 40 -96 20 -92 Q 0 -86 -30 -94 Q -90 -98 {-W/2-14} -88 Z" fill="#f6f9fc" stroke="#c9d3e2" stroke-width="2"/>')
    E('<ellipse cx="40" cy="-90" rx="30" ry="7" fill="#c9d3e2" opacity="0.9"/>')
    # front edge of the seat
    E(f'<rect x="{-W/2-18}" y="-46" width="{W+36}" height="20" rx="6" fill="{wood2}" stroke="#1d1b22" stroke-width="5"/>')
    # front cast-iron scroll legs
    for sx in (-W / 2 + 26, W / 2 - 26):
        sg = -1 if sx < 0 else 1
        E(f'<path d="M {sx-10} 0 Q {sx-18} -20 {sx-6} -40 L {sx-4} -100 Q {sx+2} -112 {sx+12} -104 L {sx+10} -40 Q {sx+24} -18 {sx+14} 0 Z" fill="#23262b" stroke="#1d1b22" stroke-width="4"/>')
        E(f'<path d="M {sx} -60 q {sg*26} -6 {sg*22} 18 q {-sg*4} 14 {-sg*16} 6" fill="none" stroke="#3a3e45" stroke-width="5"/>')
        E(f'<path d="M {sx-6} -100 q {-sg*10} -16 {sg*4} -24" fill="none" stroke="#23262b" stroke-width="7"/>')
        E(f'<path d="M {sx-8} -4 L {sx+16} -4" stroke="#1d1b22" stroke-width="6"/>')
        line(f"M {sx-2} -96 L {sx} -46", "#4a4f57", 2.5, 0.8)
    # carved initials on the backrest + snow heap at the legs
    text("С+Л", 14, 90, -128, wood2, 800)
    E(f'<ellipse cx="{-W/2+26}" cy="0" rx="34" ry="9" fill="#f6f9fc"/><ellipse cx="{W/2-26}" cy="0" rx="34" ry="9" fill="#f6f9fc"/>')
    # icicles under the seat edge
    for k in range(9):
        x = -W / 2 + 10 + k * 38
        fpoly([(x, -26), (x + 7, -26), (x + 3, -12 + (k * 5) % 14)], "#dfe9f5")
    E("</g>")


def trash_bin(cx, base, s, col, seed=1, snow=False):
    """galvanised tapered bin: ribs, dents, rust, overflowing rubbish"""
    rnd = random.Random(seed)
    dark = prims_mix(col, "#000000", 0.35)
    lite = prims_mix(col, "#ffffff", 0.35)
    E(f'<g transform="translate({cx},{base}) scale({s})">')
    E('<ellipse cx="4" cy="2" rx="70" ry="12" fill="#000" opacity="0.35"/>')
    body = "M -62 -170 L 62 -170 L 52 0 L -52 0 Z"
    cid = nid("tb")
    defs.append(f'<clipPath id="{cid}"><path d="{body}"/></clipPath>')
    # rubbish sticking out behind the rim
    E('<g>')
    poly([(-40, -176), (-30, -214), (-4, -200), (-12, -172)], "#ece6d3", 4)          # crumpled paper
    line("M -34 -200 L -14 -190 M -30 -186 L -18 -180", "#8a8579", 2)
    poly([(10, -174), (20, -236), (36, -236), (40, -174)], "#3f7a4a", 4)              # bottle
    poly([(22, -252), (34, -252), (36, -236), (20, -236)], "#2f5f38", 3)
    rect(22, -220, 16, 22, "#e8e0c8", 0)
    poly([(-6, -172), (0, -204), (26, -196), (22, -170)], "#c8323a", 4)               # cigarette pack
    text("ЯВА", 9, 11, -184, "#fff", 800)
    E('<path d="M 40 -172 Q 58 -210 74 -186 Q 66 -176 56 -168 Z" fill="#e9eef5" stroke="#1d1b22" stroke-width="3" opacity="0.9"/>')  # plastic bag
    E('<path d="M -58 -172 Q -70 -196 -52 -204 Q -46 -188 -44 -172 Z" fill="#e2b33d" stroke="#1d1b22" stroke-width="3"/>')  # orange peel
    E("</g>")
    E(f'<path d="{body}" fill="{lin([(0, dark, 1), (0.35, lite, 1), (0.6, col, 1), (1, dark, 1)], 0, 0, 1, 0)}"/>')
    E(f'<g clip-path="url(#{cid})">')
    for y in (-130, -86, -42):  # ribs
        E(f'<path d="M -70 {y} Q 0 {y+8} 70 {y}" fill="none" stroke="{dark}" stroke-width="7"/>')
        E(f'<path d="M -70 {y-5} Q 0 {y+3} 70 {y-5}" fill="none" stroke="{lite}" stroke-width="3" opacity="0.8"/>')
    for _ in range(5):  # rust + dents
        x, y = rnd.uniform(-45, 45), rnd.uniform(-160, -10)
        E(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(6,14):.0f}" ry="{rnd.uniform(4,9):.0f}" fill="#8a4a22" opacity="0.55"/>')
        E(f'<rect x="{x-2:.0f}" y="{y:.0f}" width="4" height="{rnd.uniform(10,30):.0f}" fill="#8a4a22" opacity="0.35"/>')
    E(f'<path d="M 18 -122 L 34 -98 L 30 -80" fill="none" stroke="{dark}" stroke-width="4"/>')
    E(f'<path d="M 21 -124 L 37 -100 L 33 -82" fill="none" stroke="{lite}" stroke-width="2"/>')
    E('<rect x="-62" y="-40" width="124" height="40" fill="#000" opacity="0.18"/>')
    E("</g>")
    E(f'<path d="{body}" fill="none" stroke="#1d1b22" stroke-width="5"/>')
    # rolled rim
    E(f'<rect x="-68" y="-180" width="136" height="16" rx="8" fill="{lin([(0, lite, 1), (1, dark, 1)])}" stroke="#1d1b22" stroke-width="5"/>')
    # handles
    for sd in (-1, 1):
        E(f'<path d="M {sd*58} -150 q {sd*16} 6 {sd*14} 24" fill="none" stroke="#1d1b22" stroke-width="7"/>')
        E(f'<path d="M {sd*58} -150 q {sd*16} 6 {sd*14} 24" fill="none" stroke="{lite}" stroke-width="3"/>')
    # stencil number
    text("№7", 16, 0, -60, prims_mix(col, "#ffffff", 0.6), 800)
    if snow:
        E('<path d="M -70 -178 Q -30 -196 0 -186 Q 40 -198 70 -178 L 68 -170 L -68 -170 Z" fill="#f6f9fc" stroke="#c9d3e2" stroke-width="2"/>')
    # a butt and a wrapper on the floor next to it
    E('<g transform="translate(-86,-4) rotate(20)"><rect x="-14" y="-4" width="28" height="8" fill="#efe6d6" stroke="#1d1b22" stroke-width="2"/><rect x="6" y="-4" width="8" height="8" fill="#d0884a"/></g>')
    E('<path d="M 64 -6 L 92 -12 L 96 2 L 70 6 Z" fill="#2f63b8" stroke="#1d1b22" stroke-width="2.5"/>')
    E("</g>")


def missing_poster(x, y):
    E(f'<g transform="translate({x},{y}) rotate(-2)">')
    E('<rect x="6" y="8" width="252" height="372" fill="#000" opacity="0.25"/>')
    poly([(0, 0), (252, 0), (252, 372), (0, 372)], "#f3eee0", 4)
    E('<rect x="0" y="0" width="252" height="372" fill="url(#stip)"/>')
    for tx, ty, a in ((-6, -8, -30), (230, -8, 30), (-6, 354, 30), (230, 354, -30)):  # tape
        E(f'<rect x="{tx}" y="{ty}" width="34" height="18" fill="#e9dfb6" opacity="0.85" transform="rotate({a} {tx+17} {ty+9})"/>')
    text("ПРОПАЛ", 40, 126, 46, "#c8323a", 800)
    text("ЧЕЛОВЕК", 22, 126, 72, INK, 800)
    # black-and-white photo: a teenager in a puffer jacket and a beanie
    rect(56, 84, 140, 150, "#b7b7b2", 4)
    pc = nid("ph")
    defs.append(f'<clipPath id="{pc}"><rect x="56" y="84" width="140" height="150"/></clipPath>')
    E(f'<g clip-path="url(#{pc})"><g transform="translate(126,196)">')
    E('<path d="M -58 54 Q -56 -6 -24 -14 L 24 -14 Q 56 -6 58 54 Z" fill="#7a7a76" stroke="#2a2a2a" stroke-width="3"/>')
    for k in range(3):
        line(f"M -52 {6+k*16} Q 0 {12+k*16} 52 {6+k*16}", "#5f5f5b", 2.5)
    E('<rect x="-8" y="-24" width="16" height="12" fill="#d0d0cc" stroke="#2a2a2a" stroke-width="2.5"/>')
    E('<path d="M -28 -62 Q -28 -80 -10 -80 L 10 -80 Q 28 -80 28 -62 L 28 -42 C 28 -28 16 -20 0 -20 C -16 -20 -28 -28 -28 -42 Z" fill="#d6d6d2" stroke="#2a2a2a" stroke-width="3"/>')
    for ex in (-10, 10):
        E(f'<ellipse cx="{ex}" cy="-52" rx="7" ry="5.5" fill="#fff" stroke="#2a2a2a" stroke-width="2.5"/>')
        dot(ex, -52, 2.4, "#2a2a2a")
    line("M -16 -63 L -5 -62 M 5 -62 L 16 -63", "#2a2a2a", 3)
    line("M -5 -32 L 5 -32", "#2a2a2a", 2.5)
    for cx_ in (-22, -10, 2, 14, 24):
        circle(cx_, -66, 5, "#3a3a3a", 2)
    E('<path d="M -32 -66 Q -32 -104 0 -104 Q 32 -104 32 -66 Z" fill="#9a9a96" stroke="#2a2a2a" stroke-width="3"/>')
    E('<rect x="-33" y="-76" width="66" height="12" fill="#858581" stroke="#2a2a2a" stroke-width="2.5"/>')
    circle(0, -108, 8, "#e5e5e0", 2.5)
    E("</g></g>")
    E('<rect x="56" y="84" width="140" height="150" fill="#d8c79a" opacity="0.18"/>')
    lines = [("КОСТЯ ВОРОНИН, 15 ЛЕТ", 15, INK, 800),
             ("Ушёл из дома 14 декабря", 13, "#333", 600),
             ("Был одет: оранжевая куртка,", 13, "#333", 600),
             ("серая шапка, рюкзак", 13, "#333", 600),
             ("Последний раз видели", 13, "#333", 600),
             ("в электричке 23:58", 13, "#c8323a", 800)]
    y = 256
    for s_, sz, col, wt in lines:
        text(s_, sz, 126, y, col, wt)
        y += 19
    line("M 14 368 L 238 368", "#777", 1)
    for k in range(7):  # tear-off phone strips
        E(f'<rect x="{8+k*34}" y="{372}" width="30" height="64" fill="#f3eee0" stroke="#1d1b22" stroke-width="2.5"/>')
        E(f'<text x="0" y="0" transform="translate({27+k*34},{378}) rotate(90)" font-family="Montserrat" font-weight="700" font-size="11" fill="#333">2-14-03</text>' if False else "")
        E(f'<g transform="translate({28+k*34},{404}) rotate(90)">')
        text("2-14-03", 11, 0, 4, "#333", 800)
        E("</g>")
    E("</g>")


# ============================================================ 3. КАБИНА
def cabin(t=0.0):
    common_defs()
    E(f'<rect x="0" y="0" width="{VW}" height="{VH}" fill="#262c38"/>')
    cid = nid("ws")
    defs.append(f'<clipPath id="{cid}"><path d="M 70 260 L 1010 260 L 1040 1000 L 40 1000 Z"/></clipPath>')
    E(f'<g clip-path="url(#{cid})">')
    E(f'<rect x="0" y="200" width="1080" height="820" fill="{lin([(0, "#05070f", 1), (1, "#1d2740", 1)])}"/>')
    rnd = random.Random(2)
    for _ in range(90):
        dot(rnd.uniform(40, 1040), rnd.uniform(260, 600), rnd.choice([1.2, 1.8, 2.4]), "#ffffff", rnd.uniform(0.3, 0.9))
    hy = 640
    fpoly([(0, hy), (1080, hy), (1080, 1020), (0, 1020)], lin([(0, "#5d6b80", 1), (1, "#c9d3e2", 1)]))
    def G(X, z, Y=0.0):
        return (540 + X / z, hy + (360 - Y) / z)
    # ballast bed + snowy banks
    fpoly([G(-330, 40), G(330, 40), G(330, 0.9), G(-330, 0.9)], "#6c6a68")
    for side in (-1, 1):
        fpoly([G(side * 330, 40), G(side * 3000, 40), G(side * 3000, 0.5), G(side * 330, 0.9)], "#d3dbe6")
        fpoly([G(side * 330, 40), G(side * 420, 40), G(side * 420, 0.9), G(side * 330, 0.9)], "#aab5c4")
    rg = random.Random(9)
    for _ in range(260):  # gravel
        z = rg.uniform(1.0, 14)
        x, y = G(rg.uniform(-320, 320), z)
        E(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{max(0.6, 6/z):.1f}" ry="{max(0.4, 3.5/z):.1f}" fill="{rg.choice(["#5a5856", "#7c7a77", "#4a4846"])}"/>')
    # sleepers moving towards us
    zs = sorted([((k * 0.34 - t * 3) % 12) + 0.9 for k in range(36)], reverse=True)
    for z in zs:
        a, b = G(-250, z), G(250, z)
        c, d = G(250, z + 0.12), G(-250, z + 0.12)
        fpoly([d, c, b, a], "#4a3626")
        line(f"M {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f}", "#2a1e14", max(1, 4 / z))
    # rails with a bright top edge
    for X in (-150, 150):
        fpoly([G(X - 12, 40), G(X + 12, 40), G(X + 12, 0.9), G(X - 12, 0.9)], "#3a3d44")
        fpoly([G(X - 6, 40), G(X + 6, 40), G(X + 6, 0.9), G(X - 6, 0.9)], "#e6eaf0")
    # spruces: far wall of forest + individual trees moving past
    def spruce(x, base, h, col, sn, lw):
        w = h * 0.36
        E(f'<rect x="{x-h*0.03:.1f}" y="{base-h*0.08:.1f}" width="{h*0.06:.1f}" height="{h*0.1:.1f}" fill="#3a2a1e"/>')
        tiers = 6
        for i in range(tiers):
            tt = i / tiers
            yb = base - h * 0.06 - h * tt * 0.82
            ww = w * (1 - tt * 0.8)
            top = yb - h * 0.26
            pts = [(x - ww, yb)]
            n = 5
            for j in range(1, n):
                pts.append((x - ww + 2 * ww * j / n, yb - (h * 0.03 if j % 2 else 0)))
            pts += [(x + ww, yb), (x, top)]
            poly(pts, col, lw)
            fpoly([(x, top), (x + ww, yb), (x + ww * 0.1, yb)], "#000", 0.25)
            fpoly([(x - ww * 0.8, yb - h * 0.02), (x - ww * 0.35, yb - h * 0.08), (x, top + 2), (x + ww * 0.3, yb - h * 0.12), (x + ww * 0.7, yb - h * 0.03), (x + ww * 0.3, yb - h * 0.07), (x, yb - h * 0.12), (x - ww * 0.4, yb - h * 0.05)], sn, 0.95)
    for k in range(40):
        x = -20 + k * 28
        spruce(x, hy + 6, 70 + (k * 37) % 30, "#16222c", "#7d8ba0", 0)
    trees = []
    for k in range(26):
        z = ((k * 0.45 - t * 1.1) % 11.5) + 0.55
        side = -1 if k % 2 else 1
        X = side * (520 + ((k * 53) % 5) * 90)
        trees.append((z, X, k))
    trees.sort(key=lambda q: -q[0])
    for z, X, k in trees:
        x, base = G(X, z)
        fog = min(1, z / 12)
        col = prims_mix("#123024", "#3a4a60", fog * 0.9)
        sn = prims_mix("#f2f6fb", "#6d7d92", fog)
        spruce(x, base, (950 + (k % 3) * 200) / z, col, sn, max(0, min(5, 6 / z)))
    fpoly([(0, hy - 50), (1080, hy - 50), (1080, hy + 20), (0, hy + 20)], "#9aa8bd", 0.10)
    # catenary poles and wire
    for k in range(6):
        z = ((k * 2.2 - t * 1.1) % 12) + 0.8
        x0, yb = G(-420, z)
        xt, yt = G(-420, z, 900)
        line(f"M {x0:.1f} {yb:.1f} L {xt:.1f} {yt:.1f}", "#20262e", max(2, 22 / z))
        xa, ya = G(0, z, 820)
        line(f"M {xt:.1f} {yt+20/z:.1f} L {xa:.1f} {ya:.1f}", "#20262e", max(1, 10 / z))
    line(f"M 540 {hy-2} L 540 200", "#3a4250", 2)
    # headlight beam on snow
    fpoly([(540, hy), (120, 1020), (960, 1020)], "#fff6c8", 0.12)
    glow(540, 900, 380, 120, "#fff6c8", 0.2)
    # signals: red one, and the dim platform far ahead
    line(f"M 770 {hy+30} L 770 {hy-90}", "#20262e", 6)
    circle(770, hy - 96, 9, "#ff5a4a", 3)
    glow(770, hy - 96, 40, 40, "#ff5a4a", 0.6)
    rect(290, hy - 16, 110, 12, "#ffd36b", 0, 0, 0.8)
    glow(345, hy - 10, 90, 30, "#ffd36b", 0.5)
    # flying snow towards the glass
    for _ in range(50):
        x, y = rnd.uniform(60, 1020), rnd.uniform(260, 1000)
        sp = (t * 2 + rnd.random()) % 1
        dx, dy = (x - 540) * sp * 0.6, (y - hy) * sp * 0.6
        dot(x + dx, y + dy, 2 + sp * 4, "#fff", 0.5 + sp * 0.4)
    E('<g opacity="0.08">')
    for gx in (125, 305, 485, 665):
        E(f'<circle cx="{gx}" cy="905" r="76" fill="none" stroke="#fff" stroke-width="6"/>')
    E('<rect x="800" y="860" width="220" height="90" rx="10" fill="#5de07a"/>')
    E("</g>")
    E('<g filter="url(#blur10)">')
    E(f'<circle cx="770" cy="{hy-96}" r="22" fill="#ff5a4a" opacity="0.8"/>')
    E(f'<rect x="280" y="{hy-22}" width="130" height="24" fill="#ffd36b" opacity="0.7"/>')
    E("</g>")
    # frost & dirty wiper arcs on glass
    for cx_, cy_ in ((70, 260), (1010, 260), (40, 1000), (1040, 1000), (540, 260)):
        glow(cx_, cy_, 150, 110, "#dbe6f2", 0.35)
    E('<path d="M 120 1000 A 320 320 0 0 1 480 700" fill="none" stroke="#c9d3e2" stroke-width="3" opacity="0.25"/>')
    E('<path d="M 600 1000 A 320 320 0 0 1 960 700" fill="none" stroke="#c9d3e2" stroke-width="3" opacity="0.25"/>')
    E("</g>")
    E('<path d="M 70 260 L 1010 260 L 1040 1000 L 40 1000 Z" fill="none" stroke="#1d1b22" stroke-width="14"/>')
    poly([(522, 260), (558, 260), (566, 1000), (514, 1000)], "#363d4c", 6)
    line("M 300 1000 L 170 730", INK, 12); line("M 300 1000 L 170 730", "#2a2d36", 6)
    line("M 780 1000 L 910 730", INK, 12); line("M 780 1000 L 910 730", "#2a2d36", 6)
    rect(0, 0, VW, 140, "#1b2029", 0)
    poly([(80, 140), (430, 140), (410, 250), (100, 250)], "#1f252e", 6)
    # pennant + calendar on the visor
    poly([(620, 150), (760, 150), (690, 250)], "#c8323a", 4)
    text("УДАРНИК", 14, 690, 180, "#f2c94c", 800)
    rect(160, 160, 120, 80, "#f1ede0", 4)
    text("1985", 18, 220, 186, "#c8323a", 800)
    for k in range(3):
        line(f"M 172 {204+k*10} L 268 {204+k*10}", "#888", 2)
    # control desk
    fpoly([(0, 1000), (1080, 1000), (1080, 1920), (0, 1920)], lin([(0, "#56627a", 1), (1, "#2c3342", 1)]))
    poly([(0, 1000), (1080, 1000), (1080, 1215), (0, 1215)], lin([(0, "#6d7a92", 1), (1, "#4e5a70", 1)]), 6)
    specs = [(125, "ДАВЛЕНИЕ ТМ", 10, 2, 5.2, "#f2c94c", "КГС/СМ²"),
             (305, "СКОРОСТЬ", 140, 20, 87 + 2 * math.sin(t * 2), "#3fbf5a", "КМ/Ч"),
             (485, "ТОРМ. ЦИЛ.", 6, 1, 0.4, "#e5484d", "КГС/СМ²"),
             (665, "НАПРЯЖ. КС", 4, 1, 3.1, "#8fd3e8", "КВ")]
    for gx, lab, vmax, step, val, col, unit in specs:
        gy, r = 1096, 78
        glow(gx, gy, 110, 110, "#fff2c0", 0.16)
        circle(gx, gy, r + 8, "#141217", 6)
        circle(gx, gy, r, "#f4f0e2", 0)
        a0, a1 = -135, 135
        # red zone
        ra0 = math.radians(a0 + (a1 - a0) * 0.82)
        ra1 = math.radians(a1)
        E(f'<path d="M {gx+math.sin(ra0)*(r-8):.1f} {gy-math.cos(ra0)*(r-8):.1f} A {r-8} {r-8} 0 0 1 {gx+math.sin(ra1)*(r-8):.1f} {gy-math.cos(ra1)*(r-8):.1f}" fill="none" stroke="#e5484d" stroke-width="7"/>')
        n = int(vmax / step)
        for k in range(n * 2 + 1):
            v = k * step / 2
            a = math.radians(a0 + (a1 - a0) * v / vmax)
            major = k % 2 == 0
            l0 = r - (16 if major else 9)
            line(f"M {gx+math.sin(a)*l0:.1f} {gy-math.cos(a)*l0:.1f} L {gx+math.sin(a)*(r-2):.1f} {gy-math.cos(a)*(r-2):.1f}", INK, 3.5 if major else 2)
            if major:
                txt = str(int(v)) if v == int(v) else str(v)
                text(txt, 15, gx + math.sin(a) * (r - 30), gy - math.cos(a) * (r - 30) + 5, INK, 800)
        text(unit, 11, gx, gy + 30, "#555", 800)
        a = math.radians(a0 + (a1 - a0) * min(val, vmax) / vmax)
        E(f'<path d="M {gx-math.cos(a)*5:.1f} {gy-math.sin(a)*5:.1f} L {gx+math.sin(a)*(r-12):.1f} {gy-math.cos(a)*(r-12):.1f} L {gx+math.cos(a)*5:.1f} {gy+math.sin(a)*5:.1f} Z" fill="#c8323a" stroke="{INK}" stroke-width="2"/>')
        circle(gx, gy, 9, "#2a2a2f", 3)
        E(f'<path d="M {gx-r*0.7:.1f} {gy-r*0.5:.1f} A {r} {r} 0 0 1 {gx+r*0.2:.1f} {gy-r*0.86:.1f}" fill="none" stroke="#fff" stroke-width="6" opacity="0.35"/>')
        rect(gx - 66, gy + r + 14, 132, 26, "#2a2d36", 3, 5)
        text(lab, 13, gx, gy + r + 32, "#e9e4d8", 800)
    # digital speed display
    rect(780, 1020, 270, 150, "#0b1a10", 7, 12)
    sp = int(87 + 2 * math.sin(t * 2))
    text(f"{sp:03d}", 84, 880, 1124, "#5de07a", 800)
    text("КМ/Ч", 22, 1002, 1124, "#5de07a", 800)
    text("ОГР. 120", 18, 915, 1156, "#f2c94c", 800)
    glow(910, 1090, 150, 70, "#5de07a", 0.3)
    for k in range(10):
        col = ["#e5484d", "#3fbf5a", "#f2c94c", "#2f63b8"][k % 4]
        rect(90 + k * 90, 1250, 56, 40, col, 5, 8)
        rect(96 + k * 90, 1254, 20, 10, "#ffffff", 0, 4, 0.35)
        text(["СВЕТ", "ПЕСОК", "ТИФОН", "ДВЕРИ"][k % 4], 13, 118 + k * 90, 1312, "#c9cbd6", 800)
    for lx, ang in ((820, -20), (930, 15)):
        E(f'<g transform="translate({lx},1470) rotate({ang})">')
        poly([(-10, 0), (10, 0), (8, -200), (-8, -200)], lin([(0, "#c9ccd1", 1), (1, "#7c8087", 1)], 0, 0, 1, 0), 5)
        circle(0, -210, 30, "#141217", 5)
        circle(-8, -218, 8, "#5a5f66", 0)
        E("</g>")
        poly([(lx - 60, 1450), (lx + 60, 1450), (lx + 70, 1510), (lx - 70, 1510)], "#22252b", 5)
    poly([(80, 1340), (380, 1340), (380, 1520), (80, 1520)], "#22252b", 6)
    rect(110, 1370, 160, 50, "#3fbf5a", 4, 6, 0.9)
    text("КАНАЛ 2", 20, 190, 1402, "#0b2a14", 800)
    for k in range(3):
        circle(310, 1380 + k * 45, 14, "#9aa0a8", 4)
    for k in range(8):
        line(f"M {110+k*18} 1450 L {110+k*18} 1500", "#3a3d44", 5)
    line("M 330 1520 Q 420 1620 380 1700", INK, 6)
    poly([(330, 1690), (470, 1660), (480, 1700), (340, 1730)], "#141217", 5)
    # tea in a podstakannik with steam + lemon
    poly([(560, 1360), (640, 1360), (632, 1500), (568, 1500)], lin([(0, "#e0b85a", 1), (1, "#9a7a2a", 1)], 0, 0, 1, 0), 6)
    for k in range(3):
        line(f"M {566+k*24} 1420 l 12 30 l 12 -30", "#7a5a1a", 3)
    rect(568, 1366, 64, 34, "#8a3a1a", 0, 0, 0.85)
    circle(610, 1366, 14, "#f2d84c", 3)
    line("M 640 1390 Q 690 1400 640 1460", "#c9a34a", 10)
    for k in range(3):
        line(f"M {578+k*20} 1340 Q {568+k*20} {1300-10*math.sin(t*3+k):.0f} {590+k*20} 1250", "#ffffff", 4, 0.3)
    # logbook, photo, pencil
    # driver's logbook — readable entries with an easter egg
    E('<g transform="rotate(-3 560 1700)">')
    E('<rect x="330" y="1500" width="420" height="390" fill="#000" opacity="0.3" transform="translate(8,8)"/>')
    rect(330, 1500, 420, 390, "#f4efe0", 6, 4)
    for k in range(14):
        line(f"M 344 {1566+k*24} L 736 {1566+k*24}", "#b9c9dc", 1.5)
    line("M 392 1540 L 392 1880", "#e5a0a0", 2)
    text("ЖУРНАЛ МАШИНИСТА · ЭР2-1043", 17, 540, 1530, INK, 800)
    rows = [("23:58", "Москва — отправление", "#2f3a6a"),
            ("00:41", "Хотьково — норма", "#2f3a6a"),
            ("01:52", "Белые Столбы — норма", "#2f3a6a"),
            ("02:30", "Сосновый Бор — пусто", "#2f3a6a"),
            ("02:58", "Сосновый Бор-2 ???", "#c8323a"),
            ("", "такой станции нет в графике", "#c8323a"),
            ("03:00", "двери открыл. 7 вагон.", "#2f3a6a"),
            ("", "контролёр зашла. одна.", "#2f3a6a"),
            ("", "вышли все, кроме него", "#2f3a6a"),
            ("", "НЕ ПУСКАТЬ ПАРНЯ", "#c8323a"),
            ("", "В ОРАНЖЕВОЙ КУРТКЕ", "#c8323a")]
    for k, (tm, st, col) in enumerate(rows):
        y = 1560 + k * 24
        if tm:
            text(tm, 14, 362, y, col, 800)
        text(st, 14, 404, y, col, 600 if col != "#c8323a" else 800, anchor="left") if False else text(st, 14, 404 + text_w(st, 14) / 2, y, col, 600 if col != "#c8323a" else 800)
    E('<path d="M 398 1806 Q 560 1830 726 1800" fill="none" stroke="#c8323a" stroke-width="3"/>')
    text("— Захарыч", 13, 680, 1860, "#2f3a6a", 600)
    E("</g>")
    # family photo tucked into the desk
    E('<g transform="translate(910,1690) rotate(6) scale(1.12) translate(-893,-1663)">')
    E('<rect x="768" y="1548" width="250" height="230" fill="#000" opacity="0.3" transform="translate(8,8)"/>')
    rect(768, 1548, 250, 230, "#f4efe2", 5)
    pc = nid("ph")
    defs.append(f'<clipPath id="{pc}"><rect x="784" y="1564" width="218" height="170"/></clipPath>')
    E(f'<g clip-path="url(#{pc})">')
    rect(784, 1564, 218, 170, "#9cc0d8", 0)
    rect(784, 1680, 218, 60, "#6a9a5a", 0)
    poly([(880, 1600), (950, 1560), (1020, 1600), (1020, 1690), (880, 1690)], "#c98a5a", 3)
    rect(930, 1630, 30, 60, "#6b4226", 3)
    def fig(x, y, s_, body, hair, skin="#e9bd98"):
        E(f'<g transform="translate({x},{y}) scale({s_})">')
        poly([(-22, 90), (-20, 20), (20, 20), (22, 90)], body, 3)
        E(f'<path d="M -16 -16 Q -16 -30 0 -30 Q 16 -30 16 -16 L 16 0 Q 16 14 0 14 Q -16 14 -16 0 Z" fill="{skin}" stroke="#1d1b22" stroke-width="3"/>')
        E(f'<path d="M -18 -6 Q -20 -34 0 -34 Q 20 -34 18 -6 Q 12 -24 0 -22 Q -12 -24 -18 -6 Z" fill="{hair}" stroke="#1d1b22" stroke-width="2.5"/>')
        dot(-6, -8, 2.2, "#1d1b22"); dot(6, -8, 2.2, "#1d1b22")
        E('<path d="M -6 3 Q 0 8 6 3" fill="none" stroke="#1d1b22" stroke-width="2.2"/>')
        E("</g>")
    photo_family()
    E("</g>")
    E('<rect x="784" y="1564" width="218" height="170" fill="#e8c890" opacity="0.15"/>')
    E('<rect x="784" y="1564" width="218" height="170" fill="none" stroke="#1d1b22" stroke-width="3"/>')
    text("Папа, ждём домой! 1985", 15, 893, 1762, "#2f3a6a", 600)
    E("</g>")
    E('<g transform="rotate(30 700 1840)">')
    rect(600, 1830, 200, 14, "#f2c94c", 3)
    E("</g>")
    E('<g filter="url(#blur10)">')
    E('<rect x="800" y="1040" width="230" height="110" rx="10" fill="#5de07a" opacity="0.3"/>')
    for gx in (125, 305, 485, 665):
        E(f'<circle cx="{gx}" cy="1092" r="56" fill="#fff2c0" opacity="0.15"/>')
    E("</g>")
    E(f'<rect x="0" y="1000" width="{VW}" height="920" fill="url(#stip)"/>')
    finish(0.1)


def station_house():
    """small soviet station building: ochre plaster, white trims, porch, lit ticket window"""
    X0, X1, Y0, Y1 = 600, 1070, 700, 1046
    # back roof slope
    poly([(X0 - 30, Y0 + 6), ((X0 + X1) / 2, 612), (X1 + 30, Y0 + 6)], "#3a3d44", 6)
    # walls
    poly([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], lin([(0, "#e0b86e", 1), (1, "#b88f4a", 1)], 0, 0, 1, 0), 6)
    E(f'<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0}" fill="url(#stip)"/>')
    for k in range(4):  # cracked plaster
        x = X0 + 40 + k * 110
        line(f"M {x} {Y0+30+k*20} l 12 18 l -6 14 l 10 16", "#8a6a3a", 2, 0.6)
    rect(X0, Y1 - 46, X1 - X0, 46, "#7c8087", 5)  # stone plinth
    for k in range(10):
        line(f"M {X0+k*47} {Y1-46} L {X0+k*47} {Y1}", "#5f6268", 3)
    for xx in (X0 + 10, X1 - 34, (X0 + X1) / 2 - 12):  # white pilasters
        rect(xx, Y0, 24, Y1 - Y0 - 46, "#f1ede0", 4)
    rect(X0 - 10, Y0 - 6, X1 - X0 + 20, 22, "#f1ede0", 5)  # cornice
    # name plate on the facade
    rect(X0 + 120, Y0 + 26, 230, 40, "#244e94", 4, 4)
    text("СОСНОВЫЙ БОР-2", 20, X0 + 235, Y0 + 53, "#fff", 800)
    # windows with carved frames (nalichniki)
    def window(x, y, lit, curtain, bars=False):
        poly([(x - 14, y - 26), (x + 32, y - 50), (x + 78, y - 26)], "#f1ede0", 4)
        rect(x - 10, y - 24, 84, 112, "#f1ede0", 5)
        rect(x, y - 14, 64, 92, "#ffd98a" if lit else "#18202e", 4)
        if lit:
            glow(x + 32, y + 32, 70, 70, "#ffd36b", 0.45)
            fpoly([(x, y - 14), (x + 22, y - 14), (x + 14, y + 78), (x, y + 78)], curtain)
            fpoly([(x + 64, y - 14), (x + 42, y - 14), (x + 50, y + 78), (x + 64, y + 78)], curtain)
            # pot plant on the sill
            rect(x + 24, y + 56, 16, 20, "#b0503d", 3)
            circle(x + 32, y + 50, 10, "#4a8a56", 3)
        line(f"M {x+32} {y-14} L {x+32} {y+78} M {x} {y+24} L {x+64} {y+24}", "#f1ede0", 5)
        if bars:
            for k in range(1, 4):
                line(f"M {x+k*16} {y-14} L {x+k*16} {y+78}", "#2a2d36", 3)
        rect(x - 16, y + 82, 96, 10, "#e9eef5", 3)
        fpoly([(x - 14, y + 80), (x + 78, y + 80), (x + 74, y + 72), (x - 10, y + 72)], "#f6f9fc")
    window(X0 + 50, Y0 + 120, True, "#c8323a")
    window(X1 - 120, Y0 + 120, True, "#e9e4d8", bars=True)
    rect(X1 - 128, Y0 + 84, 92, 24, "#244e94", 3, 3)
    text("КАССА", 15, X1 - 82, Y0 + 101, "#fff", 800)
    # door + porch canopy + steps
    dx = (X0 + X1) / 2 - 60
    rect(dx, Y0 + 110, 120, Y1 - Y0 - 110, "#5a3a24", 5)
    rect(dx + 12, Y0 + 124, 42, 70, "#ffd98a", 3)
    rect(dx + 66, Y0 + 124, 42, 70, "#ffd98a", 3)
    rect(dx + 16, Y0 + 210, 38, 100, "#4a2f1c", 3)
    rect(dx + 66, Y0 + 210, 38, 100, "#4a2f1c", 3)
    circle(dx + 104, Y0 + 260, 5, "#c9a34a", 2)
    tube([(dx - 24, Y1 - 10), (dx - 24, Y0 + 92)], 10, "#f1ede0")
    tube([(dx + 144, Y1 - 10), (dx + 144, Y0 + 92)], 10, "#f1ede0")
    poly([(dx - 50, Y0 + 92), (dx + 60, Y0 + 40), (dx + 170, Y0 + 92)], "#3a3d44", 5)
    fpoly([(dx - 46, Y0 + 88), (dx + 60, Y0 + 44), (dx + 166, Y0 + 88), (dx + 140, Y0 + 84), (dx + 60, Y0 + 56), (dx - 20, Y0 + 84)], "#f6f9fc")
    circle(dx + 60, Y0 + 100, 10, "#fff6d6", 3)
    glow(dx + 60, Y0 + 110, 120, 90, "#fff2c0", 0.45)
    rect(dx + 104, Y0 + 150, 44, 64, "#efe9d8", 3)  # notice on the door frame
    text("ЗАКРЫТО", 9, dx + 126, Y0 + 168, "#c8323a", 800)
    line(f"M {dx+110} {Y0+180} L {dx+142} {Y0+180} M {dx+110} {Y0+190} L {dx+136} {Y0+190}", "#777", 2)
    for k in range(3):
        rect(dx - 36 - k * 10, Y1 - 8 + k * 12, 192 + k * 20, 12, "#9aa3ad", 3)
        fpoly([(dx - 36 - k * 10, Y1 - 8 + k * 12), (dx + 156 + k * 10, Y1 - 8 + k * 12), (dx + 150 + k * 10, Y1 - 14 + k * 12), (dx - 30 - k * 10, Y1 - 14 + k * 12)], "#f6f9fc")
    # timetable board + mailbox
    rect(X0 + 50, Y0 + 270, 70, 60, "#f6f2e8", 3)
    for k in range(4):
        line(f"M {X0+58} {Y0+284+k*11} L {X0+112} {Y0+284+k*11}", "#777", 2)
    rect(X1 - 100, Y0 + 260, 50, 60, "#2f63b8", 4, 4)
    line(f"M {X1-92} {Y0+276} L {X1-58} {Y0+276}", "#1d1b22", 3)
    # front roof eave with snow + icicles
    poly([(X0 - 40, Y0 + 12), (X1 + 40, Y0 + 12), (X1 + 30, Y0 - 4), (X0 - 30, Y0 - 4)], "#2a2d36", 5)
    fpoly([(X0 - 36, Y0 - 2), (X1 + 36, Y0 - 2), (X1 + 26, Y0 - 14), (X0 - 26, Y0 - 14)], "#f6f9fc")
    for k in range(18):
        x = X0 - 30 + k * 28
        fpoly([(x, Y0 + 12), (x + 9, Y0 + 12), (x + 4, Y0 + 26 + (k * 7) % 26)], "#dfe9f5")
    fpoly([(X0 - 30, Y0 - 4), ((X0 + X1) / 2, 618), (X1 + 30, Y0 - 4), (X1 + 10, Y0 - 4), ((X0 + X1) / 2, 640), (X0 - 10, Y0 - 4)], "#f6f9fc", 0.9)
    # chimney + smoke
    rect(X1 - 110, 600, 40, 80, "#8a4a3a", 5)
    for k in range(4):
        line(f"M {X1-110} {612+k*18} L {X1-70} {612+k*18}", "#6a3a2a", 2)
    fpoly([(X1 - 114, 600), (X1 - 66, 600), (X1 - 70, 590), (X1 - 110, 590)], "#f6f9fc")
    E('<g filter="url(#blur4)">')
    for k in range(4):
        E(f'<circle cx="{X1-90+k*10}" cy="{570-k*34}" r="{16+k*8}" fill="#c9d3e2" opacity="{0.4-k*0.08:.2f}"/>')
    E("</g>")
    # snow drifts against the walls
    E(f'<ellipse cx="{X0+20}" cy="{Y1}" rx="70" ry="22" fill="#f6f9fc" stroke="#c9d3e2" stroke-width="3"/>')
    E(f'<ellipse cx="{X1-20}" cy="{Y1}" rx="80" ry="24" fill="#f6f9fc" stroke="#c9d3e2" stroke-width="3"/>')


def photo_family():
    """the driver with his wife and son, drawn with the real rigged cast"""
    import rig, rig2
    was = prims.DETAIL[0]
    prims.DETAIL[0] = True
    defs.append(prims.DETAIL_DEFS)
    cast = {c.key: c for c in rig2.make_cast()}
    mom = rig.make_chars()[3]
    sc, Y = 0.27, 1848
    def put2(ch, X, P, drawer):
        E(f'<g transform="translate({X},{Y}) scale({sc}) translate({-ch.cx},{-prims.GROUND})">')
        drawer(ch, P)
        E("</g>")
    m = cast["mash"]
    P = rig2.base_pose2(m); P.update(gx=0, gy=0, mouth="smile", R=(60, 860, 1))
    put2(m, 836, P, rig2.draw_char2)
    P = rig.base_pose(mom); P.update(gx=0, gy=0, mouth="smile")
    put2(mom, 930, P, rig.draw_char)
    k = cast["you"]
    P = rig2.base_pose2(k); P.update(gx=0, gy=0, mouth="smile")
    E(f'<g transform="translate(0,22)">')
    put2(k, 885, P, rig2.draw_char2)
    E("</g>")
    prims.DETAIL[0] = was


# ============================================================ 4. ПЛАТФОРМА
def platform(t=0.0, train=True, doors_open=True):
    common_defs()
    E(f'<rect x="0" y="0" width="{VW}" height="{VH}" fill="{lin([(0, "#05070f", 1), (0.5, "#111a30", 1), (1, "#22304a", 1)])}"/>')
    glow(820, 240, 220, 220, "#e9ecd2", 0.25)
    circle(820, 240, 58, "#e9ecd2", 0)
    E('<circle cx="842" cy="226" r="52" fill="#0c1222" opacity="0.2"/>')
    rnd = random.Random(8)
    for _ in range(80):
        dot(rnd.uniform(0, 1080), rnd.uniform(0, 640), rnd.choice([1.2, 1.8, 2.5]), "#fff", rnd.uniform(0.3, 0.9))
    # three forest layers with fog between
    E('<g filter="url(#blur4)">')
    for k in range(22):
        pine(-30 + k * 52, 900, 200 + (k * 61) % 120, "#1a2838", True, 0, "#5d6e85")
    E("</g>")
    E('<rect x="0" y="780" width="1080" height="140" fill="#9aa8bd" opacity="0.12" filter="url(#blur14)"/>')
    for k in range(16):
        pine(-40 + k * 75 + (k % 2) * 20, 970, 330 + (k * 53) % 140, "#111c22", True, 3)
    E('<rect x="0" y="930" width="1080" height="110" fill="#c9d3e2" opacity="0.16" filter="url(#blur14)"/>')
    # someone standing at the edge of the forest
    fpoly([(580, 1040), (584, 975), (590, 958), (606, 958), (612, 975), (616, 1040)], "#05070b")
    circle(598, 948, 11, "#05070b", 0)
    dot(594, 946, 1.8, "#ffefa0"); dot(602, 946, 1.8, "#ffefa0")
    glow(598, 946, 16, 8, "#ffefa0", 0.5)
    # old fence behind the platform
    for k in range(24):
        x = k * 46
        rect(x, 1000, 10, 44, "#3a3026", 3)
    line("M 0 1012 L 1080 1012 M 0 1032 L 1080 1032", "#3a3026", 4)
    # catenary poles + wires (crows on the wire)
    for px_ in (330, 1050):
        tube([(px_, 1060), (px_, 380)], 16, "#2a2f38")
        tube([(px_ - 10, 420), (px_ - 260, 430)], 8, "#2a2f38")
    E('<path d="M -20 440 Q 400 470 1100 430" fill="none" stroke="#1a1e26" stroke-width="4"/>')
    E('<path d="M -20 470 Q 400 500 1100 460" fill="none" stroke="#1a1e26" stroke-width="3"/>')
    for bx in (520, 590, 640):
        by = 466 + (bx - 400) * 0.0 - 6
        E(f'<path d="M {bx-14} {by} Q {bx} {by-26} {bx+12} {by-8} L {bx+22} {by-12} L {bx+14} {by-2} Q {bx+4} {by+6} {bx-14} {by} Z" fill="#0b0b0e" stroke="#0b0b0e" stroke-width="2"/>')
    station_house()
    # platform surface
    fpoly([(0, 1040), (1080, 1040), (1080, 1920), (0, 1920)], lin([(0, "#cdd6e2", 1), (1, "#eef2f7", 1)]))
    fpoly([(0, 1040), (1080, 1040), (1080, 1100), (0, 1100)], "#9aa3ad")
    rect(0, 1100, VW, 16, "#f2c94c", 0, 0, 0.75)
    for k in range(10):
        x = rnd.uniform(0, 1080)
        E(f'<ellipse cx="{x:.0f}" cy="1108" rx="{rnd.uniform(30,70):.0f}" ry="12" fill="#eef2f7"/>')
    # footprints leading from the train doors into the forest
    for k in range(14):
        x = 240 + k * 52
        y = 1700 - k * 48
        E(f'<ellipse cx="{x + (k%2)*22}" cy="{y}" rx="{18-k*0.6:.1f}" ry="{8-k*0.25:.1f}" fill="#9fb0c4" opacity="0.8"/>')
    # snowdrifts
    for x, y, rx in ((60, 1280, 160), (1020, 1240, 140), (500, 1880, 260)):
        E(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*0.28:.0f}" fill="#f6f9fc" stroke="#c9d3e2" stroke-width="4"/>')
    # train
    if train:
        poly([(-20, 600), (310, 600), (310, 1180), (-20, 1180)], lin([(0, "#4a8a56", 1), (1, "#2f6038", 1)], 0, 0, 1, 0), 6)
        poly([(-20, 600), (310, 600), (310, 660), (-20, 660)], "#2f5f38", 5)
        fpoly([(-20, 596), (310, 596), (300, 584), (-10, 584)], "#eef3f8")
        rect(-20, 1000, 330, 36, "#c8323a", 5)
        text("ЭР2-1043", 22, 90, 1026, "#fff", 800)
        wc = nid("tw")
        defs.append(f'<clipPath id="{wc}"><rect x="14" y="688" width="140" height="186" rx="12"/></clipPath>')
        E(f'<g clip-path="url(#{wc})">')
        rect(14, 688, 140, 186, lin([(0, "#f6e2a6", 1), (1, "#d9b86a", 1)]), 0)
        rect(14, 688, 140, 40, "#e9eef5", 0, 0, 0.5)               # lamp strip
        rect(0, 820, 170, 80, "#8b3b2c", 4)                         # seat back behind him
        rider(84, 792, 0.62, dict(coat="#2f3a52", hat="ushanka", hatcol="#3a3d44", item=None,
                                  moustache="#4a3a2e", wrinkles=True, skin="#e0b896"), 1)
        E("</g>")
        E('<rect x="14" y="688" width="140" height="186" rx="12" fill="none" stroke="#1d1b22" stroke-width="6"/>')
        E('<path d="M 20 694 L 70 694 L 20 760 Z" fill="#ffffff" opacity="0.12"/>')
        glow(84, 760, 120, 110, "#ffe7a3", 0.18)
        if doors_open:
            rect(170, 690, 130, 310, "#f3d98b", 5)
            rect(170, 690, 22, 310, "#2f5f38", 0)
            rect(278, 690, 22, 310, "#2f5f38", 0)
            fpoly([(170, 1000), (300, 1000), (380, 1190), (110, 1190)], "#ffe7a3", 0.25)
        else:
            rect(170, 690, 130, 310, "#2f5f38", 5)
            line("M 235 690 L 235 1000", INK, 5)
        rect(-20, 1180, 330, 40, "#1b1d22", 0)
        rect(0, 616, 120, 34, "#141217", 4, 4)
        text("СОСН. БОР-2", 13, 60, 639, "#f2c94c", 800)
        circle(260, 636, 12, "#ffd36b", 4)
        glow(260, 636, 50, 50, "#ffd36b", 0.5)
        for k in range(10):
            fpoly([(-20 + k * 33, 1180), (-12 + k * 33, 1180), (-16 + k * 33, 1196 + (k * 5) % 14)], "#dfe9f5")
    # station sign on two poles
    tube([(430, 1150), (430, 520)], 14, "#3a3d44")
    tube([(1010, 1150), (1010, 520)], 14, "#3a3d44")
    poly([(400, 470), (1040, 470), (1040, 600), (400, 600)], lin([(0, "#3a72c8", 1), (1, "#244e94", 1)]), 7)
    rect(414, 484, 612, 102, "none", 0)
    E('<rect x="414" y="484" width="612" height="102" fill="none" stroke="#e9eef5" stroke-width="4"/>')
    text("СОСНОВЫЙ БОР-2", 56, 720, 556, "#fff", 800)
    fpoly([(400, 470), (1040, 470), (1020, 452), (420, 452)], "#eef3f8")
    for k in range(10):
        x = 420 + k * 62
        fpoly([(x, 600), (x + 10, 600), (x + 5, 616 + (k * 9) % 26)], "#dfe9f5")
    # big station clock showing 03:00 + digital board under it
    CX, CY, R = 520, 760, 84
    tube([(CX, 1330), (CX, CY + R)], 14, "#3a3d44")
    glow(CX, CY, 150, 150, "#fff2c0", 0.3)
    circle(CX, CY, R + 12, "#2a2d36", 7)
    circle(CX, CY, R, "#fbf8ee", 0)
    for k in range(60):
        a = math.radians(k * 6)
        l0 = R - (14 if k % 5 == 0 else 7)
        line(f"M {CX+math.sin(a)*l0:.1f} {CY-math.cos(a)*l0:.1f} L {CX+math.sin(a)*(R-3):.1f} {CY-math.cos(a)*(R-3):.1f}", INK, 4 if k % 5 == 0 else 1.8)
    for h in range(1, 13):
        a = math.radians(h * 30)
        text(str(h), 19, CX + math.sin(a) * (R - 30), CY - math.cos(a) * (R - 30) + 7, INK, 800)
    E(f'<path d="M {CX-7} {CY+8} L {CX+46} {CY} L {CX-7} {CY-8} Z" fill="{INK}"/>')      # hour hand -> 3
    E(f'<path d="M {CX-6} {CY+10} L {CX} {CY-R+12} L {CX+6} {CY+10} Z" fill="{INK}"/>')  # minute hand -> 12
    sa = math.radians((t * 6) % 360)
    line(f"M {CX-math.sin(sa)*14:.1f} {CY+math.cos(sa)*14:.1f} L {CX+math.sin(sa)*(R-8):.1f} {CY-math.cos(sa)*(R-8):.1f}", "#c8323a", 3)
    circle(CX, CY, 7, "#c8323a", 2)
    E(f'<path d="M {CX-R*0.7:.1f} {CY-R*0.45:.1f} A {R} {R} 0 0 1 {CX+R*0.1:.1f} {CY-R*0.85:.1f}" fill="none" stroke="#fff" stroke-width="7" opacity="0.5"/>')
    fpoly([(CX - 70, CY - R - 8), (CX + 70, CY - R - 8), (CX + 50, CY - R - 22), (CX - 50, CY - R - 22)], "#eef3f8")
    rect(CX - 80, CY + R + 26, 160, 64, "#0d0d10", 6, 8)
    text("03:00", 46, CX, CY + R + 76, "#ff4a3a", 800)
    glow(CX, CY + R + 58, 110, 40, "#ff4a3a", 0.35)
    # warning sign
    tube([(1000, 1500), (1000, 1290)], 8, "#3a3d44")
    poly([(930, 1230), (1070, 1230), (1070, 1300), (930, 1300)], "#f6f2e8", 5)
    text("ПЕРЕХОД", 18, 1000, 1258, "#c8323a", 800)
    text("ЗАПРЕЩЁН", 18, 1000, 1284, "#c8323a", 800)
    # lamp posts
    for lx in (120, 900):
        tube([(lx, 1520), (lx, 1190)], 14, "#2a2d36")
        poly([(lx - 32, 1170), (lx + 32, 1170), (lx + 22, 1196), (lx - 22, 1196)], "#2a2d36", 5)
        fpoly([(lx - 22, 1196), (lx + 22, 1196), (lx + 170, 1580), (lx - 170, 1580)], "#ffe7a3", 0.12)
        glow(lx, 1196, 60, 40, "#fff2c0", 0.8)
        glow(lx, 1580, 200, 46, "#ffe7a3", 0.35)
        fpoly([(lx - 34, 1170), (lx + 34, 1170), (lx + 28, 1160), (lx - 28, 1160)], "#eef3f8")
    # long shadows cast by the poles across the snow
    E('<g filter="url(#blur4)" opacity="0.14">')
    for x0, x1 in ((430, 330), (1010, 860), (560, 470)):
        fpoly([(x0 - 8, 1150), (x0 + 8, 1150), (x1 + 30, 1920), (x1 - 10, 1920)], "#3a4a66")
    E("</g>")
    # snow sparkle
    for _ in range(160):
        x, y = rnd.uniform(0, 1080), rnd.uniform(1120, 1920)
        dot(x, y, rnd.choice([1.2, 1.6, 2.2]), "#ffffff", rnd.uniform(0.4, 0.95))
    # wet patches reflecting the lamps
    for lx in (120, 900):
        E(f'<ellipse cx="{lx+40}" cy="1700" rx="110" ry="22" fill="#7d8da2" opacity="0.5"/>')
        E(f'<rect x="{lx+30}" y="1690" width="18" height="36" fill="#ffe7a3" opacity="0.35"/>')
    # bench + bin
    park_bench(770, 1480, 1.0)
    trash_bin(1000, 1625, 0.95, "#3f7a4a", seed=5, snow=True)
    # falling snow
    for i in range(110):
        x, y = rnd.uniform(0, 1080), rnd.uniform(0, 1920)
        yy = (y + t * 80) % 1920
        dot(x, yy, rnd.choice([2.5, 3.5, 4.5]), "#fff", rnd.uniform(0.35, 0.75))
    E('<g filter="url(#blur10)">')
    for lx in (120, 900):
        E(f'<ellipse cx="{lx}" cy="1186" rx="40" ry="22" fill="#fff6d6" opacity="0.9"/>')
    E('<rect x="14" y="688" width="140" height="186" fill="#ffe7a3" opacity="0.12"/>')
    E('<rect x="170" y="690" width="130" height="310" fill="#ffe7a3" opacity="0.35"/>')
    E('<circle cx="820" cy="240" r="90" fill="#e9ecd2" opacity="0.35"/>')
    E("</g>")
    finish(0.06)


def render(fn, name, **kw):
    prims.reset()
    fn(**kw)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{VW}" height="{VH}" viewBox="0 0 {VW} {VH}">'
           f'<defs>{"".join(defs)}</defs>' + "".join(out) + "</svg>")
    open(f"/home/claude/{name}.svg", "w").write(svg)
    subprocess.run(["rsvg-convert", "-w", str(VW), f"/home/claude/{name}.svg", "-o", f"/home/claude/{name}.png"], check=True)


if __name__ == "__main__":
    render(wagon, "bg_vagon")
    render(tambour, "bg_tambur")
    render(cabin, "bg_kabina")
    render(platform, "bg_platforma")
