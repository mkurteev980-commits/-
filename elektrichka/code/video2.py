#!/usr/bin/env python3
# «Последняя электричка. Часть 1» — vertical 1080x1920.
import math, sys, os, random, subprocess
sys.path.insert(0, "/home/claude")
import prims
from prims import E, defs, out, nid, line, dot, circle, INK
import rig, rig2, bgs2
from video import (label, text_w, plaque, bubble, card, big_x, big_check, subtitle, snow, vignette, cam, RED, SC)

VW, VH, FPS = 1080, 1920, 25
CAST = {c.key: c for c in rig2.make_cast()}
YOU, CTRL, DED, IRA, MASH = (CAST[k] for k in ("you", "ctrl", "ded", "ira", "mash"))


def P2(ch, **kw):
    P = rig2.base_pose2(ch)
    P.update(kw)
    return P


def mv(ch, fn, t, D=99, **kw):
    P = rig2.base_pose2(ch)
    m = fn(ch, t, D)
    for k, v in m.items():
        if k in P or k in ("kL", "kR"):
            P[k] = v
    P.update(kw)
    return P


def put(ch, X, Y, s, P, flip=False):
    f = -s if flip else s
    E(f'<g transform="translate({X:.1f},{Y:.1f}) scale({f:.3f},{s:.3f}) translate({-ch.cx},{-prims.GROUND})">')
    rig2.draw_char2(ch, P)
    E("</g>")


def zoom(fn, t, cx, cy, z):
    E(f'<g transform="translate(540,960) scale({z:.3f}) translate({-cx},{-cy})">')
    fn(t)
    E("</g>")


def blink_at(t, t0):
    return max(0.0, 1 - abs(t - t0) / 0.08)


# ------------------------------------------------------------------ scenes
def s_wake(t):
    bgs2.wagon(t)
    g = math.sin(t * 2.2) if t > 0.6 else 0
    P = P2(YOU, gx=g, gy=0, wide=1.0 if t > 1.6 else 0, blink=blink_at(t, 0.4) + blink_at(t, 0.7),
           mouth="o" if t > 1.6 else "line", hdx=4 * g, tilt=3 * g)
    put(YOU, 540, 2420, 2.05, P)


def s_stare(t):
    E('<g filter="url(#blur6)">'); bgs2.wagon(t); E("</g>")
    E('<rect x="0" y="0" width="1080" height="1920" fill="#000" opacity="0.35"/>')
    z = 4.2 + t * 0.25
    bgs2.rider(540, 980, z, dict(coat="#3f4a3a", hat="ushanka", hatcol="#5a4a3a", item="paper",
                                  moustache="#5a4a3a", wrinkles=True), 0)
    bgs2.rider(250, 1320, 2.2, dict(coat="#7a2f3a", hat="kerchief", hatcol="#4a5fa0", item="basket", wrinkles=True,
                                    skin="#e2b897", glasses=True), 1)
    bgs2.rider(850, 1340, 2.1, dict(coat="#5a5f66", hat="knit", hatcol="#c8323a", scarf="#e2b33d", item="bag",
                                    itemcol="#2f63b8", skin="#efc8a6"), -1)


def s_cabin(t):
    bgs2.cabin(t * 0.7)
    if t > 0.8:
        bubble(130, 300, 820, 170, "«Следующая — Сосновый Бор-2.\nДвери откроются один раз»", 36, who="МАШИНИСТ")


def s_poster(t):
    z = 1.0 + 1.6 * bgs2_ease(min(1, t / 1.6))
    zoom(bgs2.tambour, t, lerp(540, 394, min(1, t / 1.6)), lerp(960, 1220, min(1, t / 1.6)), z)


def s_jacket(t):
    bgs2.tambour(t)
    P = P2(YOU, gy=1.0, gx=0.2, hdy=8, tilt=8, wide=1.0, mouth="o", L=(-40, 880, 1), kL="open")
    put(YOU, 540, 2300, 1.85, P)


def s_ctrl_walk(t):
    bgs2.wagon(t)
    k = min(1, t / 3.6)
    s = 0.42 + 0.8 * k
    y = 1240 + 640 * k
    P = mv(CTRL, rig.mv_walk, t, mouth=None, gx=0, gy=0)
    put(CTRL, 540, y, s, P)


def s_ded(t):
    E('<g filter="url(#blur6)">'); bgs2.wagon(t); E("</g>")
    E('<rect x="0" y="0" width="1080" height="1920" fill="#000" opacity="0.3"/>')
    P = P2(DED, mouth="talk", talk=abs(math.sin(t * 9)), gx=1.0, gy=0, tilt=-6, hdx=-6,
           R=(40, 600, -1), kR="point")
    put(DED, 470, 2650, 2.35, P)
    if t > 0.5:
        bubble(560, 330, 470, 150, "«Знаешь правила?\nТогда слушай»", 36, who="ДЕД МИХАЛЫЧ")


