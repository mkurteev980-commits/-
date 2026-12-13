# правки фонов «Долга»: перспективный пол, плотнее кухня и прихожая, новый телефон и школа
import sys, random, math
sys.path.insert(0,"/home/claude")
import bgs4
from bgs4 import *

def persp_floor(y0, base, dark, light, seed=1, vp=(540,None), rows=9, cols=13, rug=None):
    vx, vy = vp[0], (vp[1] if vp[1] is not None else y0-700)
    R(0,y0,WW,HH-y0,base,0)
    rnd=random.Random(seed)
    def xat(xb, y):  # line from bottom point (xb,HH) toward VP
        k=(y-vy)/(HH-vy); return vx+(xb-vx)*k
    ys=[y0+(HH-y0)*((i/rows)**1.55) for i in range(rows+1)]
    xs=[-900+i*(WW+1800)/cols for i in range(cols+1)]
    # planks: tone variation per cell + stagger joints
    for j in range(rows):
        ya,yb=ys[j],ys[j+1]
        for i in range(cols):
            xa,xb=xs[i],xs[i+1]
            tone=rnd.uniform(-0.08,0.08)
            d=f"M {xat(xa,ya):.1f} {ya:.1f} L {xat(xb,ya):.1f} {ya:.1f} L {xat(xb,yb):.1f} {yb:.1f} L {xat(xa,yb):.1f} {yb:.1f} Z"
            E(f'<path d="{d}" fill="{base}" style="filter:brightness({1+tone:.2f})"/>')
            # grain
            for g in range(3):
                t=rnd.uniform(0.15,0.85); xg=xa+(xb-xa)*t
                L(f"M {xat(xg,ya):.1f} {ya:.1f} L {xat(xg+rnd.uniform(-20,20),yb):.1f} {yb:.1f}",dark,1.5,0.35)
    for x in xs: L(f"M {xat(x,y0):.1f} {y0} L {x:.1f} {HH}",dark,3)
    for j,y in enumerate(ys):
        L(f"M 0 {y:.1f} L {WW} {y:.1f}",dark,2+j*0.4)
    # stagger joints
    for j in range(rows):
        ya,yb=ys[j],ys[j+1]; ym=(ya+yb)/2
        for i in range(cols):
            if (i+j)%2: continue
            xm=(xs[i]+xs[i+1])/2
            L(f"M {xat(xm,ya):.1f} {ya:.1f} L {xat(xm,yb):.1f} {yb:.1f}",dark,1.5,0.5)
    # glossy reflection of ceiling lamp
    g=nid("rf"); defs.append(f'<radialGradient id="{g}"><stop offset="0" stop-color="{light}" stop-opacity="0.35"/><stop offset="1" stop-color="{light}" stop-opacity="0"/></radialGradient>')
    E(f'<ellipse cx="540" cy="{y0+(HH-y0)*0.35:.0f}" rx="360" ry="{(HH-y0)*0.4:.0f}" fill="url(#{g})"/>')
    E(f'<rect x="0" y="{y0}" width="{WW}" height="{HH-y0}" fill="{grad("#000000","#000000")}" opacity="0"/>')
    L(f"M 0 {y0} L {WW} {y0}",INK,6)

