import sys; sys.path.insert(0,"/home/claude")
from video2 import *
import video2

def pill_rule(n, y=230):
    s=f"ПРАВИЛО {n}"; w=text_w(s,40,800)+60
    E(f'<rect x="{540-w/2:.0f}" y="{y-38}" width="{w:.0f}" height="66" rx="33" fill="#141217" stroke="#ff4d6d" stroke-width="6"/>')
    label(s,40,540,y+10,"#fff",800)

def card2(x,y,w,h,col,title,tag,inner,k=1.0):
    # k: appear 0..1 (scale pop)
    s=0.85+0.15*k
    cx,cy=x+w/2,y+h/2
    E(f'<g opacity="{min(1,k*1.5):.2f}" transform="translate({cx},{cy}) scale({s:.3f}) translate({-cx},{-cy})">')
    E(f'<rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" rx="20" fill="{col}"/>')
    hh=66
    cid=nid("c2")
    defs.append(f'<clipPath id="{cid}"><rect x="{x}" y="{y+hh}" width="{w}" height="{h-hh}" rx="12"/></clipPath>')
    E(f'<rect x="{x}" y="{y+hh}" width="{w}" height="{h-hh}" rx="12" fill="#1c2132"/>')
    E(f'<g clip-path="url(#{cid})">'); inner(x,y+hh,w,h-hh); E('</g>')
    label(title,32,x+24,y+46,"#fff",800,anchor="start")
    tw=text_w(tag,26,800)+36
    E(f'<rect x="{x+w-tw-16}" y="{y+14}" width="{tw:.0f}" height="40" rx="20" fill="#fff"/>')
    label(tag,26,x+w-16-tw/2,y+44,col,800)
    E('</g>')

def ease(t):
    t=max(0,min(1,t)); return t*t*(3-2*t)

def rule3(t,n,bg,tb,ib,tg,ig,good_at):
    bg(t)
    E('<rect x="0" y="0" width="1080" height="1920" fill="#0b0f1c" opacity="0.55"/>')
    pill_rule(n)
    card2(60,290,960,450,"#e5484d",tb,"НЕЛЬЗЯ",ib,ease((t-0.2)*4))
    if t>good_at:
        card2(60,790,960,450,"#2fb35a",tg,"МОЖНО",ig,ease((t-good_at)*4))

def choice3(t):
    bgs2.platform(t*0.3)
    E('<rect x="0" y="0" width="1080" height="1920" fill="#0b0f1c" opacity="0.6"/>')
    s="ТВОЙ ВЫБОР"; w=text_w(s,40,800)+60
    E(f'<rect x="{540-w/2:.0f}" y="192" width="{w:.0f}" height="66" rx="33" fill="#141217" stroke="#f2c94c" stroke-width="6"/>')
    label(s,40,540,240,"#fff",800)
    def go_out(x,y,w,h):
        E(f'<g transform="translate({x},{y}) scale(0.9) translate(0,-760)">'); bgs2.platform(0.3); E('</g>')
        put(YOU,x+660,y+h+240,0.75,P2(YOU,gx=-1))
    def to_cab(x,y,w,h):
        E(f'<g transform="translate({x},{y}) scale(0.9) translate(0,-330)">'); bgs2.tambour(0.2); E('</g>')
        put(YOU,x+320,y+h+240,0.75,mv(YOU,rig.mv_walk,t))
    if t>1.4: card2(60,290,960,450,"#3d7bf0","А · ВЫЙТИ НА ПЛАТФОРМУ","ВАРИАНТ А",go_out,ease((t-1.4)*4))
    if t>3.4:
        card2(60,790,960,450,"#f08a24","Б · БЕЖАТЬ К МАШИНИСТУ","ВАРИАНТ Б",to_cab,ease((t-3.4)*4))
    if t>7.6:
        left=max(0,5-int(t-7.6)); frac=(t-7.6)%1.0 if left>0 else 1
        circle(540,1480,64,"#141217",7)
        E(f'<circle cx="540" cy="1480" r="64" fill="none" stroke="#e5484d" stroke-width="10" stroke-dasharray="{402*(1-frac):.0f} 402" transform="rotate(-90 540 1480)"/>')
        label(str(left),68,540,1504,"#fff",800)

