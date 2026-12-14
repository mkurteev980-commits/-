# «Долг» v3 — новые детальные фоны: школа днём, двор с джипом, подъезд
import sys, random, math
sys.path.insert(0,"/home/claude")
import bgs6, bgs4
from bgs4 import *
from bgs6 import noise, blotch, light_pool, falloff, ao, cshadow, dust
from bgs5 import persp_floor

def cloud(x,y,s):
    for dx,dy,r in ((0,0,40),(40,-14,48),(88,0,38),(44,12,40)): C(x+dx*s,y+dy*s,r*s,"#ffffff",0)
def tree(x,y,s=1,col="#4f8a4a",col2="#3c6e38"):
    R(x-10*s,y-120*s,20*s,120*s,"#6b4a32",4)
    for dx,dy,r in ((0,-190,70),(-55,-150,55),(55,-150,58),(-25,-230,50),(30,-235,52)): C(x+dx*s,y+dy*s,r*s,col,5)
    for dx,dy,r in ((-20,-200,22),(30,-170,18)): C(x+dx*s,y+dy*s,r*s,col2,0)
def person_bg(x,y,s,col,hair="#3a2a22"):  # маленький фоновый человечек
    R(x-12*s,y-70*s,24*s,44*s,col,3,8*s); C(x,y-86*s,15*s,"#ecc29c",3); P(f"M {x-15*s} {y-90*s} Q {x} {y-108*s} {x+15*s} {y-90*s} Z",hair,0)
    L(f"M {x-6*s} {y-26*s} L {x-8*s} {y}","#2f3f58",7*s); L(f"M {x+6*s} {y-26*s} L {x+8*s} {y}","#2f3f58",7*s)
def car_suv(x,y,s=1,col="#141519"):
    E(f'<g transform="translate({x},{y}) scale({s})">')
    P("M -330 -40 L -330 -150 Q -330 -170 -300 -172 L -230 -176 L -170 -250 Q -160 -262 -140 -262 L 200 -262 Q 222 -262 232 -246 L 290 -170 L 320 -166 Q 340 -162 340 -140 L 340 -40 Z",col,6)
    P("M -150 -176 L -110 -240 L 40 -240 L 40 -176 Z","#2a3446",4); P("M 60 -176 L 60 -240 L 196 -240 L 250 -176 Z","#2a3446",4)
    L("M -140 -230 L -120 -190 M 80 -232 L 110 -190","#5a6a86",5,0.6)
    R(-330,-120,670,10,"#2a2c33",0); R(250,-150,30,16,"#c9cfd5",3,4); R(-320,-150,24,30,"#ff5a4a",3,4); R(310,-160,28,26,"#fff2c4",3,6)
    R(-60,-70,150,40,"#f2f2f0",4,4); T("777",26,15,-40,"#1d1b22")
    for wx in (-200,210):
        C(wx,-40,70,"#1d1b22",6); C(wx,-40,40,"#7a7f88",5); C(wx,-40,14,"#2a2c33",0)
    L("M -320 -120 L 330 -120","#3a3d44",3); L("M -240 -170 L 300 -170","#2a2c33",3)
    E('</g>')