# ---------------- прихожая: пол + вещи на полу
_hall=bgs4.hallway
def hallway(t=0):
    _hall(t)
    # перекрыть старый пол новым перспективным (под стенами всё уже нарисовано, пол рисуем поверх нижней зоны)
    persp_floor(1490,"#8a6448","#4a3020","#ffe2a8",seed=21)
    # коврик в перспективе
    P("M 330 1540 L 750 1540 L 830 1700 L 250 1700 Z","#7a3b34",5)
    clip("M 330 1540 L 750 1540 L 830 1700 L 250 1700 Z")
    for x in range(200,900,14): L(f"M {x} 1540 L {x+(x-540)*0.2:.0f} 1700","#6a2f29",3)
    E('</g>'); L("M 340 1556 L 740 1556 L 812 1686 L 268 1686 Z","#a85a50",3)
    T("ДОБРО ПОЖАЛОВАТЬ",30,540,1632,"#c98a7a")
    # школьный рюкзак брошен на пол
    E('<g transform="translate(40,115)">')
    P("M 610 1800 Q 600 1650 690 1640 L 780 1640 Q 860 1650 850 1800 Z","#2f6fe0")
    P("M 640 1700 L 820 1700 L 830 1800 L 630 1800 Z","#2a5ec0",4); L("M 640 1724 L 820 1724","#e5c33a",6)
    L("M 660 1650 Q 640 1590 700 1590 L 760 1590 Q 820 1590 800 1650",INK,8); L("M 660 1650 Q 640 1590 700 1590 L 760 1590 Q 820 1590 800 1650","#1f4a9a",4)
    C(730,1670,10,"#e5484d",3); R(690,1740,80,40,"#f2f2f0",3,6); T("8Б",22,730,1768,"#2f6fe0"); E("</g>")
    # раскиданные кроссовки
    for x,y,a,c in ((170,1820,-18,"#f2f2f0"),(300,1880,12,"#f2f2f0")):
        E(f'<g transform="translate({x},{y}) rotate({a})">'); P("M -60 0 L -60 -38 Q -30 -54 0 -40 L 50 -22 Q 64 -10 58 0 Z",c,5); R(-64,-8,124,12,"#e5484d",4,4)
        L("M -30 -40 L -6 -30 M -24 -46 L 0 -36","#9aa0a8",3); E('</g>')
    # пуфик
    R(890,1600,170,120,"#7a5a8a",5,20); R(880,1580,190,40,"#8a6a9a",5,18); for_=[C(930+i*45,1600,5,"#5a3a6a",0) for i in range(3)]
    # мамина сумка на пуфике
    P("M 910 1580 Q 905 1500 960 1495 L 1010 1495 Q 1060 1500 1055 1580 Z","#8a3a2a",5); L("M 940 1500 Q 985 1440 1030 1500",INK,6)
    # тень от двери и общее затенение пола
    vign(0.35)
bgs4.hallway=hallway

