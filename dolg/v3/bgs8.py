# «Долг» v3 — двор 2.0: нормальные деревья, площадка, дом с подъездом, тропинки
import sys, random, math
sys.path.insert(0,"/home/claude")
from bgs4 import *
from bgs6 import noise, falloff
from bgs7 import car_suv, cloud
GY=1260   # линия земли у дома
def tree2(x,y,s=1,seed=1,leaf=("#3f7a3c","#5a9a4a","#86bf62")):
    rnd=random.Random(seed)
    # ствол с ветками
    P(f"M {x-16*s} {y} Q {x-10*s} {y-140*s} {x-6*s} {y-260*s} L {x+8*s} {y-260*s} Q {x+12*s} {y-140*s} {x+18*s} {y} Z","#6b4a32",4)
    for a,l in ((-0.9,120),(0.8,130),(-0.4,150),(0.35,140)):
        L(f"M {x} {y-200*s} L {x+math.sin(a)*l*s:.0f} {y-200*s-math.cos(a)*l*s:.0f}","#5a3e2a",9*s)
    L(f"M {x-4*s} {y-30*s} Q {x-2*s} {y-90*s} {x+2*s} {y-150*s}","#4a3222",3*s,0.6)
    E(f'<ellipse cx="{x}" cy="{y}" rx="{70*s:.0f}" ry="{12*s:.0f}" fill="#000" opacity="0.2"/>')
    # крона: тёмные снизу → светлые сверху
    blobs=[(rnd.uniform(-130,130),rnd.uniform(-420,-230),rnd.uniform(40,70)) for _ in range(26)]
    for dx,dy,r in sorted(blobs,key=lambda b:-b[1]): C(x+dx*s,y+dy*s,r*s+6,INK,0)
    for dx,dy,r in sorted(blobs,key=lambda b:-b[1]): C(x+dx*s,y+dy*s,r*s,leaf[0],0)
    for dx,dy,r in blobs:
        if dy<-300: C(x+(dx-8)*s,y+(dy-10)*s,r*0.7*s,leaf[1],0)
    for dx,dy,r in blobs:
        if dy<-350: C(x+(dx-14)*s,y+(dy-18)*s,r*0.35*s,leaf[2],0)
    for _ in range(40):
        a=rnd.uniform(0,6.28); rr=rnd.uniform(60,160)
        E(f'<ellipse cx="{x+math.cos(a)*rr*s:.0f}" cy="{y-330*s+math.sin(a)*rr*0.7*s:.0f}" rx="{6*s:.0f}" ry="{3*s:.0f}" fill="{leaf[2]}" transform="rotate({rnd.uniform(0,180):.0f} {x+math.cos(a)*rr*s:.0f} {y-330*s+math.sin(a)*rr*0.7*s:.0f})" opacity="0.8"/>')
def birch(x,y,s=1,seed=2):
    rnd=random.Random(seed)
    R(x-9*s,y-330*s,18*s,330*s,"#f2efe6",4)
    for k in range(9): R(x-9*s,y-rnd.uniform(20,320)*s,rnd.uniform(8,18)*s,4*s,"#2a2a2a",0)
    bl=[(rnd.uniform(-80,80),rnd.uniform(-420,-240),rnd.uniform(26,44)) for _ in range(20)]
    for dx,dy,r in bl: C(x+dx*s,y+dy*s,r*s+5,INK,0)
    for dx,dy,r in bl: C(x+dx*s,y+dy*s,r*s,"#5a8f40",0)
    for dx,dy,r in bl:
        if dy<-320: C(x+(dx-6)*s,y+(dy-8)*s,r*0.6*s,"#78ad52",0)
def bush(x,y,w,seed=3):
    rnd=random.Random(seed)
    for i in range(int(w/26)): C(x+i*26+rnd.uniform(-5,5),y-rnd.uniform(10,30),rnd.uniform(22,32),"#3d6e36",4)
    for i in range(int(w/26)): C(x+i*26-4,y-rnd.uniform(28,40),rnd.uniform(8,14),"#6aa24f",0)
def bench(x,y,s=1):
    R(x,y-44*s,150*s,10*s,"#8a5530",3); R(x,y-28*s,150*s,10*s,"#9a6038",3); R(x,y-14*s,150*s,12*s,"#8a5530",3)
    for dx in (12,128): R(x+dx*s,y-14*s,8*s,22*s,"#2e2e33",0)
def granny(x,y,s,coat,scarf):
    R(x-22*s,y-80*s,44*s,62*s,coat,4,14*s); C(x,y-96*s,17*s,"#ecc29c",4)
    P(f"M {x-20*s} {y-98*s} Q {x} {y-130*s} {x+20*s} {y-98*s} L {x+22*s} {y-86*s} L {x-22*s} {y-86*s} Z",scarf,3)
    R(x-20*s,y-22*s,40*s,18*s,"#3a3d44",3)