def school_day(t=0):
    R(0,0,WW,HH,grad("#7fb4e6","#d8ecf8"),0)
    for cx,cy,s in ((180,180,1.1),(760,120,0.9),(980,300,0.7)): cloud(cx,cy,s)
    # школа
    bx,bw,bt,gy=60,960,420,1300
    R(bx,bt,bw,gy-bt,"#c8704e",6)
    for i in range(int((gy-bt)/14)): L(f"M {bx} {bt+i*14} L {bx+bw} {bt+i*14}","#b05e40",1.5,0.6)
    R(bx-14,bt-30,bw+28,36,"#eae6da",6)
    fh=(gy-bt-60)/4; rnd=random.Random(3)
    for f in range(4):
        yy=bt+20+f*fh; R(bx,yy+fh-12,bw,12,"#eae6da",0)
        for k in range(9):
            if 4==k and f==3: continue
            wx=bx+30+k*(bw-60)/9; ww=(bw-60)/9-22
            R(wx,yy+14,ww,fh-42,grad("#a9d0ec","#5a88b0"),4)
            L(f"M {wx+ww/2} {yy+14} L {wx+ww/2} {yy+fh-28}","#eae6da",4); L(f"M {wx} {yy+fh*0.45} L {wx+ww} {yy+fh*0.45}","#eae6da",4)
            if rnd.random()<0.3: C(wx+ww*0.3,yy+fh*0.55,10,"#e8b48a",2)  # лица в окнах
            if rnd.random()<0.25: R(wx+4,yy+18,ww*0.4,fh-50,"#e86a6a",0,op=0.6)  # шторы
    # вход с колоннами и козырьком
    ex=540; R(ex-120,gy-fh-30,240,fh+30,"#eae6da",5); P(f"M {ex-150} {gy-fh-30} L {ex+150} {gy-fh-30} L {ex} {gy-fh-100} Z","#eae6da",5)
    for k in (-90,-30,30,90): R(ex+k-10,gy-fh-20,20,fh+20,"#d8d4c8",3)
    R(ex-50,gy-150,100,150,"#5a3a2c",4); L(f"M {ex} {gy-150} L {ex} {gy}","#3a2418",3)
    R(ex-200,bt-110,400,62,"#1f4a9a",5,6); T("ШКОЛА № 14",34,ex,bt-68,"#fff")
    C(ex,bt+40,30,"#f2f0ea",5); L(f"M {ex} {bt+40} L {ex} {bt+20} M {ex} {bt+40} L {ex+14} {bt+46}",INK,4)
    L(f"M {bx+bw-40} {bt-30} L {bx+bw-40} {bt-200}",INK,5); P(f"M {bx+bw-40} {bt-200} l 80 14 l -80 18 Z","#e5484d",3)
    # деревья, кусты
    for x in (40,1040): tree(x,1360,1.2)
    for x in range(80,1080,110): C(x,1330,40,"#5f9a52",4)
    # тротуар, асфальт, забор с воротами
    R(0,1330,WW,590,"#9aa0a8",0)
    for x in range(0,WW,120): L(f"M {x} 1330 L {x-60} 1500","#888e96",3)
    L("M 0 1330 L 1080 1330",INK,6)
    R(0,1500,WW,420,"#5a6068",0)
    for x in range(0,WW,180): R(x+40,1700,100,16,"#f2f2f0",0)
    L("M 0 1500 L 1080 1500",INK,6)
    for x in range(0,WW,26):
        if 380<x<700: continue
        L(f"M {x} 1300 L {x} 1440","#2a2c33",5); C(x,1296,5,"#2a2c33",0)
    L("M 0 1330 L 380 1330 M 700 1330 L 1080 1330 M 0 1420 L 380 1420 M 700 1420 L 1080 1420","#2a2c33",6)
    for x in (380,700): R(x-14,1270,28,180,"#2a2c33",4)
    # дети у входа, ранцы
    for x,c in ((300,"#e5484d"),(360,"#3d7bf0"),(760,"#2fb35a"),(820,"#e5c33a"),(880,"#8a5a8a")): person_bg(x,1300,1.0,c)
    # объявление на воротах
    R(230,1340,90,60,"#fff",3); T("ВХОД",18,275,1378,"#1d1b22")
    # фонарь, урна, скамейка
    L("M 980 1500 L 980 1120",INK,8); R(950,1100,60,30,"#2a2c33",4,8)
    R(90,1430,50,70,"#2f5a3a",4,6); R(150,1440,200,20,"#8a5530",4); R(160,1460,10,40,"#2a2c33",0); R(330,1460,10,40,"#2a2c33",0)
    light_pool(540,700,900,700,"#fff6d8",0.18); noise(0.05)

def courtyard(t=0):
    R(0,0,WW,HH,grad("#f0a56a","#6a6aa8"),0)   # вечернее небо
    C(860,300,60,"#ffe3a0",0); glow(860,300,260,"#ffcf80",0.35)
    def panel(x,w,top,col,seed):
        R(x,top,w,1320-top,col,6); rnd=random.Random(seed)
        for j,y in enumerate(range(int(top)+30,1280,80)):
            for i in range(int(w/70)):
                wx=x+16+i*70; lit=rnd.random()<0.45
                R(wx,y,44,52,"#f2c95a" if lit else "#3a4a66",3)
                if j%3==1 and i%2==0: R(wx-6,y+44,56,18,"#c9c4b8",3)  # балконы
        for y in range(int(top),1320,80): L(f"M {x} {y} L {x+w} {y}","#00000022",2)
    panel(-40,520,420,"#c9c2b0",1); panel(560,560,360,"#b8c0c6",2)
    # подъезд с козырьком
    R(220,1110,160,210,"#5a4030",5); R(190,1090,220,26,"#9aa0a8",5); T("1",28,300,1080,"#1d1b22")
    glow(300,1120,120,"#ffe08a",0.5)
    # детская площадка, горка, качели
    R(0,1320,WW,600,"#7a8a6a",0); L("M 0 1320 L 1080 1320",INK,6)
    R(0,1600,WW,320,"#5a6068",0); L("M 0 1600 L 1080 1600",INK,6)
    P("M 60 1460 L 120 1340 L 140 1340 L 140 1460 Z","#e5484d",4); P("M 140 1340 L 240 1460 L 220 1470 L 140 1370 Z","#e5c33a",4)
    L("M 300 1460 L 330 1340 L 430 1340 L 460 1460",INK,6); L("M 360 1340 L 360 1420 M 400 1340 L 400 1420",INK,3); R(350,1420,60,10,"#3d7bf0",3)
    # лавка с бабушками-силуэтами, мусорка
    R(520,1440,180,18,"#8a5530",4); person_bg(560,1440,0.9,"#8a5a8a","#cfcfcf"); person_bg(650,1440,0.9,"#5a6b7d","#cfcfcf")
    R(760,1400,70,90,"#2f5a3a",5,6)
    tree(990,1340,1.3)
    # чёрный джип у подъезда
    car_suv(600,1760,1.1)
    E('<g transform="translate(600,1760) scale(1.1)">'); E('</g>')
    noise(0.05); falloff(540,300,1.1,0.35)

