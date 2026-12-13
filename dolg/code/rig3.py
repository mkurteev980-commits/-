# «Долг» — новый каст на том же IK-риге (rig2.draw_char2)
import sys, math
sys.path.insert(0,"/home/claude")
import prims
from prims import *
from rig import Char
from rig2 import draw_char2, base_pose2

# ---------------- ТЫ — Дима, 14, жёлтое худи
def dima_torso(cx):
    o,o2="#d9a62e","#b3851c"
    d=f"M {cx-64} 792 Q {cx-66} 760 {cx-34} 756 L {cx+34} 756 Q {cx+66} 760 {cx+64} 792 L {cx+66} 1012 L {cx-66} 1012 Z"
    shaded(d,o,f"M {cx+22} 700 L {cx+100} 700 L {cx+100} 1040 L {cx+18} 1040 Z",o2)
    shape(f"M {cx-44} 900 L {cx+44} 900 L {cx+50} 970 L {cx-50} 970 Z",o2,4)   # kangaroo pocket
    line(f"M {cx-14} 770 L {cx-18} 850",INK,4); line(f"M {cx+14} 770 L {cx+18} 850",INK,4)  # strings
    dot(cx-18,852,5,"#f2f0ea"); dot(cx+18,852,5,"#f2f0ea")
    shape(f"M {cx-68} 996 L {cx+68} 996 L {cx+68} 1024 L {cx-68} 1024 Z",o2,5)
def dima_collar(cx):
    shape(f"M {cx-60} 760 Q {cx-70} 720 {cx-40} 712 L {cx+40} 712 Q {cx+70} 720 {cx+60} 760 Q {cx} 790 {cx-60} 760 Z","#c4931f",5)  # hood behind neck
def dima_head(cx,top,P):
    # messy dark hair
    shape(f"M {cx-50} {top+40} Q {cx-62} {top-30} {cx} {top-36} Q {cx+62} {top-30} {cx+52} {top+40} L {cx+40} {top+14} L {cx+20} {top+24} L {cx} {top+8} L {cx-22} {top+24} L {cx-40} {top+12} Z","#2e2320")
    for dx,dy in ((-34,-18),(-10,-30),(14,-30),(36,-18)):
        circle(cx+dx,top+dy,16,"#2e2320",0)

# ---------------- ПАПА — Сергей, 42
def papa_torso(cx):
    b,b2="#5a6b7d","#465566"
    d=f"M {cx-96} 712 Q {cx-100} 670 {cx-60} 664 L {cx+60} 664 Q {cx+100} 670 {cx+96} 712 L {cx+100} 1000 L {cx-100} 1000 Z"
    shaded(d,b,f"M {cx+36} 610 L {cx+150} 610 L {cx+150} 1040 L {cx+30} 1040 Z",b2)
    shape(f"M {cx-26} 664 L {cx+26} 664 L {cx+20} 1000 L {cx-20} 1000 Z","#8c8f86",4)  # sweater under open jacket
    for y in range(700,1000,26): line(f"M {cx-20} {y} L {cx+20} {y}","#7a7d74",3)
    for s in (-1,1):
        shape(f"M {cx+s*70} 860 L {cx+s*30} 860 L {cx+s*30} 900 L {cx+s*70} 900 Z",b2,4)
    shape(f"M {cx-104} 990 L {cx+104} 990 L {cx+104} 1016 L {cx-104} 1016 Z","#3a3530",5)
def papa_collar(cx):
    shape(f"M {cx-50} 650 L {cx-26} 664 L {cx-8} 720 L {cx-62} 690 Z","#465566",5)
    shape(f"M {cx+50} 650 L {cx+26} 664 L {cx+8} 720 L {cx+62} 690 Z","#465566",5)
def papa_head(cx,top,P):
    shape(f"M {cx-56} {top+50} Q {cx-60} {top+4} {cx-34} {top-6} L {cx-20} {top+12} Q {cx-40} {top+20} {cx-46} {top+52} Z","#5b4a40",4)
    shape(f"M {cx+56} {top+50} Q {cx+60} {top+4} {cx+34} {top-6} L {cx+20} {top+12} Q {cx+40} {top+20} {cx+46} {top+52} Z","#5b4a40",4)
    line(f"M {cx-30} {top+4} Q {cx} {top-8} {cx+30} {top+4}","#5b4a40",6)