# ---------------- кухня: плотная компоновка, стол на переднем плане, перспективный пол
def kitchen(t=0):
    rnd=random.Random(11)
    R(0,0,WW,1240,"#7a745c",0)
    for x in range(0,WW,80): R(x,0,40,1240,"#726c55",0)
    for x in range(40,WW,80):
        for y in range(60,820,110): C(x,y,9,"#8a8468",0); C(x,y,4,"#6e6850",0)
    tiles(0,820,WW,300,60,"#e8e2cc","#b8b29a",12)
    # окно (левее и выше) + занавески + подоконник
    R(60,120,420,540,"#1d2a40",7)
    for i in range(7):
        bx=66+i*60; bh=rnd.randint(150,380); R(bx,650-bh,54,bh,"#121a28",0)
        for wy in range(650-bh+16,650,32):
            for wx in (bx+8,bx+30):
                if rnd.random()<0.45: R(wx,wy,13,16,"#f2c95a",0)
    C(400,200,30,"#f6f1d6",0); glow(400,200,110,"#f6f1d6",0.3)
    for _ in range(30): C(rnd.uniform(70,470),rnd.uniform(130,650),2.5,"#fff",0,0.8)
    L("M 270 120 L 270 660","#e8e4d8",14); L("M 60 390 L 480 390","#e8e4d8",14)
    R(40,656,460,32,"#e8e4d8",5)
    for x,s in ((50,1),(490,-1)): P(f"M {x} 90 Q {x+s*70} 380 {x+s*36} 700 L {x-s*30} 700 L {x-s*30} 90 Z","#c8604a",4)
    R(30,80,480,22,"#8a5530",4,10)
    R(90,612,52,44,"#c86a3a",4,4); P("M 102 612 Q 98 550 116 540 Q 134 550 130 612 Z","#2fb35a",4)
    R(380,600,56,56,"#bfe3ef",4,8,0.8)
    # холодильник слева под окном → у стены справа от окна нет места; ставим ХОЛОДИЛЬНИК справа целиком
    fx=880
    R(fx,200,200,1080,grad("#f6f6f4","#d8dad8",False),6,14); L(f"M {fx} 560 L {fx+200} 560",INK,5)
    R(fx+16,380,14,120,"#b8bcc0",3,6); R(fx+16,600,14,160,"#b8bcc0",3,6)
    # магниты и записки на холодильнике
    for (x,y,c) in ((fx+60,260,"#e5484d"),(fx+120,300,"#3d7bf0"),(fx+90,640,"#2fb35a"),(fx+150,700,"#e5c33a")): C(x,y,12,c,3)
    E(f'<g transform="translate({fx+50},{280}) rotate(4)">'); R(0,0,120,150,"#fff",4); T("СЧЁТ",18,60,30,"#c8323a"); T("ЖКХ",18,60,54,"#c8323a")
    T("долг",16,60,96,"#1d1b22",600); T("48 312 ₽",18,60,122,"#c8323a"); E('</g>')
    E(f'<g transform="translate({fx+40},{700}) rotate(-6)">'); R(0,0,130,100,"#9fc0d8",4); C(40,44,16,"#e0b391",2); C(80,46,14,"#ecc29c",2); C(100,52,11,"#f1d3bd",2); E('</g>')
    T("ДИМА — 5 ПО МАТЕМ.",14,fx+100,860,"#2a3a7a",800)
    # верхние шкафы + вытяжка
    for i in range(2):
        x=560+i*160; R(x,100,150,280,"#d8c49a",5,6); R(x+14,114,122,252,"#e6d4ac",3,4); R(x+118,220,10,44,"#8a8f99",3,4)
    P("M 590 380 L 850 380 L 812 450 L 628 450 Z","#c0c4c8",5)
    # часы + календарь «СРОК»
    C(520,520,56,"#f2f0ea",6); C(520,520,5,INK,0)
    for a in range(12): L(f"M {520+math.cos(a*math.pi/6)*44:.0f} {520+math.sin(a*math.pi/6)*44:.0f} L {520+math.cos(a*math.pi/6)*50:.0f} {520+math.sin(a*math.pi/6)*50:.0f}",INK,4)
    L("M 520 520 L 520 482",INK,6); L("M 520 520 L 552 538",INK,5)
    R(600,480,200,230,"#f2f0ea",5); R(600,480,200,48,"#c8323a",5); T("ДЕКАБРЬ",20,700,512,"#fff")
    for i in range(5):
        for j in range(7):
            n=1+i*7+j
            if n<=31: T(str(n),14,614+j*27,552+i*30,"#c8323a" if j>=5 else "#3a3a40",600)
    E('<circle cx="668" cy="580" r="15" fill="none" stroke="#c8323a" stroke-width="5"/>'); T("СРОК",15,668,622,"#c8323a")
    # след от телевизора на стене (кронштейн, пыльный контур, провод)
    E('<rect x="40" y="740" width="300" height="0" />')
    # столешница + плита + мойка + шкафы низ
    wood(520,880,360,40,"#b88a5e","#8a6038",13); L("M 520 880 L 880 880 L 880 920 L 520 920 Z",INK,5)
    R(520,920,180,320,"#d8c49a",5,6); R(534,934,152,292,"#e6d4ac",3,4); R(590,950,40,10,"#8a8f99",3,4)
    R(700,920,180,320,"#eef0ee",5,6); R(714,1010,152,170,"#2a2c33",4,8); R(730,1026,120,80,"#4a4e58",0,6)
    for i in range(4): C(724+i*40,950,10,"#1d1b22",3)
    for x in (745,835): E(f'<ellipse cx="{x}" cy="878" rx="40" ry="10" fill="#2a2c33" stroke="#1d1b22" stroke-width="4"/>')
    P("M 712 876 Q 702 800 752 790 Q 802 800 792 876 Z","#e5484d",5); L("M 732 790 Q 752 760 772 790",INK,6); L("M 792 840 L 826 816","#e5484d",10)
    chrome_tube([(560,880),(560,810),(600,810),(602,830)],14); R(530,866,110,18,"#c0c4c8",4,6)
    for k in range(3): E(f'<ellipse cx="{585}" cy="{860-k*10}" rx="34" ry="8" fill="#f2f2f0" stroke="#1d1b22" stroke-width="3"/>')  # стопка тарелок в мойке
    # пустое место телевизора — над батареей слева
    R(60,760,400,0,"#000",0)
    E('<rect x="90" y="740" width="300" height="180" fill="none" stroke="#5e5946" stroke-width="7" stroke-dasharray="18 12"/>')
    R(210,800,60,60,"#2a2c33",4,4)  # кронштейн
    L("M 240 860 Q 230 960 270 1010","#1d1b22",7); C(270,1014,6,"#1d1b22",0)
    # батарея
    R(80,1020,380,140,"#e8e4d8",5,8)
    for x in range(98,450,28): L(f"M {x} 1026 L {x} 1154","#bdb8a8",6)
    # перспективный пол — линолеум «паркет»
    persp_floor(1240,"#9a7a52","#6a4e30","#ffe6b0",seed=33,rows=8)
    # кошачья миска и ведро
    E('<ellipse cx="160" cy="1330" rx="56" ry="18" fill="#3d7bf0" stroke="#1d1b22" stroke-width="5"/><ellipse cx="160" cy="1324" rx="40" ry="10" fill="#c98a4a"/>')
    P("M 380 1360 L 392 1260 L 478 1260 L 490 1360 Z","#5a6a70",5); L("M 392 1260 Q 435 1210 478 1260",INK,5)
    # стол на переднем плане (крупно, обрезан снизу)
    tw="M 0 1500 L 1080 1500 L 1080 1920 L 0 1920 Z"
    P("M -20 1480 L 1100 1480 L 1100 1920 L -20 1920 Z","#f2f0ea",6); clip("M -20 1480 L 1100 1480 L 1100 1920 L -20 1920 Z")
    for x in range(-20,1100,60): R(x,1480,30,440,"#c8323a",0,op=0.5)
    for y in range(1480,1920,60): R(-20,y,1120,30,"#c8323a",0,op=0.35)
    E('</g>')
    L("M -20 1480 L 1100 1480",INK,6)
    # спинки стульев за столом
    for x in (230,850):
        R(x-90,1300,180,30,"#8a6038",5,8); tube([(x-80,1330),(x-80,1480)],18,"#6a4828"); tube([(x+80,1330),(x+80,1480)],18,"#6a4828")
    # тарелки крупно: две с пельменями, папина пустая
    for x,full in ((200,True),(540,True),(880,False)):
        E(f'<ellipse cx="{x}" cy="1620" rx="150" ry="52" fill="#f8f8f6" stroke="#1d1b22" stroke-width="6"/><ellipse cx="{x}" cy="1620" rx="100" ry="32" fill="none" stroke="#c0c4c8" stroke-width="4"/>')
        if full:
            for k in range(6): E(f'<ellipse cx="{x-60+k*24}" cy="{1610+(k%2)*14}" rx="22" ry="13" fill="#f2e6c8" stroke="#1d1b22" stroke-width="3.5"/>')
            E(f'<ellipse cx="{x+30}" cy="1600" rx="20" ry="8" fill="#fff" opacity="0.9"/>')  # сметана
        tube([(x+170,1570),(x+176,1670)],8,"#c0c4c8")
    T("ПАПА",22,880,1740,"#c8323a")
    R(400,1770,90,60,"#c9a07a",5,10); R(620,1760,60,80,"#3d7bf0",5,8); L("M 680 1776 Q 706 1796 680 1816",INK,6)
    # лампа
    glow(540,80,620,"#ffe0a0",0.42); L("M 540 0 L 540 40",INK,6); P("M 440 40 L 640 40 L 600 120 L 480 120 Z","#c8323a")
    E('<ellipse cx="540" cy="120" rx="60" ry="10" fill="#fff6d0"/>')
    vign(0.5)
