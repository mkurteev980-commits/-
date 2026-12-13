# улучшенная одежда для героев «Долга» (стиль rig3)
import sys
sys.path.insert(0,"/home/claude")
import prims, rig3
from prims import *

def stitch(d,col,w=2.5): E(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="7 6" stroke-linecap="round"/>')
def hl(d,op=0.18,w=10): E(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>')
def zipper(x,y0,y1,col="#c9cfd5"):
    line(f"M {x} {y0} L {x} {y1}",INK,6)
    for y in range(int(y0)+4,int(y1),9): line(f"M {x-4} {y} L {x+4} {y}",col,2.5)

# ---------- Дима: худи с капюшоном, карман-кенгуру, резинки, нашивка
def dima_torso(cx):
    o,o2,o3="#d9a62e","#b3851c","#efc04a"
    d=f"M {cx-66} 792 Q {cx-68} 758 {cx-34} 754 L {cx+34} 754 Q {cx+68} 758 {cx+66} 792 L {cx+68} 1000 L {cx-68} 1000 Z"
    shaded(d,o,f"M {cx+24} 700 L {cx+100} 700 L {cx+100} 1040 L {cx+20} 1040 Z",o2)
    hl(f"M {cx-50} 800 L {cx-52} 960",0.22,9)
    # складки
    for k in ((-40,880),(30,860),(-20,980)): line(f"M {cx+k[0]} {k[1]} q 14 6 26 0",o2,3)
    # карман-кенгуру со строчкой
    P=f"M {cx-50} 890 L {cx+50} 890 L {cx+58} 972 L {cx-58} 972 Z"; shape(P,o2,4)
    stitch(f"M {cx-44} 898 L {cx+44} 898 L {cx+50} 964 L {cx-50} 964 Z","#8f6a12")
    line(f"M {cx-50} 890 Q {cx-62} 930 {cx-58} 972",INK,4); line(f"M {cx+50} 890 Q {cx+62} 930 {cx+58} 972",INK,4)
    # нашивка-логотип
    E(f'<rect x="{cx+14}" y="808" width="36" height="26" rx="5" fill="#1d1b22"/><path d="M {cx+20} 826 L {cx+28} 814 L {cx+36} 826 L {cx+44} 814" fill="none" stroke="#e5484d" stroke-width="3"/>')
    # шнурки с металлическими наконечниками
    for s in (-1,1):
        line(f"M {cx+s*14} 770 Q {cx+s*18} 820 {cx+s*12} 862","#f2f0ea",4)
        E(f'<rect x="{cx+s*12-4}" y="858" width="8" height="14" rx="2" fill="#c9cfd5" stroke="{INK}" stroke-width="2"/>')
    # резинка внизу
    shape(f"M {cx-70} 990 L {cx+70} 990 L {cx+70} 1022 L {cx-70} 1022 Z",o2,5)
    for x in range(cx-62,cx+66,10): line(f"M {x} 994 L {x} 1018","#99701a",2)
def dima_collar(cx):
    # капюшон, лежащий на плечах
    shape(f"M {cx-74} 770 Q {cx-86} 720 {cx-46} 708 L {cx+46} 708 Q {cx+86} 720 {cx+74} 770 Q {cx} 812 {cx-74} 770 Z","#c4931f",5)
    shape(f"M {cx-50} 752 Q {cx} 786 {cx+50} 752 Q {cx} 770 {cx-50} 752 Z","#99701a",3)
    hl(f"M {cx-60} 734 Q {cx-30} 718 {cx} 716",0.25,7)

# ---------- Папа: рабочая куртка с карманами, свитер в рубчик, часы
def papa_torso(cx):
    b,b2="#5a6b7d","#465566"
    d=f"M {cx-96} 712 Q {cx-100} 670 {cx-60} 664 L {cx+60} 664 Q {cx+100} 670 {cx+96} 712 L {cx+100} 1000 L {cx-100} 1000 Z"
    shaded(d,b,f"M {cx+36} 610 L {cx+150} 610 L {cx+150} 1040 L {cx+30} 1040 Z",b2)
    hl(f"M {cx-78} 720 L {cx-82} 960",0.16,12)
    # свитер в рубчик
    shape(f"M {cx-28} 664 L {cx+28} 664 L {cx+22} 1000 L {cx-22} 1000 Z","#8c8f86",4)
    for x in range(cx-20,cx+22,8): line(f"M {x} 670 L {x} 996","#7a7d74",2.5)
    # полы куртки + строчка
    for s in (-1,1):
        stitch(f"M {cx+s*34} 680 L {cx+s*30} 990","#33414f")
        # нагрудный карман с клапаном и пуговицей
        shape(f"M {cx+s*44} 740 L {cx+s*84} 740 L {cx+s*84} 800 L {cx+s*44} 800 Z",b2,4)
        shape(f"M {cx+s*42} 734 L {cx+s*86} 734 L {cx+s*86} 756 L {cx+s*42} 756 Z",b,4)
        circle(cx+s*64,750,5,"#c9a466",2)
        # нижний карман
        shape(f"M {cx+s*40} 870 L {cx+s*86} 870 L {cx+s*86} 940 L {cx+s*40} 940 Z",b2,4)
        stitch(f"M {cx+s*46} 878 L {cx+s*80} 878","#33414f")
    # пятно/потёртость
    E(f'<ellipse cx="{cx-60}" cy="960" rx="16" ry="9" fill="#3e4a57" opacity="0.6"/>')
    shape(f"M {cx-104} 990 L {cx+104} 990 L {cx+104} 1016 L {cx-104} 1016 Z","#3a3530",5)
    E(f'<rect x="{cx-12}" y="992" width="24" height="22" rx="3" fill="#a8acb0" stroke="{INK}" stroke-width="3"/>')  # пряжка
def papa_collar(cx):
    shape(f"M {cx-54} 646 L {cx-26} 664 L {cx-10} 726 L {cx-70} 694 Z","#465566",5)
    shape(f"M {cx+54} 646 L {cx+26} 664 L {cx+10} 726 L {cx+70} 694 Z","#465566",5)
    stitch(f"M {cx-50} 656 L {cx-64} 690","#33414f",2); stitch(f"M {cx+50} 656 L {cx+64} 690","#33414f",2)

# ---------- «Шрам»: кожанка с молниями, блеск кожи, толстая цепь
def big_torso(cx):
    b,b2="#2a282e","#18171b"
    d=f"M {cx-120} 712 Q {cx-126} 662 {cx-74} 654 L {cx+74} 654 Q {cx+126} 662 {cx+120} 712 L {cx+116} 1000 L {cx-116} 1000 Z"
    shaded(d,b,f"M {cx+44} 600 L {cx+170} 600 L {cx+170} 1040 L {cx+38} 1040 Z",b2)
    # блики кожи
    hl(f"M {cx-96} 700 Q {cx-104} 820 {cx-92} 960",0.22,14); hl(f"M {cx-70} 730 Q {cx-76} 800 {cx-70} 860",0.14,6)
    hl(f"M {cx+92} 720 Q {cx+98} 800 {cx+92} 900",0.10,8)
    # футболка
    shape(f"M {cx-34} 654 L {cx+34} 654 L {cx+26} 1000 L {cx-26} 1000 Z","#3b3a40",4)
    # цепь из звеньев
    import math
    for i in range(13):
        t=i/12; x=cx-30+60*t; y=664+70*math.sin(math.pi*t)
        E(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="6" ry="4" fill="none" stroke="#a8801f" stroke-width="5" transform="rotate({(t-0.5)*-80:.0f} {x:.1f} {y:.1f})"/>')
        E(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="6" ry="4" fill="none" stroke="#f2cf5a" stroke-width="2.5" transform="rotate({(t-0.5)*-80:.0f} {x:.1f} {y:.1f})"/>')
    # молния полы и косые карманы на молнии
    zipper(cx+30,700,996)
    for s in (-1,1):
        line(f"M {cx+s*58} 860 L {cx+s*96} 800",INK,6); line(f"M {cx+s*58} 860 L {cx+s*96} 800","#8a8f99",2.5)
        line(f"M {cx+s*34} 660 L {cx+s*30} 1000",INK,5)
        stitch(f"M {cx+s*100} 690 Q {cx+s*80} 680 {cx+s*60} 672","#3e3c44",2)  # плечевой шов
    shape(f"M {cx-118} 988 L {cx+118} 988 L {cx+118} 1018 L {cx-118} 1018 Z","#18171b",5)
    for x in (cx-100,cx+100): circle(x,1003,5,"#8a8f99",2)
def big_collar(cx):
    shape(f"M {cx-70} 636 L {cx-30} 656 L {cx-16} 716 L {cx-86} 684 Z","#333139",5)
    shape(f"M {cx+70} 636 L {cx+30} 656 L {cx+16} 716 L {cx+86} 684 Z","#333139",5)
    hl(f"M {cx-66} 650 L {cx-78} 676",0.25,5)

# ---------- «Тощий»: бомбер с резинками, нашивка на рукаве, футболка с принтом
def thin_torso(cx):
    b,b2="#2f3a2a","#222a1e"
    d=f"M {cx-74} 790 Q {cx-76} 756 {cx-44} 750 L {cx+44} 750 Q {cx+76} 756 {cx+74} 790 L {cx+78} 996 L {cx-78} 996 Z"
    shaded(d,b,f"M {cx+24} 700 L {cx+110} 700 L {cx+110} 1040 L {cx+20} 1040 Z",b2)
    hl(f"M {cx-60} 790 L {cx-62} 960",0.16,10)
    shape(f"M {cx-22} 752 L {cx+22} 752 L {cx+16} 996 L {cx-16} 996 Z","#d8d4c8",4)
    E(f'<circle cx="{cx}" cy="830" r="13" fill="#e5484d"/><path d="M {cx-10} 852 L {cx+10} 852" stroke="#1d1b22" stroke-width="4"/>')  # принт
    zipper(cx-24,760,990,"#d8b878"); zipper(cx+24,760,990,"#d8b878")
    for s in (-1,1):
        line(f"M {cx+s*40} 900 L {cx+s*62} 900",INK,5)  # прорезные карманы
    # резинка-манжета внизу (оранжевая подкладка видна)
    shape(f"M {cx-80} 984 L {cx+80} 984 L {cx+80} 1016 L {cx-80} 1016 Z","#1a2016",5)
    for x in range(cx-72,cx+76,9): line(f"M {x} 988 L {x} 1012","#0f130d",2)
    E(f'<path d="M {cx-24} 760 L {cx-18} 990 L {cx-24} 990 Z" fill="#e57a2e"/>')
def thin_collar(cx):
    shape(f"M {cx-46} 740 Q {cx} 770 {cx+46} 740 L {cx+42} 762 Q {cx} 790 {cx-42} 762 Z","#1a2016",5)
    for x in range(cx-38,cx+40,8): line(f"M {x} 750 L {x} 772","#0f130d",2)
_thin_head=rig3.thin_head
def thin_head(cx,top,P):
    _thin_head(cx,top,P)
    E(f'<rect x="{cx-14}" y="{top-26}" width="28" height="18" rx="3" fill="#e8e4d8" stroke="{INK}" stroke-width="3"/><path d="M {cx-8} {top-14} L {cx} {top-22} L {cx+8} {top-14}" stroke="#e5484d" stroke-width="3" fill="none"/>')

# ---------- Мама: форма медсестры + вязаный кардиган, бейдж на шнурке, ручки в кармане
def mama_torso(cx):
    b,b2="#4d8fa3","#3a7385"
    d=f"M {cx-74} 790 Q {cx-76} 756 {cx-44} 750 L {cx+44} 750 Q {cx+76} 756 {cx+74} 790 L {cx+78} 1010 L {cx-78} 1010 Z"
    shaded(d,b,f"M {cx+24} 700 L {cx+110} 700 L {cx+110} 1040 L {cx+20} 1040 Z",b2)
    shape(f"M {cx-30} 752 L {cx+30} 752 L {cx} 806 Z","#ecc8a8",4)
    line(f"M {cx-34} 752 L {cx} 812 L {cx+34} 752","#2f6a7c",6)
    # карман с ручками
    shape(f"M {cx-56} 850 L {cx-18} 850 L {cx-18} 900 L {cx-56} 900 Z",b2,4)
    for i,c in enumerate(("#3d7bf0","#e5484d")): line(f"M {cx-48+i*12} 852 L {cx-48+i*12} 828",c,6)
    # кардиган поверх (полы)
    for s in (-1,1):
        P=f"M {cx+s*44} 750 Q {cx+s*80} 756 {cx+s*78} 800 L {cx+s*82} 1010 L {cx+s*40} 1010 L {cx+s*26} 820 Z"
        shape(P,"#8a8478" if s<0 else "#7a7468",5)
        for y in range(800,1000,14): line(f"M {cx+s*36} {y} L {cx+s*74} {y+4}","#6e685c",2)
    # бейдж на шнурке
    line(f"M {cx-26} 756 L {cx+6} 880 L {cx+30} 756","#e5484d",4)
    E(f'<rect x="{cx-14}" y="878" width="40" height="52" rx="4" fill="#f3f1ea" stroke="{INK}" stroke-width="3"/><circle cx="{cx+6}" cy="896" r="8" fill="#ecc8a8"/><path d="M {cx-6} 918 L {cx+18} 918" stroke="#3d7bf0" stroke-width="3"/>')
    shape(f"M {cx-80} 996 L {cx+80} 996 L {cx+80} 1022 L {cx-80} 1022 Z",b2,5)

for n in ("dima_torso","dima_collar","papa_torso","papa_collar","big_torso","big_collar","thin_torso","thin_collar","thin_head","mama_torso"):
    setattr(rig3,n,globals()[n])

# руки чуть в стороны, чтобы одежду было видно
_mc=rig3.make_cast
def make_cast(k=1.25):
    C=_mc(k)
    for c in C:
        L=(c.ua+c.fa)*0.93
        c.base["L"]=(-c.shdx-34, c.shy+L, 1); c.base["R"]=(c.shdx+34, c.shy+L, 1)
        c.base["kL"]=c.base["kR"]="fist"
        if c.key=="mama": c.sleeve,c.sleeve2="#8a8478","#7a7468"
    return C
rig3.make_cast=make_cast

if __name__=="__main__":
    import subprocess
    from rig2 import draw_char2, base_pose2
    from PIL import Image
    cast=rig3.make_cast(); PW,PH=540,960; panels=[]
    for ch in cast:
        reset(); prims.DETAIL[0]=False
        defs.append('<radialGradient id="vg" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="#4a4452"/><stop offset="1" stop-color="#1c1a21"/></radialGradient>')
        E(f'<rect width="{PW}" height="{PH}" fill="url(#vg)"/>')
        top=ch.htop-70; s=800/(1335-top)
        E(f'<g transform="translate({PW/2-ch.cx*s},{130-top*s}) scale({s:.3f})">'); draw_char2(ch,base_pose2(ch)); E('</g>')
        tag(ch.name,PW/2,70,ch.col)
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}"><defs>{"".join(defs)}</defs>'+"".join(out)+"</svg>"
        p=f"/tmp/p6_{ch.key}.svg"; open(p,"w").write(svg); subprocess.run(["rsvg-convert",p,"-o",p[:-4]+".png"],check=True); panels.append(p[:-4]+".png")
    c=Image.new("RGB",(PW*5+40,PH),"#111")
    for i,p in enumerate(panels): c.paste(Image.open(p),(i*(PW+10),0))
    c.save("/mnt/user-data/outputs/Dolg_geroi.png")