def bgw(x,y,w,h,fn=None,s=0.9,oy=-700,ox=0):
    fn=fn or (lambda: bgs2.wagon(0.4))
    E(f'<g transform="translate({x+ox},{y}) scale({s}) translate(0,{oy})">'); fn(); E('</g>')

def m_ticket(x,y,w,h):
    bgw(x,y,w,h)
    put(CTRL,x+600,y+h+300,0.68,P2(CTRL,R=(40,800,1),gx=-0.8,mouth="smile"))
    put(YOU,x+280,y+h+280,0.68,P2(YOU,R=(110,800,-1),kR="open",gx=0.9))
    E(f'<g transform="translate({x+440},{y+150}) rotate(-8)"><rect x="-44" y="-26" width="88" height="52" fill="#f1ede0" stroke="#1d1b22" stroke-width="4"/>'); label("БИЛЕТ",17,0,6,INK,800); E('</g>')
    big_x(x+w-90,y+h/2)
def m_ded(x,y,w,h):
    bgw(x,y,w,h)
    put(DED,x+240,y+h+300,0.66,P2(DED,gx=0.6))
    put(YOU,x+480,y+h+280,0.66,P2(YOU,gx=-0.8,mouth="talk",talk=0.5))
    bubble(x+560,y+30,320,100,"«Я с дедом»",32); big_check(x+w-90,y+h-80)
def m_ira(x,y,w,h):
    bgw(x,y,w,h,s=1.3,oy=-760,ox=-250)
    put(IRA,x+300,y+h+460,1.0,P2(IRA,gx=0,gy=0))
    put(YOU,x+660,y+h+360,0.85,P2(YOU,gx=-1,wide=1,mouth="o"))
    big_x(x+w-90,y+h/2)
def m_window(x,y,w,h):
    bgw(x,y,w,h,s=1.6,oy=-560,ox=-200)
    put(YOU,x+330,y+h+360,0.85,P2(YOU,gx=-1,gy=-0.2,hdx=-6))
    big_check(x+w-90,y+h-80)
def m_out(x,y,w,h):
    bgw(x,y,w,h,fn=lambda: bgs2.platform(0.5),s=0.9,oy=-700)
    put(YOU,x+640,y+h+260,0.72,mv(YOU,rig.mv_walk,0.3))
    big_x(x+w-90,y+h/2)
def m_rail(x,y,w,h):
    bgw(x,y,w,h,fn=lambda: bgs2.tambour(0.4),s=0.9,oy=-560)
    prims.tube([(x+120,y+70),(x+w-180,y+70)],16,"#d3d6db")
    put(YOU,x+400,y+h+360,0.85,P2(YOU,L=(-20,520,-1),R=(20,520,-1),kL="fist",kR="fist",gx=0,gy=-0.5))
    big_check(x+w-90,y+h-80)
RULES=[(1,bgs2.wagon,"ПОКАЗАТЬ БИЛЕТ",m_ticket,"СКАЗАТЬ «Я С ДЕДОМ»",m_ded),
       (2,bgs2.wagon,"СМОТРЕТЬ ЕЙ В ГЛАЗА",m_ira,"СМОТРЕТЬ В ОКНО",m_window),
       (3,bgs2.tambour,"ВЫЙТИ В 03:00",m_out,"ДЕРЖАТЬСЯ ЗА ПОРУЧЕНЬ",m_rail)]
def m_window(x,y,w,h):
    bgw(x,y,w,h)
    E(f'<rect x="{x+60}" y="{y+30}" width="{w-220}" height="{h-60}" fill="#0e1424" stroke="#d9d6c4" stroke-width="18"/>')
    for k in range(7):
        bgs2.pine(x+110+k*100,y+h-40,120+(k%3)*40,"#16222a",True,0,"#6d7a8a")
    circle(x+620,y+90,30,"#f3efd8",0)
    put(YOU,x+260,y+h+330,0.8,P2(YOU,gx=1,gy=-0.2))
    big_check(x+w-90,y+h-80)