# ---------------- КОЛЛЕКТОР «ШРАМ» — большой, лысый
def big_torso(cx):
    b,b2="#26242a","#18171b"
    d=f"M {cx-120} 712 Q {cx-126} 662 {cx-74} 654 L {cx+74} 654 Q {cx+126} 662 {cx+120} 712 L {cx+116} 1000 L {cx-116} 1000 Z"
    shaded(d,b,f"M {cx+44} 600 L {cx+170} 600 L {cx+170} 1040 L {cx+38} 1040 Z",b2)
    shape(f"M {cx-34} 654 L {cx+34} 654 L {cx+24} 1000 L {cx-24} 1000 Z","#3b3a40",4)   # black tee
    line(f"M {cx-30} 664 Q {cx} 730 {cx+30} 664","#e2b33d",7)  # gold chain
    line(f"M {cx-30} 664 Q {cx} 730 {cx+30} 664","#a8801f",2)
    for s in (-1,1):
        line(f"M {cx+s*34} 660 L {cx+s*30} 1000",INK,5)
        E(f'<path d="M {cx+s*90} 760 L {cx+s*60} 800" stroke="#4a4850" stroke-width="5"/>')  # leather highlight seam
    line(f"M {cx+26} 700 L {cx+26} 1000","#6b6a70",3)  # zipper
    shape(f"M {cx-118} 990 L {cx+118} 990 L {cx+118} 1018 L {cx-118} 1018 Z","#18171b",5)
def big_collar(cx):
    shape(f"M {cx-64} 640 L {cx-30} 656 L {cx-20} 700 L {cx-76} 680 Z","#2f2d33",5)
    shape(f"M {cx+64} 640 L {cx+30} 656 L {cx+20} 700 L {cx+76} 680 Z","#2f2d33",5)
def big_head(cx,top,P):
    E(f'<path d="M {cx-30} {top+10} Q {cx} {top-4} {cx+30} {top+10}" stroke="#ffffff" stroke-width="6" opacity="0.25" fill="none"/>')  # bald shine
    line(f"M {cx+30} {top+30} L {cx+46} {top+80}","#a04a3c",7)   # scar
    for k in range(3): line(f"M {cx+24+k*7} {top+44+k*12} L {cx+38+k*7} {top+40+k*12}","#b8705e",3)

# ---------------- КОЛЛЕКТОР «ТОЩИЙ» — кепка, телефон
def thin_torso(cx):
    b,b2="#33302c","#24221f"
    d=f"M {cx-74} 790 Q {cx-76} 756 {cx-44} 750 L {cx+44} 750 Q {cx+76} 756 {cx+74} 790 L {cx+78} 1010 L {cx-78} 1010 Z"
    shaded(d,b,f"M {cx+24} 700 L {cx+110} 700 L {cx+110} 1040 L {cx+20} 1040 Z",b2)
    shape(f"M {cx-22} 752 L {cx+22} 752 L {cx+16} 1010 L {cx-16} 1010 Z","#6e7a5a",4)   # khaki tee
    for y in (820,880,940): line(f"M {cx-70} {y} L {cx-26} {y+4}","#45413c",3)
    shape(f"M {cx-80} 996 L {cx+80} 996 L {cx+80} 1022 L {cx-80} 1022 Z","#24221f",5)
def thin_collar(cx):
    shape(f"M {cx-44} 740 L {cx-22} 752 L {cx-14} 790 L {cx-56} 776 Z","#3d3a35",5)
    shape(f"M {cx+44} 740 L {cx+22} 752 L {cx+14} 790 L {cx+56} 776 Z","#3d3a35",5)
def thin_head(cx,top,P):
    shape(f"M {cx-54} {top+20} Q {cx-58} {top-34} {cx} {top-38} Q {cx+58} {top-34} {cx+54} {top+20} Z","#3c3a42")   # flat cap
    shape(f"M {cx-56} {top+12} Q {cx+20} {top+4} {cx+86} {top+22} Q {cx+40} {top+34} {cx-56} {top+26} Z","#2c2a31",5)
    line(f"M {cx-40} {top-14} Q {cx} {top-24} {cx+40} {top-14}","#2c2a31",3)
    sc=thin.hw/132; my=top+(82+46)*sc
    line(f"M {cx+18*sc} {my-8*sc} L {cx+56*sc} {my}","#e8d8b0",5)  # toothpick