# ----- rule mini scenes
def mini_ticket(x, y, w, h):
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#a7ab93"/>')
    put(CTRL, x + 560, y + h + 260, 0.62, P2(CTRL, R=(40, 800, 1), gx=-0.8))
    put(YOU, x + 250, y + h + 240, 0.62, P2(YOU, R=(110, 800, -1), kR="open", gx=0.9))
    E(f'<g transform="translate({x+400},{y+150}) rotate(-8)">')
    E('<rect x="-40" y="-24" width="80" height="48" fill="#f1ede0" stroke="#1d1b22" stroke-width="4"/>')
    label("БИЛЕТ", 16, 0, 6, INK, 800)
    E("</g>")
    big_x(x + w - 90, y + h / 2)


def mini_with_ded(x, y, w, h):
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#a7ab93"/>')
    put(DED, x + 230, y + h + 270, 0.6, P2(DED, gx=0.6))
    put(YOU, x + 460, y + h + 240, 0.6, P2(YOU, gx=-0.8, mouth="talk", talk=0.5))
    bubble(x + 530, y + 30, 330, 100, "«Я с дедом»", 32)
    big_check(x + w - 90, y + h - 80)


def mini_ira_eyes(x, y, w, h):
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#4d5a6e"/>')
    put(IRA, x + 300, y + h + 420, 0.95, P2(IRA, gx=0, gy=0))
    put(YOU, x + 640, y + h + 330, 0.8, P2(YOU, gx=-1, wide=1, mouth="o"))
    big_x(x + w - 90, y + h / 2)


def mini_window(x, y, w, h):
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0e1424"/>')
    for k in range(9):
        bgs2.pine(x + 40 + k * 110, y + h - 10, 140 + (k % 3) * 40, "#16222a", True, 0, "#6d7a8a")
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#d9d6c4" stroke-width="20"/>')
    put(YOU, x + 300, y + h + 330, 0.8, P2(YOU, gx=-1, gy=-0.2, hdx=-6))
    big_check(x + w - 90, y + h - 80)


def mini_platform(x, y, w, h):
    E(f'<g transform="translate({x},{y}) scale(0.87) translate(0,-560)">')
    bgs2.platform(0.5)
    E("</g>")
    big_x(x + w - 90, y + h / 2)


def mini_rail(x, y, w, h):
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#a7ab93"/>')
    prims.tube([(x + 120, y + 60), (x + w - 160, y + 60)], 16, "#d3d6db")
    put(YOU, x + 380, y + h + 330, 0.8, P2(YOU, L=(-20, 520, -1), R=(20, 520, -1), kL="fist", kR="fist", gx=0, gy=-0.5))
    big_check(x + w - 90, y + h - 80)


def rule_screen(t, n, tb, ib, tg, ig, good_at=1.6):
    E('<rect x="0" y="0" width="1080" height="1920" fill="#141a2b"/>')
    E('<circle cx="540" cy="900" r="700" fill="#1b2236"/>')
    snow(t, 40, 31, op=0.35)
    k = bgs2_ease(min(1, t * 3))
    w = text_w(f"ПРАВИЛО {n}", 54, 800) + 80
    E(f'<g transform="translate(540,170) scale({0.6+0.4*k:.2f}) translate(-540,-170)">')
    E(f'<rect x="{540-w/2:.0f}" y="125" width="{w:.0f}" height="92" rx="24" fill="#f2c94c" stroke="#1d1b22" stroke-width="7"/>')
    label(f"ПРАВИЛО {n}", 54, 540, 190, "#141217", 800)
    E("</g>")
    card(70, 270, 940, 440, False, tb, ib)
    if t > good_at:
        card(70, 1270, 940, 440, True, tg, ig)


def s_platform(t):
    bgs2.platform(t)
    if t > 2.4:
        P = mv(CTRL, rig.mv_wave, t, mouth=None, gx=-0.6, gy=0)
        put(CTRL, 760, 1640, 0.62, P)


def s_log(t):
    z = 1.0 + 1.0 * bgs2_ease(min(1, t / 1.4))
    zoom(bgs2.cabin, t * 0.5, lerp(540, 560, min(1, t / 1.4)), lerp(960, 1440, min(1, t / 1.4)), z)


