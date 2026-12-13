#!/usr/bin/env python3
# Character sheet "Свидетель · герои" redrawn in the reference short's style:
# flat fills, one thick near-black outline, a single cel-shade side, small-pupil eyes.
import math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

W, H = 2700, 1519
GROUND = 1312
INK = "#1d1b22"
DETAIL = [False]
DETAIL_DEFS = ('<pattern id="cloth" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M 0 7 L 7 0" stroke="#000" stroke-opacity="0.09" stroke-width="1.4"/><circle cx="2" cy="2" r="0.8" fill="#fff" fill-opacity="0.10"/></pattern>'
                '<linearGradient id="toplight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.16"/><stop offset="0.45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.22"/></linearGradient>')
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
    if DETAIL[0]:
        # fabric grain, top light, bottom occlusion, soft rim
        E(f'<g clip-path="url(#{cid})"><rect x="0" y="0" width="{W}" height="{H}" fill="url(#cloth)"/>'
          f'<path d="{d}" fill="url(#toplight)"/>'
          f'<path d="{d}" fill="none" stroke="#ffffff" stroke-opacity="0.22" stroke-width="10" transform="translate(-4,-3)"/></g>')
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
        E(f'<g mask="url(#{mid})"><path d="{d}" transform="translate({dx:.1f},{dy:.1f})" fill="none" stroke="{shade}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/>'
          + (f'<path d="{d}" transform="translate({-w*0.28:.1f},0)" fill="none" stroke="#ffffff" stroke-opacity="0.22" stroke-width="{w*0.22:.1f}" stroke-linecap="{cap}" stroke-linejoin="round"/>'
             f'<path d="{d}" fill="none" stroke="url(#cloth)" stroke-width="{w}" stroke-linecap="{cap}"/>' if DETAIL[0] else "") + '</g>')
        if DETAIL[0] and len(p) == 3:  # crease at the joint
            jx, jy = p[1]
            E(f'<path d="M {jx-w*0.3:.1f} {jy-3:.1f} q {w*0.3:.1f} 7 {w*0.55:.1f} -2 M {jx-w*0.2:.1f} {jy+6:.1f} q {w*0.25:.1f} 5 {w*0.45:.1f} -1" fill="none" stroke="{shade}" stroke-width="3" stroke-linecap="round"/>')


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




def reset():
    out.clear(); defs.clear(); _id[0] = 0