def thin_props(h,P):
    x,y,a,s=h["R"]
    E(f'<g transform="translate({x:.1f},{y:.1f}) rotate({a-90:.1f})">')
    E('<rect x="-20" y="-50" width="40" height="76" rx="7" fill="#15161a" stroke="#1d1b22" stroke-width="5"/>')
    E('<rect x="-15" y="-44" width="30" height="60" rx="3" fill="#7fb3ff" opacity="0.85"/>')
    E('</g>')

# ---------------- МАМА — Оля, медсестра
def mama_back(cx):
    shape(f"M {cx-54} 660 Q {cx-70} 760 {cx-50} 800 L {cx+50} 800 Q {cx+70} 760 {cx+54} 660 Z","#6b4430")  # ponytail/hair behind
def mama_torso(cx):
    b,b2="#4d8fa3","#3a7385"
    d=f"M {cx-74} 790 Q {cx-76} 756 {cx-44} 750 L {cx+44} 750 Q {cx+76} 756 {cx+74} 790 L {cx+78} 1010 L {cx-78} 1010 Z"
    shaded(d,b,f"M {cx+24} 700 L {cx+110} 700 L {cx+110} 1040 L {cx+20} 1040 Z",b2)
    shape(f"M {cx-30} 752 L {cx+30} 752 L {cx} 800 Z","#ecc8a8",4)
    shape(f"M {cx-60} 860 L {cx-20} 860 L {cx-20} 900 L {cx-60} 900 Z",b2,4)
    E(f'<rect x="{cx+18}" y="830" width="44" height="22" rx="3" fill="#f3f1ea" stroke="{INK}" stroke-width="3"/>')  # badge
    line(f"M {cx+40} 838 L {cx+40} 846","#d23c3c",3); line(f"M {cx+36} 842 L {cx+44} 842","#d23c3c",3)
    shape(f"M {cx-80} 996 L {cx+80} 996 L {cx+80} 1022 L {cx-80} 1022 Z",b2,5)
def mama_head(cx,top,P):
    shape(f"M {cx-52} {top+46} Q {cx-60} {top-30} {cx} {top-32} Q {cx+60} {top-30} {cx+52} {top+46} L {cx+38} {top+12} Q {cx} {top-4} {cx-38} {top+12} Z","#6b4430")
    line(f"M {cx-6} {top-28} Q {cx+10} {top} {cx+36} {top+12}","#55351f",3)

def mk(key,name,col,cx,**kw):
    c=Char(); c.key=key; c.name=name; c.col=col; c.cx=cx
    for k,v in kw.items(): setattr(c,k,v)
    return c