def stairwell(t=0):
    R(0,0,WW,HH,"#d6d3c2",0); rnd=random.Random(6)
    for _ in range(50): E(f'<ellipse cx="{rnd.uniform(0,WW):.0f}" cy="{rnd.uniform(0,900):.0f}" rx="{rnd.uniform(8,30):.0f}" ry="{rnd.uniform(4,10):.0f}" fill="#bdb9a6" opacity="0.6"/>')
    R(0,900,WW,560,"#3f5a4a",0); L("M 0 900 L 1080 900","#2a3f33",12)
    for _ in range(40):
        x,y=rnd.uniform(0,WW),rnd.uniform(920,1440); P(f"M {x:.0f} {y:.0f} l {rnd.uniform(10,40):.0f} {rnd.uniform(-6,6):.0f} l {rnd.uniform(-10,10):.0f} {rnd.uniform(8,20):.0f} l {rnd.uniform(-30,-10):.0f} 0 Z","#c8c6b6",0,0.75)
    for i,c in enumerate(("#1d1b22","#3a3d44","#e8e4da")): L(f"M 0 {140+i*10} L {WW} {150+i*10}",c,6)
    # двери 46 и 47
    for dx,num,col in ((80,"46","#4a2e2a"),(640,"47","#6a3f2c")):
        R(dx,560,360,900,"#2e2a27",6); R(dx+20,580,320,860,col,5)
        clip(rect_d(dx+20,580,320,860))
        for y in range(580,1460,90):
            for x in range(dx+20,dx+360,90): L(f"M {x} {y} L {x+45} {y+45} L {x} {y+90} L {x-45} {y+45} Z","#00000033",3); C(x,y,4,"#c9a466",0)
        E('</g>')
        R(dx+140,610,80,50,"#c9a466",3,6); T(num,34,dx+180,648,"#3a2a18")
        C(dx+180,760,14,"#b8944f",4); C(dx+300,1000,12,"#c9a466",4)
        P(f"M {dx} 1460 L {dx+360} 1460 L {dx+380} 1500 L {dx-20} 1500 Z","#5a5a3a",4)
    # звонки
    for x in (470,1010): R(x,880,40,56,"#e8e4da",3,6); C(x+20,908,10,"#e5484d",3)
    # щиток, табличка, граффити
    R(470,560,140,180,"#8a9098",5); T("5",54,540,690,"#e8e4d6")
    E('<g transform="translate(540,1180) rotate(-6)">'); T("ДОЛЖНИК",44,0,0,"#c8323a"); E('</g>')
    # пол «ёлочка»
    R(0,1460,WW,460,"#8a6a52",0)
    for j,y in enumerate(range(1460,1960,46)):
        for i,x in enumerate(range(-60+(j%2)*40,WW+60,80)):
            P(f"M {x} {y} L {x+40} {y} L {x+40} {y+46} L {x} {y+46} Z","#a07a5a" if (i+j)%2 else "#6e5440",0)
    L("M 0 1460 L 1080 1460",INK,6)
    for _ in range(6): R(rnd.uniform(200,900),rnd.uniform(1560,1800),22,7,"#f2efe6",2,3)
    L("M 540 0 L 540 120",INK,6); C(540,160,40,"#fff2c4",5); glow(540,160,520,"#fff0b0",0.45)
    noise(0.07); falloff(540,160,1.1,0.45)

if __name__=="__main__":
    import subprocess
    from PIL import Image
    ims=[]
    for n,f in (("school",school_day),("courtyard",courtyard),("stairwell",stairwell)):
        reset(); prims.DETAIL[0]=False; f()
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{WW}" height="{HH}" viewBox="0 0 {WW} {HH}"><defs>{"".join(defs)}</defs>'+"".join(out)+"</svg>"
        open(f"/home/claude/dolg7_{n}.svg","w").write(svg)
        subprocess.run(["rsvg-convert","-w","1080",f"/home/claude/dolg7_{n}.svg","-o",f"/home/claude/v5f/bg/{n}.png"],check=True)
        ims.append(Image.open(f"/home/claude/v5f/bg/{n}.png").resize((360,640)))
    c=Image.new("RGB",(1100,640)); [c.paste(im,(i*370,0)) for i,im in enumerate(ims)]; c.save("/tmp/bg7.png")
