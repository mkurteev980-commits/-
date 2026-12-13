# «Долг» — финальный проход: свет, тени, текстуры, перспективный кафель
import sys, random, math
sys.path.insert(0,"/home/claude")
import bgs5, bgs4
from bgs4 import *

def noise(op=0.10, freq=0.9, seed=3):
    f=nid("nz"); defs.append(f'<filter id="{f}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}"/><feColorMatrix type="saturate" values="0"/></filter>')
    E(f'<rect width="{WW}" height="{HH}" filter="url(#{f})" opacity="{op}" style="mix-blend-mode:overlay"/>')
def blotch(op=0.12, seed=5):  # крупные пятна/неровности стен
    f=nid("bl"); defs.append(f'<filter id="{f}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.008" numOctaves="3" seed="{seed}"/><feColorMatrix type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.4 -0.5"/></filter>')
    E(f'<rect width="{WW}" height="{HH}" filter="url(#{f})" opacity="{op}"/>')
def light_pool(x,y,rx,ry,col="#ffd48a",op=0.32):
    g=nid("lp"); defs.append(f'<radialGradient id="{g}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/><stop offset="0.6" stop-color="{col}" stop-opacity="{op*0.35}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
    E(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{g})" style="mix-blend-mode:screen"/>')
def falloff(x,y,r,op=0.55):  # всё дальше от лампы темнее
    g=nid("fo"); defs.append(f'<radialGradient id="{g}" cx="{x/WW:.2f}" cy="{y/HH:.2f}" r="{r}" gradientUnits="objectBoundingBox"><stop offset="0.25" stop-color="#0a0a14" stop-opacity="0"/><stop offset="1" stop-color="#0a0a14" stop-opacity="{op}"/></radialGradient>')
    E(f'<rect width="{WW}" height="{HH}" fill="url(#{g})"/>')
def ao(y,h=60,op=0.45):  # затенение в стыке стены и пола
    g=nid("ao"); defs.append(f'<linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{op}"/></linearGradient>')
    E(f'<rect x="0" y="{y-h}" width="{WW}" height="{h}" fill="url(#{g})"/>')
    g2=nid("ao"); defs.append(f'<linearGradient id="{g2}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="{op}"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>')
    E(f'<rect x="0" y="{y}" width="{WW}" height="{h*1.4}" fill="url(#{g2})"/>')
def cshadow(x,y,rx,ry,op=0.35): E(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#000" opacity="{op}"/>')
def soft_shadow_rect(x,y,w,h,dx=18,dy=12,op=0.3):
    f=nid("ss"); defs.append(f'<filter id="{f}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="10"/></filter>')
    E(f'<rect x="{x+dx}" y="{y+dy}" width="{w}" height="{h}" fill="#000" opacity="{op}" filter="url(#{f})"/>')
def dust(n,col="#fff4d0",seed=1,area=(0,0,WW,HH),op=0.5):
    rnd=random.Random(seed)
    for _ in range(n): C(rnd.uniform(area[0],area[2]),rnd.uniform(area[1],area[3]),rnd.uniform(1.2,3.2),col,0,rnd.uniform(0.2,op))

# ---------------- прихожая
_h=bgs4.hallway
def hallway(t=0):
    _h(t)
    ao(1490,70,0.5)
    # тени предметов на полу
    cshadow(745,1905,150,26,0.35); cshadow(975,1725,110,18,0.35); cshadow(540,1705,300,20,0.25)
    cshadow(140,1452,130,12,0.3); cshadow(960,1452,130,12,0.3)
    # тень двери от плафона (вниз-вправо) и блик на дерматине
    E('<path d="M 300 370 L 780 370 L 800 400 L 320 400 Z" fill="#000" opacity="0.25"/>')
    light_pool(540,420,520,420,"#ffd48a",0.28)
    light_pool(540,1640,420,160,"#ffd48a",0.22)
    blotch(0.10,7); noise(0.08)
    dust(40,"#fff4d0",3,(300,120,780,600),0.6)
    falloff(540,120,0.95,0.55)
bgs4.hallway=hallway

# ---------------- глазок
_p=bgs4.peephole
def peephole(t=0):
    _p(t)
    E('<g opacity="0.9">'); dust(60,"#fff4c0",9,(120,400,960,1350),0.6); E('</g>')
    # зеленоватый оттенок старой линзы + зерно
    E('<circle cx="540" cy="880" r="500" fill="#7aa07a" opacity="0.10" style="mix-blend-mode:multiply"/>')
    noise(0.16,1.1,8)
    # хроматическая кайма
    E('<circle cx="540" cy="880" r="492" fill="none" stroke="#ff3b6b" stroke-width="5" opacity="0.25"/><circle cx="540" cy="880" r="486" fill="none" stroke="#3bc8ff" stroke-width="5" opacity="0.2"/>')
bgs4.peephole=peephole

# ---------------- ванная: перспективная плитка пола + капли + свет
_b=bgs4.bathroom
def persp_tiles(y0, base, grout, rows=7, cols=12):
    R(0,y0,WW,HH-y0,grout,0)
    vx,vy=540,y0-650
    def xat(xb,y): return vx+(xb-vx)*(y-vy)/(HH-vy)
    ys=[y0+(HH-y0)*((i/rows)**1.5) for i in range(rows+1)]
    xs=[-700+i*(WW+1400)/cols for i in range(cols+1)]
    rnd=random.Random(4)
    for j in range(rows):
        for i in range(cols):
            g=4*(1+j*0.4)
            a,b=ys[j]+g/2,ys[j+1]-g/2
            xa,xb=xs[i],xs[i+1]
            d=f"M {xat(xa,a)+g/2:.1f} {a:.1f} L {xat(xb,a)-g/2:.1f} {a:.1f} L {xat(xb,b)-g/2:.1f} {b:.1f} L {xat(xa,b)+g/2:.1f} {b:.1f} Z"
            E(f'<path d="{d}" fill="{base}" style="filter:brightness({1+rnd.uniform(-0.07,0.07):.2f})"/>')
            if rnd.random()<0.35: L(f"M {xat(xa,b)+10:.0f} {b-6:.0f} L {xat(xa+(xb-xa)*0.4,a)+6:.0f} {a+6:.0f}","#fff",3,0.25)
    L(f"M 0 {y0} L {WW} {y0}",INK,6)
def bathroom(t=0):
    _b(t)
    # перерисовать пол перспективой и вернуть то, что стоит на полу
    persp_tiles(1500,"#5d6e76","#38444a")
    ao(1500,60,0.45)
    cshadow(780,1545,330,22,0.35); cshadow(210,1515,170,16,0.4); cshadow(460,1505,80,10,0.35)
    # ножки ванны, низ стиралки и корзины — поверх нового пола
    for x in (520,1040): R(x-14,1538,40,30,"#c9cfd5",4,6)
    R(50,1440,320,70,grad("#eceeec","#d4d6d3"),6,14); C(210,1390,104,"none",6)
    P("M 390 1500 L 396 1440 L 524 1440 L 530 1500 Z","#c9a466",5)
    # коврик в перспективе
    P("M 590 1620 L 930 1620 L 990 1800 L 540 1800 Z","#6fa8c8",5)
    clip("M 590 1620 L 930 1620 L 990 1800 L 540 1800 Z")
    for x in range(520,1010,18): L(f"M {x} 1620 L {x+(x-760)*0.25:.0f} 1800","#5a92b0",4)
    E('</g>')
    # капли конденсата на плитке
    rnd=random.Random(12)
    for _ in range(40):
        x,y=rnd.uniform(380,1060),rnd.uniform(240,1040); r=rnd.uniform(3,7)
        E(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r*0.8:.1f}" ry="{r:.1f}" fill="#e6f4fa" opacity="0.7"/><circle cx="{x-r*0.3:.1f}" cy="{y-r*0.4:.1f}" r="{r*0.3:.1f}" fill="#fff"/>')
        if rnd.random()<0.3: L(f"M {x:.0f} {y+r:.0f} L {x:.0f} {y+r+rnd.uniform(14,40):.0f}","#e6f4fa",2,0.5)
    # отражение лампы в зеркале + блик на ванне
    E('<ellipse cx="225" cy="380" rx="90" ry="18" fill="#fff" opacity="0.5"/>')
    L("M 500 1230 Q 520 1420 560 1520","#fff",10,0.35)
    light_pool(540,240,560,360,"#e8f6ff",0.25)
    blotch(0.08,11); noise(0.06)
    falloff(540,60,1.0,0.5)
bgs4.bathroom=bathroom

# ---------------- кухня
_k=bgs4.kitchen
def kitchen(t=0):
    _k(t)
    ao(1240,60,0.45)
    cshadow(160,1350,70,10,0.3); cshadow(435,1368,70,10,0.35)
    # пятно света абажура на столе + пар над пельменями
    light_pool(540,1600,620,260,"#ffd48a",0.35)
    for x in (200,540):
        for k in range(3):
            L(f"M {x-30+k*30} 1600 q 14 -24 0 -48 q -14 -24 0 -50","#ffffff",6,0.22)
    # тени тарелок на клеёнке
    for x in (200,540,880): E(f'<ellipse cx="{x+12}" cy="1650" rx="150" ry="40" fill="#000" opacity="0.12"/>')
    # отражение окна/луны, блики на холодильнике и чайнике
    L("M 900 230 L 900 1240","#fff",10,0.25); E('<ellipse cx="740" cy="820" rx="12" ry="22" fill="#fff" opacity="0.6"/>')
    blotch(0.10,13); noise(0.07)
    dust(30,"#fff4d0",5,(300,40,780,500),0.5)
    falloff(540,80,1.0,0.5)
bgs4.kitchen=kitchen

# ---------------- телефон: свет экрана на руках, блик стекла
_ph=bgs4.phone_school
def phone_school(t=0):
    _ph(t)
    light_pool(540,1700,520,260,"#6a9bff",0.30)
    E('<path d="M 180 160 L 560 160 L 260 1760 L 180 1760 Z" fill="#ffffff" opacity="0.04"/>')
    noise(0.05)
bgs4.phone_school=phone_school

if __name__=="__main__":
    import subprocess
    from PIL import Image
    names=[("hallway",bgs4.hallway),("peephole",bgs4.peephole),("bathroom",bgs4.bathroom),("kitchen",bgs4.kitchen),("phone",bgs4.phone_school)]
    ims=[]
    for n,f in names:
        reset(); prims.DETAIL[0]=False; f()
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{WW}" height="{HH}" viewBox="0 0 {WW} {HH}"><defs>{"".join(defs)}</defs>'+"".join(out)+"</svg>"
        open(f"/home/claude/dolg6_{n}.svg","w").write(svg)
        subprocess.run(["rsvg-convert","-w","1080",f"/home/claude/dolg6_{n}.svg","-o",f"/home/claude/dolg6_{n}.png"],check=True)
        ims.append(Image.open(f"/home/claude/dolg6_{n}.png").resize((540,960)))
    c=Image.new("RGB",(540*5+40,960),"#111")
    for i,im in enumerate(ims): c.paste(im,(i*550,0))
    c.save("/mnt/user-data/outputs/Dolg_fony.png")