def make_cast():
    global thin
    C=[]
    C.append(mk("dima","ТЫ · ДИМА, 14","#d9a62e",330,skin="#ecc29c",sk2="#d1a27c",sleeve="#d9a62e",sleeve2="#b3851c",
        pants="#3d5170",pants2="#2f3f58",hipy=1012,hipdx=24,legw=42,ankle=(30,1290),shoe=("#f2f2f0","#22252b",True),
        shy=786,shdx=62,ua=106,fa=100,aw=40,hs=0.9,cuff="#b3851c",cuff2="#99701a",neck=(14,730,760),htop=614,hw=92,hh=118,
        face=dict(mouth="o",brow="worried",brow_c="#2e2320",blush=True,iris="#6b4a2e"),
        base=dict(L=(-74,1004,1),R=(74,1004,1),gx=0.5,gy=0),torso=dima_torso,collar=dima_collar,head_over=dima_head))
    C.append(mk("papa","ПАПА · СЕРГЕЙ","#7f9bb8",870,skin="#e0b391",sk2="#c4926f",sleeve="#5a6b7d",sleeve2="#465566",
        pants="#3a3d44",pants2="#2b2d33",hipy=1006,hipdx=36,legw=54,ankle=(42,1290),shoe=("#3b2e25","#1d1712",False),
        shy=702,shdx=92,ua=134,fa=118,aw=50,hs=1.0,neck=(20,622,664),htop=512,hw=104,hh=124,
        face=dict(lid=0.4,stubble=True,bags=True,brow="worried",brow_c="#4a3a30",mouth="sad",iris="#6b4a2e"),
        base=dict(L=(-60,940,1),R=(70,980,1),kR="fist",gx=-0.7,gy=0.7),torso=papa_torso,collar=papa_collar,head_over=papa_head))
    C.append(mk("big","«ШРАМ»","#d23c3c",1410,skin="#d9a582",sk2="#bb8664",sleeve="#26242a",sleeve2="#18171b",
        pants="#2b2a30",pants2="#1e1d22",hipy=1000,hipdx=40,legw=62,ankle=(46,1290),shoe=("#141317","#0a0a0c",False),
        shy=690,shdx=116,ua=140,fa=124,aw=62,hs=1.1,neck=(28,612,656),htop=500,hw=112,hh=126,
        face=dict(lid=0.45,stubble=True,brow="angry",mouth="line",iris="#5d6f7a"),
        base=dict(L=(-90,960,1),R=(90,960,1),gx=-0.4,gy=0),torso=big_torso,collar=big_collar,head_over=big_head))
    thin=mk("thin","«ТОЩИЙ»","#e0a43a",1930,skin="#e6bd9a",sk2="#c99b78",sleeve="#33302c",sleeve2="#24221f",
        pants="#2f3640",pants2="#232931",hipy=1016,hipdx=24,legw=40,ankle=(30,1290),shoe=("#e8e6e0","#22252b",True),
        shy=780,shdx=70,ua=110,fa=104,aw=36,hs=0.9,neck=(14,722,752),htop=606,hw=88,hh=118,
        face=dict(lid=0.4,brow="angry",brow_c="#3a2a22",mouth="smirk",iris="#7d9aa8"),
        base=dict(L=(-70,1000,1),R=(40,880,-1),kR="fist",gx=-0.6,gy=0),torso=thin_torso,collar=thin_collar,head_over=thin_head,props=thin_props)
    C.append(thin)
    C.append(mk("mama","МАМА · ОЛЯ","#4d8fa3",2400,skin="#ecc8a8",sk2="#d1a688",sleeve="#4d8fa3",sleeve2="#3a7385",
        pants="#4d8fa3",pants2="#3a7385",hipy=1010,hipdx=26,legw=42,ankle=(30,1290),shoe=("#f2f2f0","#9aa0a8",True),
        shy=772,shdx=68,ua=102,fa=98,aw=36,hs=0.85,neck=(14,700,750),htop=586,hw=90,hh=118,
        face=dict(lid=0.2,bags=True,brow="worried",brow_c="#55351f",mouth="sad",blush=True,iris="#4f7f5a"),
        base=dict(L=(-70,990,1),R=(70,990,1),gx=0.3,gy=0),back=mama_back,torso=mama_torso,head_over=mama_head))
    return C