def s_choice(t):
    E('<rect x="0" y="0" width="1080" height="1920" fill="#141a2b"/>')
    E('<circle cx="540" cy="900" r="700" fill="#1b2236"/>')
    snow(t, 40, 41, op=0.35)
    label("ЧТО ТЫ СДЕЛАЕШЬ?", 66, 540, 220, "#fff", 800, stroke=14)

    def opt(y, letter, title, col, inner):
        E(f'<rect x="70" y="{y}" width="940" height="440" rx="26" fill="#1c2132" stroke="{col}" stroke-width="7"/>')
        circle(150, y + 80, 52, col, 6)
        label(letter, 64, 150, y + 104, "#141217", 800)
        label(title, 40, 600, y + 100, "#fff", 800)
        cid = nid("o")
        defs.append(f'<clipPath id="{cid}"><rect x="80" y="{y+150}" width="920" height="280" rx="18"/></clipPath>')
        E(f'<g clip-path="url(#{cid})">')
        inner(80, y + 150)
        E("</g>")

    def go_out(x, y):
        E(f'<g transform="translate({x},{y}) scale(0.86) translate(0,-760)">')
        bgs2.platform(0.3)
        E("</g>")
        put(YOU, x + 640, y + 640, 0.75, P2(YOU, gx=-1))

    def to_cab(x, y):
        E(f'<g transform="translate({x},{y}) scale(0.86) translate(0,-330)">')
        bgs2.tambour(0.2)
        E("</g>")
        put(YOU, x + 300, y + 640, 0.75, mv(YOU, rig.mv_walk, 0.4))

    opt(380, "А", "ВЫЙТИ НА ПЛАТФОРМУ", "#5b8ff0", go_out)
    opt(900, "Б", "БЕЖАТЬ К МАШИНИСТУ", "#e3b23c", to_cab)
    left = max(0, 5 - int(t))
    circle(540, 1520, 70, "#141217", 7)
    frac = min(1, t % 1.0) if t < 5 else 1
    E(f'<circle cx="540" cy="1520" r="70" fill="none" stroke="#e5484d" stroke-width="10" stroke-dasharray="{440*(1-frac):.0f} 440" transform="rotate(-90 540 1520)"/>')
    label(str(left), 70, 540, 1546, "#fff", 800)
    label("ПИШИ В КОММЕНТАХ: А ИЛИ Б", 40, 540, 1700, "#f2c94c", 800, stroke=12)
    label("ЧАСТЬ 2 — ПО ВАШЕМУ ВЫБОРУ", 30, 540, 1760, "#c9cbd6", 800)


def lerp(a, b, t):
    return a + (b - a) * t