bgs4.kitchen=kitchen

# ---------------- ванная: перспективная плитка пола
_bath=bgs4.bathroom
def bathroom(t=0):
    _bath(t)
# ---------------- телефон: новый дизайн + реалистичная школа
def school_photo(x,y,w,h):
    clip(f"M {x} {y} L {x+w} {y} L {x+w} {y+h} L {x} {y+h} Z")
    R(x,y,w,h,grad("#5e7fa8","#e7b98e"),0)           # зимние сумерки
    rnd=random.Random(8)
    for _ in range(30): C(x+rnd.uniform(0,w),y+rnd.uniform(0,h*0.5),1.6,"#fff",0,0.7)
    gy=y+h*0.78
    # дальние деревья
    for i in range(14): C(x+i*w/13,gy-90+rnd.uniform(-14,14),50,"#3a4a46",0)
    # школа: 4 этажа, кирпич + белые пояса, центральный вход с колоннами
    bx,bw,bt=x+30,w-60,y+h*0.22
    R(bx,bt,bw,gy-bt,"#b85a3e",5)
    for i in range(int((gy-bt)/12)): L(f"M {bx} {bt+i*12} L {bx+bw} {bt+i*12}","#9a4630",1.2,0.6)
    R(bx-8,bt-18,bw+16,24,"#e8e4d8",5)
    fl=4; fh=(gy-bt-40)/fl
    for f in range(fl):
        yy=bt+10+f*fh; R(bx,yy+fh-8,bw,8,"#e8e4d8",0)
        for k in range(10):
            wx=bx+16+k*(bw-32)/10
            if 4<=k<=5 and f==fl-1: continue
            lit=rnd.random()<0.35
            R(wx,yy+8,(bw-32)/10-14,fh-26,"#f2d27a" if lit else grad("#7fa6c8","#3a5a7a"),3)
            L(f"M {wx+((bw-32)/10-14)/2} {yy+8} L {wx+((bw-32)/10-14)/2} {yy+fh-18}","#e8e4d8",2)
    # центральный вход
    ex=bx+bw/2; R(ex-70,gy-fh,140,fh,"#e8e4d8",4); P(f"M {ex-90} {gy-fh} L {ex+90} {gy-fh} L {ex} {gy-fh-40} Z","#e8e4d8",4)
    for k in (-50,-17,17,50): R(ex+k-7,gy-fh+6,14,fh-6,"#d8d4c8",2)
    R(ex-26,gy-70,52,70,"#5a3a2c",3)
    R(ex-120,bt-70,240,40,"#1f4a9a",4,4); T("ШКОЛА № 14",22,ex,bt-42,"#fff")
    L(f"M {bx+bw-30} {bt-18} L {bx+bw-30} {bt-130}",INK,4); P(f"M {bx+bw-30} {bt-130} l 60 12 l -60 14 Z","#e5484d",2)
    # снег на земле, забор, ёлки, фонарь, дети
    R(x,gy,w,h-(gy-y),"#e8eef4",0)
    for k in range(0,int(w),16): L(f"M {x+k} {gy+6} L {x+k} {gy+50}","#2a2c33",3)
    L(f"M {x} {gy+16} L {x+w} {gy+16} M {x} {gy+40} L {x+w} {gy+40}","#2a2c33",3)
    for tx in (x+40,x+w-40):
        P(f"M {tx} {gy-120} L {tx+36} {gy-20} L {tx-36} {gy-20} Z","#2f5a3a",3); P(f"M {tx} {gy-90} L {tx+44} {gy+10} L {tx-44} {gy+10} Z","#2f5a3a",3)
    L(f"M {x+w*0.3} {gy+10} L {x+w*0.3} {gy-110}","#2a2c33",5); C(x+w*0.3,gy-116,10,"#ffe08a",3); glow(x+w*0.3,gy-116,80,"#ffe08a",0.4)
    # окно класса обведено
    cwx=bx+16+6*(bw-32)/10; cwy=bt+10+1*fh
    E(f'<ellipse cx="{cwx+((bw-32)/10-14)/2:.0f}" cy="{cwy+fh/2-4:.0f}" rx="{(bw-32)/10*0.9:.0f}" ry="{fh*0.62:.0f}" fill="none" stroke="#ff3b3b" stroke-width="7"/>')
    E('</g>')