def m_rail(x,y,w,h):
    bgw(x,y,w,h,fn=lambda: bgs2.tambour(0.4),s=0.9,oy=-560)
    prims.tube([(x+100,y+60),(x+w-200,y+60)],16,"#d3d6db")
    put(YOU,x+400,y+h+230,0.7,P2(YOU,L=(-20,520,-1),R=(20,520,-1),kL="fist",kR="fist",gx=0,gy=-0.3))
    big_check(x+w-90,y+h-80)
RULES[1]=(2,bgs2.wagon,"СМОТРЕТЬ ЕЙ В ГЛАЗА",m_ira,"СМОТРЕТЬ В ОКНО",m_window)
RULES[2]=(3,bgs2.tambour,"ВЫЙТИ В 03:00",m_out,"ДЕРЖАТЬСЯ ЗА ПОРУЧЕНЬ",m_rail)
def m_rail(x,y,w,h):
    bgw(x,y,w,h,fn=lambda: bgs2.tambour(0.4),s=0.9,oy=-560)
    prims.tube([(x+100,y+60),(x+w-200,y+60)],16,"#d3d6db")
    put(YOU,x+400,y+h+230,0.7,P2(YOU,L=(-190,560,-1),R=(190,560,1),kL="fist",kR="fist",gx=0,gy=-0.3,wide=1))
    big_check(x+w-90,y+h-80)
RULES[2]=(3,bgs2.tambour,"ВЫЙТИ В 03:00",m_out,"ДЕРЖАТЬСЯ ЗА ПОРУЧЕНЬ",m_rail)
def m_window(x,y,w,h):
    E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#9aa08a"/>')
    E(f'<rect x="{x}" y="{y+h-120}" width="{w}" height="120" fill="#7d8270"/>')
    wx,wy,ww,wh=x+300,y+28,w-430,h-150
    E(f'<rect x="{wx-14}" y="{wy-14}" width="{ww+28}" height="{wh+28}" rx="26" fill="#d9d6c4" stroke="#1d1b22" stroke-width="5"/>')
    cid=nid("wn"); defs.append(f'<clipPath id="{cid}"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="16"/></clipPath>')
    E(f'<g clip-path="url(#{cid})">')
    E(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="#0f1a33"/>')
    E(f'<rect x="{wx}" y="{wy+wh*0.62}" width="{ww}" height="{wh}" fill="#c9d4e4"/>')
    circle(wx+ww-110,wy+60,32,"#f6f1d6",0)
    E(f'<circle cx="{wx+ww-110}" cy="{wy+60}" r="60" fill="#f6f1d6" opacity="0.15"/>')
    for k in range(9):
        bgs2.pine(wx+20+k*62,wy+wh*0.7,90+(k*37%60),"#14212c",True,0,"#9fb0c4")
    import random as _r; rr=_r.Random(5)
    for k in range(40):
        dot(wx+rr.uniform(0,ww),wy+rr.uniform(0,wh*0.9),rr.uniform(2,4),"#ffffff")
    E(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="none" stroke="#e8f2ff" stroke-width="22" opacity="0.35"/>')
    E('</g>')
    E(f'<line x1="{wx+ww/2}" y1="{wy}" x2="{wx+ww/2}" y2="{wy+wh}" stroke="#d9d6c4" stroke-width="10"/>')
    E(f'<rect x="{wx-30}" y="{wy+wh+12}" width="{ww+60}" height="22" fill="#c8c4b0" stroke="#1d1b22" stroke-width="4"/>')
    E(f'<rect x="{x}" y="{y+h-70}" width="330" height="90" rx="14" fill="#a8332f" stroke="#1d1b22" stroke-width="5"/>')
    put(YOU,x+190,y+h+300,0.78,P2(YOU,gx=1,gy=-0.1,hdx=6))
    E(f'<path d="M {x+250} {y+60} L {wx} {wy+20} L {wx} {wy+wh-20} Z" fill="#9fc2ff" opacity="0.10"/>')
    big_check(x+w-80,y+h-70)
RULES[1]=(2,bgs2.wagon,"СМОТРЕТЬ ЕЙ В ГЛАЗА",m_ira,"СМОТРЕТЬ В ОКНО",m_window)
