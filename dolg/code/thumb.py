import sys, math, random, subprocess
sys.path.insert(0,"/home/claude")
import video6 as V6
from video6 import *
from video import text_d, text_w
def grunge_defs():
    f=nid("gr")
    defs.append(f'''<filter id="{f}" x="-5%" y="-5%" width="110%" height="120%">
<feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3" result="n1"/>
<feDisplacementMap in="SourceGraphic" in2="n1" scale="9" xChannelSelector="R" yChannelSelector="G" result="d"/>
<feTurbulence type="fractalNoise" baseFrequency="0.12 0.035" numOctaves="3" seed="9" result="n2"/>
<feColorMatrix in="n2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -18 12.2" result="holes"/>
<feComposite in="d" in2="holes" operator="in"/></filter>''')
    defs.append(f'<filter id="{f}d"><feTurbulence type="fractalNoise" baseFrequency="0.03" seed="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="6"/></filter>')
    return f
def gtext(s,size,cx,base,fill,stroke=18,sx=0.78,skew=-7,drips=0,seed=1,gid=None,sh=True):
    w=text_w(s,size,800)*sx; x0=cx-w/2
    d=text_d(s,size,0,0,800)
    tr=f"translate({x0:.1f},{base}) skewX({skew}) scale({sx},1)"
    E(f'<g filter="url(#{gid})">')
    if sh: E(f'<path d="{d}" transform="translate(8,10) {tr}" fill="#000" stroke="#000" stroke-width="{stroke}" stroke-linejoin="round" opacity="0.8"/>')
    E(f'<path d="{d}" transform="{tr}" fill="#0b0a0d" stroke="#0b0a0d" stroke-width="{stroke}" stroke-linejoin="round"/>')
    E(f'<path d="{d}" transform="{tr}" fill="{fill}"/>')
    rnd=random.Random(seed)
    for _ in range(drips):
        x=x0+rnd.uniform(0.05,0.95)*w; L_=rnd.uniform(20,size*0.9); r=rnd.uniform(5,10)
        E(f'<path d="M {x-r} {base-6} L {x-r*0.6} {base+L_} Q {x} {base+L_+r*2} {x+r*0.6} {base+L_} L {x+r} {base-6} Z" fill="#c8102e"/>')
        E(f'<circle cx="{x:.1f}" cy="{base+L_+r*0.6:.1f}" r="{r*1.1:.1f}" fill="#c8102e"/>')
    E('</g>')
def brush_banner(cx,cy,w,h,col,gid):
    E(f'<g filter="url(#{gid})"><path d="M {cx-w/2} {cy-h/2+6} L {cx+w/2-10} {cy-h/2} L {cx+w/2} {cy+h/2-8} L {cx-w/2+12} {cy+h/2} Z" fill="{col}"/></g>')
def thumb():
    reset(); prims.DETAIL[0]=False
    g=grunge_defs()
    # сцена: прихожая, дверь на цепочке, рука в щели, крупный Дима
    E(cam2(640,980,1.15)); BG("hallway"); door_gap(52,hand=True,t=0.35); E('</g>')
    dark(0.25); redpulse(0.26,0.5)
    put(DIMA,380,2480,1.9,pose(DIMA,0,gx=1,gy=-0.4,wide=1,mouth="o",blink=0))
    # ключ с брелоком
    E('<g transform="translate(860,1560) rotate(25) scale(0.9)">')
    E('<circle cx="0" cy="-60" r="60" fill="none" stroke="#1d1b22" stroke-width="26"/><circle cx="0" cy="-60" r="60" fill="none" stroke="#c9cfd5" stroke-width="15"/>')
    E('<rect x="-36" y="0" width="72" height="72" rx="26" fill="#c9a466" stroke="#1d1b22" stroke-width="8"/><rect x="-12" y="64" width="24" height="220" fill="#c9a466" stroke="#1d1b22" stroke-width="8"/>')
    E('<path d="M 12 180 L 44 180 L 44 206 L 26 206 L 26 232 L 12 232" fill="#c9a466" stroke="#1d1b22" stroke-width="7"/>')
    E('<path d="M 0 40 C -90 -20 -60 -110 0 -60 C 60 -110 90 -20 0 40 Z" transform="translate(-110,-40) scale(1.1)" fill="#e5484d" stroke="#1d1b22" stroke-width="7"/>')
    label("ПАПЕ",22,-110,-60,"#fff",800); E('</g>')
    # затемнение сверху под заголовок
    gg=nid("tg"); defs.append(f'<linearGradient id="{gg}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.85"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>')
    E(f'<rect width="1080" height="900" fill="url(#{gg})"/>')
    # уголки-рамка как на канале
    E('<g stroke="#e5484d" stroke-width="12" fill="none"><path d="M 40 160 L 40 40 L 160 40"/><path d="M 1040 160 L 1040 40 L 920 40"/></g>')
    # заголовок
    gtext("ДОЛГ",330,540,370,"#f4f1ea",stroke=26,sx=0.86,drips=9,seed=4,gid=g)
    E('<g transform="rotate(-3 540 470)">'); E('<rect x="390" y="420" width="300" height="78" rx="6" fill="#0b0a0d" stroke="#f4f1ea" stroke-width="5"/>'); label("ЧАСТЬ 1",50,540,478,"#f4f1ea",800); E('</g>')
    gtext("«ПАПИН КЛЮЧ»",150,540,650,"#e5232f",stroke=22,sx=0.78,drips=7,seed=8,gid=g)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{"".join(defs)}</defs>'+"".join(out)+'</svg>'
open("/home/claude/v5f/thumb.svg","w").write(thumb())
subprocess.run(["rsvg-convert","-w","1080","-h","1920","/home/claude/v5f/thumb.svg","-o","/mnt/user-data/outputs/Dolg_prevyu.png"],check=True)