def phone_school(t=0):
    R(0,0,WW,HH,"#0c0c12",0); glow(540,860,820,"#4a7bff",0.22)
    # руки
    P("M 90 1920 Q 80 1640 170 1500 Q 200 1470 230 1500 L 240 1920 Z","#e8bd98",6)
    P("M 990 1920 Q 1010 1600 930 1460 L 860 1480 L 880 1920 Z","#e8bd98",6)
    for y in (1540,1610,1680): L(f"M 930 {y} Q 960 {y-6} 975 {y+10}","#c4926f",4)
    # корпус: титановая рамка, кнопки
    R(146,118,788,1684,grad("#6a6e78","#2a2c33",False),0,92); R(156,128,768,1664,"#050507",0,84)
    R(140,420,10,110,"#4a4e58",0,4); R(140,560,10,160,"#4a4e58",0,4); R(930,500,10,180,"#4a4e58",0,4)
    R(172,144,736,1632,"#0e1118",0,70)
    # обои чата (градиент + узор)
    R(172,330,736,1290,grad("#1a2236","#0f1422"),0)
    rnd=random.Random(4)
    for _ in range(50):
        xx,yy=rnd.uniform(190,890),rnd.uniform(350,1600); s=rnd.uniform(8,16)
        E(f'<path d="M {xx:.0f} {yy-s:.0f} L {xx+s*0.3:.0f} {yy-s*0.3:.0f} L {xx+s:.0f} {yy:.0f} L {xx+s*0.3:.0f} {yy+s*0.3:.0f} L {xx:.0f} {yy+s:.0f} L {xx-s*0.3:.0f} {yy+s*0.3:.0f} L {xx-s:.0f} {yy:.0f} L {xx-s*0.3:.0f} {yy-s*0.3:.0f} Z" fill="#24304a" opacity="0.6"/>')
    # Dynamic Island + статус-бар
    R(460,162,160,46,"#000",0,23); C(596,185,9,"#1a1f2c",0)
    T("23:47",30,236,198,"#fff",800,"start")
    for i in range(4): R(752+i*12,192-i*6,9,8+i*6,"#fff",0,2)
    E('<path d="M 812 190 q 14 -14 28 0 M 818 196 q 8 -8 16 0" fill="none" stroke="#fff" stroke-width="4"/><circle cx="826" cy="201" r="3" fill="#fff"/>')
    R(852,178,50,24,"none",0,7); E('<rect x="852" y="178" width="50" height="24" rx="7" fill="none" stroke="#fff" stroke-width="3" opacity="0.6"/>'); R(856,182,8,16,"#ff453a",0,3); R(903,186,4,8,"#fff",0,2)
    # шапка чата (стекло)
    R(172,220,736,110,"#151a26",0); L("M 172 330 L 908 330","#2a3142",2)
    L("M 214 274 L 196 258 L 214 242","#4a8dff",6); T("Назад",24,222,266,"#4a8dff",600,"start")
    E('<defs><linearGradient id="avg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff6b6b"/><stop offset="1" stop-color="#8a2be2"/></linearGradient></defs>')
    C(840,274,34,"url(#avg)",0); T("?",34,840,287,"#fff")
    T("+7 9•• ••• 47 47",28,540,266,"#fff",800); T("был(а) только что",20,540,296,"#8a93a8",600)
    # дата-плашка
    R(470,350,140,36,"#2a3348",0,18); T("Сегодня",18,540,375,"#c8d0e0",600)
    # пузырь с фото
    def bubble_in(x,y,w,h):
        R(x,y,w,h,"#222b3e",0,28); P(f"M {x+4} {y+h-30} Q {x-14} {y+h} {x-22} {y+h+2} Q {x+10} {y+h+4} {x+26} {y+h-10} Z","#222b3e",0)
    bubble_in(210,410,580,740)
    R(222,422,556,470,"#000",0,22)
    c2=nid("ph"); defs.append(f'<clipPath id="{c2}"><rect x="222" y="422" width="556" height="470" rx="22"/></clipPath>'); E(f'<g clip-path="url(#{c2})">'); school_photo(222,422,556,470); E('</g>')
    R(690,850,76,30,"#000",0,15,0.55); T("23:46",16,728,871,"#fff",600)
    T("Мы знаем, где ты учишься.",30,236,940,"#fff",800,"start")
    T("8 «Б», третья парта у окна.",26,236,982,"#e6ebf5",600,"start")
    T("Красивая куртка, кстати.",26,236,1022,"#e6ebf5",600,"start")
    T("23:46",18,770,1130,"#8a93a8",600,"end")
    bubble_in(210,1180,520,96); T("Передай папе: срок вышел.",26,236,1240,"#fff",600,"start"); T("23:46",18,712,1266,"#8a93a8",600,"end")
    # печатает
    bubble_in(210,1306,150,66)
    for i in range(3): C(250+i*34,1339,9,"#8a93a8",0,0.5+0.25*i)
    # исходящее
    R(520,1410,360,96,"#3a7bff",0,28); P("M 876 1476 Q 896 1506 904 1508 Q 872 1510 856 1496 Z","#3a7bff",0)
    T("кто это??",28,548,1468,"#fff",800,"start"); T("23:47",18,812,1494,"#d6e4ff",600,"end")
    L("M 822 1484 L 830 1492 L 846 1474","#d6e4ff",3); L("M 832 1484 L 840 1492 L 856 1474","#d6e4ff",3)
    # поле ввода
    R(172,1620,736,156,"#121722",0,0); L("M 172 1620 L 908 1620","#2a3142",2)
    C(214,1676,24,"none",0); L("M 200 1676 L 228 1676 M 214 1662 L 214 1690","#8a93a8",5)
    R(250,1644,540,64,"#1d2432",0,32); T("Сообщение",24,280,1684,"#6b7488",600,"start")
    E('<circle cx="760" cy="1676" r="12" fill="none" stroke="#6b7488" stroke-width="3"/>')
    C(850,1676,34,"#3a7bff",0); R(843,1656,14,26,"#fff",0,7); L("M 836 1680 Q 850 1700 864 1680 M 850 1694 L 850 1704","#fff",4)
    R(440,1748,200,8,"#fff",0,4,0.85)
bgs4.phone_school=phone_school

if __name__=="__main__":
    import subprocess
    from PIL import Image
    names=[("hallway",bgs4.hallway),("peephole",bgs4.peephole),("bathroom",bgs4.bathroom),("kitchen",bgs4.kitchen),("phone",bgs4.phone_school)]
    ims=[]
    for n,f in names:
        reset(); prims.DETAIL[0]=False; f()
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{WW}" height="{HH}" viewBox="0 0 {WW} {HH}"><defs>{"".join(defs)}</defs>'+"".join(out)+"</svg>"
        open(f"/home/claude/dolg5_{n}.svg","w").write(svg)
        subprocess.run(["rsvg-convert","-w","1080",f"/home/claude/dolg5_{n}.svg","-o",f"/home/claude/dolg5_{n}.png"],check=True)
        ims.append(Image.open(f"/home/claude/dolg5_{n}.png").resize((540,960)))
    c=Image.new("RGB",(540*5+40,960),"#111")
    for i,im in enumerate(ims): c.paste(im,(i*550,0))
    c.save("/mnt/user-data/outputs/Dolg_fony.png")