if __name__=="__main__":
    import subprocess
    cast=make_cast(); reset(); prims.DETAIL[0]=True; defs.append(prims.DETAIL_DEFS)
    E(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#2a2730"/>')
    E(f'<rect x="0" y="0" width="{W}" height="{GROUND}" fill="#3a3640"/>')
    for x in range(0,W,180): E(f'<rect x="{x}" y="0" width="90" height="{GROUND}" fill="#403b46"/>')
    E(f'<rect x="0" y="{GROUND}" width="{W}" height="{H-GROUND}" fill="#24212a"/>')
    text("ДОЛГ · ГЕРОИ",60,W/2,112,"#ffffff",800,track=0.02)
    caps={"dima":"дома один, пока мама на смене","papa":"проиграл квартиру и пропал","big":"коллектор: «Открывай, мы от Рустама»",
          "thin":"коллектор, снимает тебя в ответ","mama":"медсестра, на смене до утра"}
    for ch in cast:
        P=base_pose2(ch); draw_char2(ch,P); tag(ch.name,ch.cx,205,ch.col)
        text(caps[ch.key],26,ch.cx,1420,"#c9cbd6",600)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{"".join(defs)}</defs>'+"".join(out)+"</svg>"
    open("/home/claude/dolg_cast.svg","w").write(svg)
    subprocess.run(["rsvg-convert","-w","2700","/home/claude/dolg_cast.svg","-o","/home/claude/dolg_cast.png"],check=True)

# ---------------- лицо в стиле «Свидетель / сосед ночь» (яйцевидная голова, крупные глаза с цветной радужкой и веками)
import rig2 as _r2
def face_ref(cx, top, w, h, skin, sk2, sp, P):
    s = w/132.0; cy = top + 82*s
    iris = sp.get("iris", "#7d9aa8")
    E(f'<g transform="translate({cx},{cy}) scale({s:.4f})">')
    # ears
    for sx in (-1,1):
        E(f'<ellipse cx="{sx*64}" cy="8" rx="12" ry="18" fill="{skin}" stroke="{INK}" stroke-width="5"/>')
        E(f'<path d="M {sx*65} 2 Q {sx*70} 8 {sx*65} 14" fill="none" stroke="{sk2}" stroke-width="3"/>')
    hp = "M -66 -34 C -68 -92 68 -92 66 -34 C 66 30 55 80 0 86 C -55 80 -66 30 -66 -34 Z"
    hid = nid("hd"); defs.append(f'<clipPath id="{hid}"><path d="{hp}"/></clipPath>')
    E(f'<path d="{hp}" fill="{skin}"/>')
    E(f'<g clip-path="url(#{hid})"><ellipse cx="78" cy="30" rx="30" ry="100" fill="{sk2}" opacity="0.6"/>'
      f'<path d="M -70 22 C -66 90 66 90 70 30 C 44 70 -44 66 -70 22 Z" fill="#5a4a40" opacity="0.18"/></g>')
    E(f'<path d="{hp}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    if sp.get("stubble"):
        import math as _m
        for i in range(30):
            a=i*2.399; rr=0.4+0.6*((i*37)%11)/11
            E(f'<circle cx="{_m.cos(a)*40*rr:.1f}" cy="{58+_m.sin(a)*14*rr:.1f}" r="2" fill="#5e4c42" opacity="0.6"/>')
    if sp.get("blush"):
        for sx in (-1,1): E(f'<ellipse cx="{sx*40}" cy="28" rx="11" ry="6" fill="#e8807a" opacity="0.45"/>')
    # eyes
    lid = max(sp.get("lid",0.0)*(1-P["wide"]), P["blink"])
    er = 17*(1.08 if P["wide"]>0.5 else 1)
    gx, gy = P["gx"], P["gy"]
    for sx in (-1,1):
        ex, ey = sx*26, -8
        eid = nid("ey"); defs.append(f'<clipPath id="{eid}"><circle cx="{ex}" cy="{ey}" r="{er:.1f}"/></clipPath>')
        E(f'<circle cx="{ex}" cy="{ey}" r="{er:.1f}" fill="#fff"/>')
        E(f'<g clip-path="url(#{eid})">')
        ix, iy = ex+gx*6, ey+gy*5
        E(f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="10" fill="{iris}" stroke="{INK}" stroke-width="3"/>')
        E(f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="5" fill="#15121a"/>')
        E(f'<circle cx="{ix+3:.1f}" cy="{iy-3.5:.1f}" r="2.3" fill="#fff"/>')
        lh = 2*er*lid
        if lh>0.5:
            E(f'<rect x="{ex-er-2:.1f}" y="{ey-er-2:.1f}" width="{2*er+4:.1f}" height="{lh+2:.1f}" fill="{skin}"/>')
            E(f'<path d="M {ex-er:.1f} {ey-er+lh:.1f} L {ex+er:.1f} {ey-er+lh:.1f}" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>')
        E(f'<rect x="{ex-er-2:.1f}" y="{ey+er-5:.1f}" width="{2*er+4:.1f}" height="8" fill="{skin}"/>')
        E(f'<path d="M {ex-er+2:.1f} {ey+er-4:.1f} Q {ex} {ey+er-8:.1f} {ex+er-2:.1f} {ey+er-4:.1f}" fill="none" stroke="{INK}" stroke-width="4"/>')
        E('</g>')
        E(f'<circle cx="{ex}" cy="{ey}" r="{er:.1f}" fill="none" stroke="{INK}" stroke-width="5.5"/>')
        if sp.get("bags"):
            E(f'<path d="M {ex-12} {ey+22} Q {ex} {ey+27} {ex+12} {ey+22}" fill="none" stroke="{sk2}" stroke-width="3"/>')
    # brows
    bc = sp.get("brow_c", "#3a3028"); st = sp.get("brow","flat"); by = -36 - P["brow"]*8
    for sx in (-1,1):
        if st=="angry" and P["wide"]<0.5:
            d=f"M {sx*44} {by-4} L {sx*10} {by+8}"
        elif st=="worried" or P["wide"]>=0.5:
            d=f"M {sx*42} {by+4} Q {sx*28} {by-2} {sx*10} {by-8}"
        else:
            d=f"M {sx*44} {by} Q {sx*28} {by-8} {sx*10} {by}"
        E(f'<path d="{d}" fill="none" stroke="{bc}" stroke-width="8" stroke-linecap="round"/>')
    # nose
    E(f'<path d="M -2 7 Q -8 18 -4 22 Q 0 24 6 21" fill="none" stroke="{sk2}" stroke-width="3.5" stroke-linecap="round"/>')
    if sp.get("moustache"):
        E(f'<path d="M -24 36 Q 0 26 24 36 Q 0 32 -24 36 Z" fill="{sp["moustache"]}" stroke="{INK}" stroke-width="3"/>')
    # mouth
    m = P["mouth"] or sp.get("mouth","line"); my = 46
    if P["talk"]>0.05: m = "o"
    if m=="o":
        E(f'<ellipse cx="2" cy="{my}" rx="8" ry="{9+P["talk"]*4:.1f}" fill="#5a1f22" stroke="{INK}" stroke-width="4.5"/>')
    elif m=="smile":
        E(f'<path d="M -18 {my-4} Q 2 {my+12} 22 {my-6}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    elif m=="smirk":
        E(f'<path d="M -16 {my} Q -4 {my+4} 20 {my-10}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
        E(f'<path d="M 17 {my-13} L 23 {my-7}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    elif m=="sad":
        E(f'<path d="M -16 {my+4} Q 2 {my-6} 20 {my+4}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    elif m!="none":
        E(f'<path d="M -14 {my} L 16 {my}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    E('</g>')
_r2.face = face_ref

# круглые кулаки как в референсе
def hand_ref(kind, x, y, ang, skin, shade, s, mirror):
    r = 28*s
    E(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{skin}" stroke="{INK}" stroke-width="6"/>')
    E(f'<path d="M {x-r*0.5:.1f} {y+r*0.35:.1f} Q {x:.1f} {y+r*0.7:.1f} {x+r*0.5:.1f} {y+r*0.35:.1f}" fill="none" stroke="{shade}" stroke-width="4" opacity="0.8"/>')
_r2.draw_hand = hand_ref
# коренастые пропорции референса: толстые руки и ноги
_CHUNK = {"dima":(56,60),"papa":(66,76),"big":(80,88),"thin":(54,60),"mama":(52,58)}
_mk_orig = make_cast
def make_cast():
    C = _mk_orig()
    for c in C:
        a,l = _CHUNK[c.key]; c.aw, c.legw = a, l
        c.cuff = None
    for c in C:
        if c.key in ("big","thin"): c.glove = ("#1d1f26","#111217")
    return C

# крупная голова как в референсе (~1/5 роста)
_mk2 = make_cast
def make_cast(k=1.25):
    C = _mk2()
    for c in C:
        hw0, top0 = c.hw, c.htop
        chin = top0 + 168*hw0/132
        c.hw, c.hh = hw0*k, c.hh*k
        c.htop = chin - 168*c.hw/132
        for attr in ("head_over","head_back"):
            f = getattr(c, attr, None)
            if f:
                def wrap(f=f, top0=top0, attr=attr):
                    if attr=="head_over":
                        def g(cx, top, P):
                            E(f'<g transform="translate({cx},{top}) scale({k}) translate({-cx},{-top0})">'); f(cx, top0, P); E('</g>')
                    else:
                        def g(cx, top):
                            E(f'<g transform="translate({cx},{top}) scale({k}) translate({-cx},{-top0})">'); f(cx, top0); E('</g>')
                    return g
                setattr(c, attr, wrap())
    return C

# широкая короткая шея как в референсе
_mk3 = make_cast
def make_cast(k=1.25):
    C = _mk3(k)
    for c in C:
        chin = c.htop + 168*c.hw/132
        nw, n0, n1 = c.neck
        c.neck = (0.21*c.hw, chin-24, n1+6)
    return C