def bgs2_ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ timeline
TL = [
    SC(2.3, s_wake, "ВАГОН 7 · 02:58",
       [(0.0, 2.3, "ТЫ ПРОСНУЛСЯ В ПОСЛЕДНЕЙ ЭЛЕКТРИЧКЕ.", {"ПОСЛЕДНЕЙ"})]),
    SC(3.2, s_stare, "ВАГОН 7",
       [(0.1, 1.6, "ВСЕ ПАССАЖИРЫ СПЯТ —", {}), (1.6, 3.2, "С ОТКРЫТЫМИ ГЛАЗАМИ.", {"ГЛАЗАМИ."})]),
    SC(3.05, s_cabin, "КАБИНА · 87 КМ/Ч",
       [(0.2, 1.5, "МАШИНИСТ ОБЪЯВЛЯЕТ СТАНЦИЮ,", {}), (1.5, 3.05, "КОТОРОЙ НЕТ НА СХЕМЕ.", {"НЕТ"})]),
    SC(3.95, s_poster, "ТАМБУР",
       [(0.1, 1.75, "В ТАМБУРЕ — ОБЪЯВЛЕНИЕ.", {}), (1.75, 3.95, "ПРОПАЛ ПАРЕНЬ В ОРАНЖЕВОЙ КУРТКЕ.", {"ПРОПАЛ"})]),
    SC(1.25, s_jacket, "ТАМБУР",
       [(0.0, 1.25, "КАК У ТЕБЯ.", {"ТЕБЯ."})]),
    SC(3.25, s_ctrl_walk, "ВАГОН 7 · 02:59",
       [(0.0, 1.95, "ИЗ 8 ВАГОНА ИДЁТ КОНТРОЛЁР.", {}), (1.95, 3.25, "ОНА НЕ МОРГАЕТ.", {"НЕ", "МОРГАЕТ."})]),
    SC(2.9, s_ded, None,
       [(0.1, 1.65, "ДЕД С ГРИБАМИ ШЕПЧЕТ:", {}), (1.65, 2.9, "«ЗНАЕШЬ ПРАВИЛА?»", {})]),
    SC(6.1, lambda t: rule_screen(t, 1, "ПОКАЗАТЬ БИЛЕТ", mini_ticket, "СКАЗАТЬ «Я С ДЕДОМ»", mini_with_ded, 4.6), None,
       [(0.15, 1.3, "ПРАВИЛО ПЕРВОЕ.", {}), (1.3, 2.9, "НЕ ПОКАЗЫВАЙ ЕЙ БИЛЕТ.", {"НЕ"}),
        (2.9, 4.7, "ОНА КОМПОСТИРУЕТ НЕ БИЛЕТ.", {}), (4.7, 6.1, "СКАЖИ, ЧТО ТЫ С ДЕДОМ.", {"ДЕДОМ."})]),
    SC(6.0, lambda t: rule_screen(t, 2, "СМОТРЕТЬ ИРЕ В ГЛАЗА", mini_ira_eyes, "СМОТРЕТЬ В ОКНО", mini_window, 4.5), None,
       [(0.15, 1.25, "ПРАВИЛО ВТОРОЕ.", {}), (1.25, 2.95, "ДЕВУШКА С ГИТАРОЙ НЕ СПИТ.", {"НЕ"}),
        (2.95, 4.6, "ОНА ЖДЁТ, КОГДА ТЫ МОРГНЁШЬ.", {"МОРГНЁШЬ."}), (4.6, 6.0, "СМОТРИ ТОЛЬКО В ОКНО.", {})]),
    SC(6.6, lambda t: rule_screen(t, 3, "ВЫЙТИ НА СОСНОВОМ БОРУ-2", mini_platform, "ДЕРЖАТЬСЯ ЗА ПОРУЧЕНЬ", mini_rail, 4.2), None,
       [(0.2, 1.35, "ПРАВИЛО ТРЕТЬЕ.", {}), (1.35, 3.3, "ДВЕРИ ОТКРОЮТСЯ В 03:00.", {"03:00."}),
        (3.3, 4.2, "НЕ ВЫХОДИ.", {"НЕ"}), (4.2, 6.6, "ДЕРЖИСЬ ЗА ПОРУЧЕНЬ ДО 03:01.", {})]),
    SC(5.0, s_platform, "СОСНОВЫЙ БОР-2 · 03:00",
       [(0.3, 1.35, "03:00.", {"03:00."}), (1.35, 2.55, "ДВЕРИ ОТКРЫЛИСЬ.", {}),
        (2.55, 4.1, "КОНТРОЛЁР УЖЕ НА ПЛАТФОРМЕ.", {}), (4.1, 5.0, "МАШЕТ ТЕБЕ.", {"ТЕБЕ."})]),
    SC(3.9, s_log, "ЖУРНАЛ МАШИНИСТА",
       [(0.2, 1.65, "А В ЖУРНАЛЕ МАШИНИСТА:", {}), (1.65, 3.9, "«НЕ ПУСКАТЬ ПАРНЯ В ОРАНЖЕВОЙ КУРТКЕ»", {"НЕ", "ПУСКАТЬ"})]),
    SC(6.0, s_choice, None, []),
]
TOTAL = sum(s["d"] for s in TL)


def frame(gt):
    prims.reset()
    prims.DETAIL[0] = True
    defs.append(prims.DETAIL_DEFS)
    defs.append('<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
                '<stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>')
    acc = 0
    for sc in TL:
        if gt < acc + sc["d"] or sc is TL[-1]:
            t = gt - acc
            E(cam(min(1, t / sc["d"]), 1.0, 1.04))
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


if __name__ == "__main__":
    mode = sys.argv[1]
    os.makedirs("/home/claude/v2f", exist_ok=True)
    if mode == "stills":
        acc = 0
        for i, sc in enumerate(TL):
            open(f"/home/claude/v2f/s_{i:02d}.svg", "w").write(frame(acc + sc["d"] * 0.75))
            subprocess.run(["rsvg-convert", "-w", "432", f"/home/claude/v2f/s_{i:02d}.svg", "-o", f"/home/claude/v2f/s_{i:02d}.png"], check=True)
            acc += sc["d"]
        print("total", TOTAL)
    else:
        a, b = int(sys.argv[2]), int(sys.argv[3])
        for n in range(a, b):
            if os.path.exists(f"/home/claude/v2f/f_{n:05d}.png"):
                continue
            p = f"/home/claude/v2f/f_{n:05d}.svg"
            open(p, "w").write(frame(n / FPS))
            subprocess.run(["rsvg-convert", "-w", str(VW), "-h", str(VH), p, "-o", f"/home/claude/v2f/f_{n:05d}.png"], check=True)
            os.remove(p)