def facade():
    # небо
    R(0,0,WW,HH,grad("#f4b27a","#8a86c2"),0)
    C(820,250,54,"#fff1c4",0); glow(820,250,300,"#ffd28a",0.4)
    for cx,cy,s in ((120,160,0.9),(560,110,0.7)): E('<g opacity="0.85">'); cloud(cx,cy,s); E('</g>')
    # дальний дом справа
    R(760,420,360,GY-420,"#aab2bc",5)
    rnd=random.Random(9)
    for y in range(450,GY-40,72):
        for x in range(780,1080,64): R(x,y,38,46,"#f2c95a" if rnd.random()<0.4 else "#4a5874",3)
    # главный дом
    top=300; R(-20,top,820,GY-top,"#d9d2c0",6)
    for y in range(top,GY,96): L(f"M -20 {y} L 800 {y}","#00000020",3)
    for x in range(-20,800,160): L(f"M {x} {top} L {x} {GY}","#00000014",3)
    R(-20,top-24,840,30,"#8a8478",5)
    for x in (120,520): R(x,top-60,10,40,"#5a5a5a",0); E(f'<ellipse cx="{x+5}" cy="{top-66}" rx="26" ry="10" fill="#cfd3d8" stroke="{INK}" stroke-width="3"/>')
    rnd=random.Random(4); fl=0
    for y in range(top+24,GY-190,96):
        fl+=1
        for i,x in enumerate(range(10,790,96)):
            if 200<x<420: # лестничная клетка над подъездом — узкие окна
                if i%2==0: R(x+20,y+8,40,64,"#e8d79a" if fl%2 else "#4a5874",3)
                continue
            lit=rnd.random()<0.5; R(x,y,62,70,"#f6d06a" if lit else "#46546e",4)
            L(f"M {x+31} {y} L {x+31} {y+70} M {x} {y+30} L {x+62} {y+30}","#e8e4da",4)
            if lit and rnd.random()<0.5: P(f"M {x+4} {y+4} Q {x+16} {y+40} {x+6} {y+66} L {x+4} {y+66} Z","#d9774e",0,0.8)
            if (fl+i)%3==0:   # балкон
                R(x-8,y+50,78,34,"#c4bfb2",4); L(f"M {x-8} {y+60} L {x+70} {y+60}","#8a8478",2)
                if rnd.random()<0.5:
                    L(f"M {x-4} {y+44} L {x+66} {y+44}","#555",2)
                    for k in range(3): R(x+4+k*20,y+44,14,20,rnd.choice(["#e5484d","#5b8ff0","#f2f2f0","#e3b23c"]),2)
            if rnd.random()<0.15: R(x+64,y+40,26,20,"#eef0f2",3)   # кондиционер
    # подъезд
    R(205,1010,190,250,"#a89f8c",5)                         # тамбур
    R(225,1000-14,150,8,"#000",0)
    R(228,1020,144,240,"#0c0d12",4)                         # проём (тёмный, свет на лестнице)
    P("M 260 1050 L 340 1050 L 340 1260 L 260 1260 Z","#3a3a2a",0,0.8); glow(300,1080,90,"#ffe08a",0.35)
    for k in range(5): L(f"M {250+k*4} {1240-k*30} L {350} {1240-k*30}","#5a5644",4,0.7)
    P("M 175 975 L 425 975 L 440 1000 L 160 1000 Z","#7a7f88",5)                  # козырёк
    R(250,950,100,26,"#2f5a8a",3,4); T("ПОДЪЕЗД 1",16,300,968,"#fff")
    R(282,920,36,24,"#f2f2f0",3,3); T("1–36",14,300,938,"#1d1b22")
    C(420,1040,12,"#fff2c4",3); glow(420,1040,90,"#ffe6a0",0.6)
    R(386,1100,22,40,"#3a3d44",3,4); for_=[C(397,1112,3,"#7adf7a",0)]  # домофон
    for k in range(3): R(195-k*14,GY+k*14,210+k*28,14,"#b8b2a4",4)              # ступени
    # газон
    R(0,GY,WW,200,"#6f9a52",0); L(f"M 0 {GY} L {WW} {GY}",INK,6)
    for _ in range(260):
        x,y=rnd.uniform(0,WW),rnd.uniform(GY+6,GY+196); L(f"M {x:.0f} {y:.0f} l {rnd.uniform(-3,3):.0f} -8","#4f7a3c",2,0.7)
    # тропинка от подъезда к тротуару
    P(f"M 225 {GY+42} L 375 {GY+42} L 430 1462 L 170 1462 Z","#c7c0b0",4)
    for y in range(GY+60,1462,26): L(f"M {225-(y-GY-42)*0.32:.0f} {y} L {375+(y-GY-42)*0.32:.0f} {y}","#a8a290",2)
    # протоптанная тропинка через газон наискосок
    P(f"M 460 1462 Q 600 1380 760 {GY+20} L 800 {GY+20} Q 650 1390 530 1462 Z","#b9a37e",0,0.9)
    # площадка
    E(f'<ellipse cx="820" cy="1370" rx="230" ry="70" fill="#c45a4a" stroke="{INK}" stroke-width="4"/>')
    for x in range(600,1060,40): L(f"M {x} 1300 L {x} 1440","#00000010",2)
    # заборчик площадки
    for x in range(590,1080,24): L(f"M {x} 1452 L {x} 1418","#2f6a4a",4)
    L("M 590 1424 L 1080 1424 M 590 1446 L 1080 1446","#2f6a4a",4)
    # горка с лесенкой
    R(640,1240,70,14,"#e5c33a",4); L("M 640 1254 L 640 1360 M 710 1254 L 710 1360",INK,5)
    for y in range(1270,1360,18): L(f"M 640 {y} L 710 {y}",INK,4)
    P("M 710 1240 L 730 1240 L 830 1350 L 800 1360 Z","#e5484d",4)
    # карусель
    E(f'<ellipse cx="960" cy="1350" rx="70" ry="18" fill="#5b8ff0" stroke="{INK}" stroke-width="4"/>'); L("M 960 1350 L 960 1300",INK,5)
    L("M 910 1340 L 960 1300 L 1010 1340",INK,4)
    # песочница
    R(700,1380,130,40,"#8a5530",4); R(708,1384,114,30,"#e9d39a",0); P("M 740 1384 L 760 1372 L 780 1384 Z","#5b8ff0",3)
    # каркас качелей (сами качели — анимация)
    L("M 860 1330 L 885 1180 L 1040 1180 L 1065 1330",INK,7); L("M 860 1330 L 885 1180 L 1040 1180 L 1065 1330","#3d7bf0",4)
    # фонарь
    L("M 470 1290 L 470 1020",INK,8); L("M 470 1020 Q 470 1000 500 1000",INK,6); C(505,1008,12,"#fff2c4",3); glow(505,1008,70,"#ffe6a0",0.5)
    # лавочки и бабушки слева от подъезда
    bench(30,1300); granny(70,1290,1.0,"#7a4a7a","#c8c8c8"); granny(140,1290,1.0,"#4a5a6e","#d9774e")
    bench(430,1330,0.9)
    # урна, клумба
    R(420,1270,34,40,"#2f5a3a",4,4)
    E(f'<path d="M 30 1420 Q 110 1380 190 1420 Z" fill="#7a4a2a" stroke="{INK}" stroke-width="4"/>')
    for k in range(8): C(45+k*19,1404-abs(k-3.5)*3,7,random.Random(k).choice(["#e5484d","#f2d94a","#f2f2f0","#b45ad6"]),2)
    # деревья
    birch(560,1300,0.95,5); tree2(1020,1300,0.9,7)
    # тротуар
    R(0,1462,WW,80,"#c9c4b8",0); L("M 0 1462 L 1080 1462",INK,5)
    for x in range(0,WW,60): L(f"M {x} 1462 L {x-10} 1542","#a8a296",2)
    L("M 0 1500 L 1080 1500","#a8a296",2)
    R(0,1542,WW,16,"#e8e4da",4)
    # дорога / парковка
    R(0,1558,WW,362,"#4f545c",0)
    for _ in range(140): C(rnd.uniform(0,WW),rnd.uniform(1570,1910),rnd.uniform(1,3),"#6a6f78",0)
    for x in range(40,WW,260): R(x,1640,4,0,"#fff",0)
    for x in range(-60,WW,240): L(f"M {x} 1860 L {x+130} 1860","#e8e4da",8)
    E('<ellipse cx="300" cy="1700" rx="110" ry="16" fill="#7a8aa6" opacity="0.6"/>')
    # припаркованная машина справа (серая)
    E('<g transform="translate(1180,1760) scale(0.7)">'); car_suv(0,0,1,"#9aa2ac"); E('</g>')
    car_suv(620,1790,0.95)
    bush(0,1462,300,4)
    noise(0.05); falloff(700,400,1.1,0.3)
if __name__=="__main__":
    import subprocess
    reset(); prims.DETAIL[0]=False; facade()
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{WW}" height="{HH}" viewBox="0 0 {WW} {HH}"><defs>{"".join(defs)}</defs>'+"".join(out)+"</svg>"
    open("/home/claude/dolg8_courtyard.svg","w").write(svg)
    subprocess.run(["rsvg-convert","-w","1080","/home/claude/dolg8_courtyard.svg","-o","/home/claude/v5f/bg/courtyard.png"],check=True)
    from PIL import Image; Image.open("/home/claude/v5f/bg/courtyard.png").resize((540,960)).save("/tmp/court8.png")
