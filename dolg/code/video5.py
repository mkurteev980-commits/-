# «ДОЛГ» серия 1 — сборка кадров
import sys, os, json, math, random, subprocess
sys.path.insert(0,"/home/claude")
import rig3b, rig3, prims
from prims import *
from rig2 import draw_char2, base_pose2
import video3 as v3
from video import label, text_w, subtitle, plaque, bubble, cam, big_x, big_check
EASE=lambda t: (lambda u: u*u*(3-2*u))(max(0,min(1,t)))
CAST={c.key:c for c in rig3.make_cast()}
DIMA,PAPA,BIG,THIN,MAMA=(CAST[k] for k in ("dima","papa","big","thin","mama"))
VW,VH=1080,1920
def BG(name,op=1): E(f'<image href="bg/{name}.png" x="0" y="0" width="1080" height="1920" opacity="{op}"/>')
def put(ch,x,yfeet,s,P):
    E(f'<g transform="translate({x-ch.cx*s:.1f},{yfeet-1312*s:.1f}) scale({s:.4f})">'); draw_char2(ch,P); E('</g>')
def pose(ch,t=0,**kw):
    P=base_pose2(ch); P["bob"]=math.sin(t*2.2)*3; P["blink"]=1.0 if (t%3.7)<0.12 else 0.0
    P.update(kw); return P
def cam2(px,py,z): return f'<g transform="translate(540,900) scale({z:.4f}) translate({-px},{-py})">'
def dark(op): E(f'<rect width="1080" height="1920" fill="#06070c" opacity="{op:.2f}"/>')
def vig(op=0.55):
    g=nid("vg"); defs.append(f'<radialGradient id="{g}" cx="50%" cy="45%" r="75%"><stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{op}"/></radialGradient>')
    E(f'<rect width="1080" height="1920" fill="url(#{g})"/>')
def redpulse(t,op=0.25):
    g=nid("rp"); a=op*(0.5+0.5*math.sin(t*6))
    defs.append(f'<radialGradient id="{g}" cx="50%" cy="50%" r="75%"><stop offset="0.55" stop-color="#c8102e" stop-opacity="0"/><stop offset="1" stop-color="#c8102e" stop-opacity="{a:.2f}"/></radialGradient>')
    E(f'<rect width="1080" height="1920" fill="url(#{g})"/>')
def stamp(s,x,y,t,size=78,col="#e5484d",rot=-6):
    k=EASE(t*5); sc=1.6-0.6*k
    if t<0: return
    w=text_w(s,size,800)+60
    E(f'<g opacity="{min(1,k*1.4):.2f}" transform="translate({x},{y}) rotate({rot}) scale({sc:.3f})">')
    E(f'<rect x="{-w/2:.0f}" y="{-size*0.95:.0f}" width="{w:.0f}" height="{size*1.35:.0f}" rx="14" fill="#141217" stroke="{col}" stroke-width="8"/>')
    label(s,size,0,size*0.12,col,800); E('</g>')
def icon_card(t,x,y,title,draw,crossed=True):
    if t<0: return
    k=EASE(t*5); E(f'<g opacity="{k:.2f}" transform="translate({x},{y}) scale({0.7+0.3*k:.3f})">')
    E('<rect x="-150" y="-150" width="300" height="300" rx="28" fill="#f3f1ea" stroke="#1d1b22" stroke-width="8"/>')
    draw(); label(title,30,0,126,"#1d1b22",800)
    if crossed and t>0.25: big_x(0,-10)
    E('</g>')
def tv():
    E('<rect x="-100" y="-100" width="200" height="130" rx="10" fill="#2a2c33" stroke="#1d1b22" stroke-width="6"/><rect x="-86" y="-88" width="172" height="104" rx="6" fill="#4a6a8a"/><path d="M -40 40 L 40 40 L 30 60 L -30 60 Z" fill="#2a2c33" stroke="#1d1b22" stroke-width="5"/>')
def ring():
    E('<ellipse cx="0" cy="-10" rx="70" ry="66" fill="none" stroke="#1d1b22" stroke-width="30"/><ellipse cx="0" cy="-10" rx="70" ry="66" fill="none" stroke="#e5c33a" stroke-width="20"/><path d="M -24 -96 L 0 -126 L 24 -96 L 0 -80 Z" fill="#bfe9ff" stroke="#1d1b22" stroke-width="5"/>')
def phone_icon(screen):
    E('<rect x="-70" y="-120" width="140" height="230" rx="22" fill="#1d1b22"/><rect x="-60" y="-108" width="120" height="200" rx="14" fill="#0f1422"/>'); screen()
def mini(name,vx,vy,vw,vh,extra=None):
    def inner(x,y,w,h):
        E(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vx} {vy} {vw} {vh}" preserveAspectRatio="xMidYMid slice">')
        E(f'<image href="bg/{name}.png" x="0" y="0" width="1080" height="1920"/>')
        if extra: extra()
        E('</svg>')
    return inner
def mini_icon(draw,bgcol="#1b1f2c"):
    def inner(x,y,w,h):
        E(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bgcol}"/>')
        E(f'<g transform="translate({x+w/2},{y+h/2+10}) scale(1.25)">'); draw(); E('</g>')
    return inner
def rule_screen(t,n,bgname,tb,ib,tg,ig,bad_at,good_at):
    BG(bgname); dark(0.62)
    v3.pill_rule(n)
    if t>=bad_at: v3.card2(60,290,960,450,"#e5484d",tb,"НЕЛЬЗЯ",ib,EASE((t-bad_at)*4))
    if t>=good_at: v3.card2(60,790,960,450,"#2fb35a",tg,"МОЖНО",ig,EASE((t-good_at)*4))
def peep_people(t,talk_big=0,thin_phone=0,big_key=0,papa=False):
    c=nid("pc"); defs.append(f'<clipPath id="{c}"><circle cx="540" cy="880" r="500"/></clipPath>')
    E(f'<g clip-path="url(#{c})">')
    if papa: put(PAPA,540,1500,0.95,pose(PAPA,t,gx=0,gy=0.2,mouth="sad"))
    PB=pose(BIG,t,gx=0,gy=0.1,talk=talk_big*abs(math.sin(t*14)))
    if big_key>0: PB["R"]=(70,760-160*big_key,-1); PB["kR"]="fist"
    put(BIG,380,1560,1.02,PB)
    PT=pose(THIN,t,gx=0,gy=0)
    if thin_phone>0: PT["R"]=(20,820-260*thin_phone,-1)
    put(THIN,760,1520,0.95,PT)
    if big_key>0:
        kx,ky=380+(70-0)*1.02*0 , 0
    E('</g>')
    g=nid("fe"); defs.append(f'<radialGradient id="{g}"><stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.85"/></radialGradient>')
    E(f'<circle cx="540" cy="880" r="500" fill="url(#{g})"/>')
def handle_close(t,shake=0):
    BG("hallway"); 
    if shake: 
        ang=math.sin(t*38)*14*shake
        E(f'<g transform="rotate({ang:.1f} 705 1018)"><path d="M 705 1018 L 628 1022" stroke="#1d1b22" stroke-width="30" stroke-linecap="round"/><path d="M 705 1018 L 628 1022" stroke="#e0c48a" stroke-width="20" stroke-linecap="round"/></g>')

# ------------------------------------------------------------- субтитры
TIMES=json.load(open("/home/claude/dolg_times.json"))
RED={"ДОЛГ","ДВА","МИЛЛИОНА.","НЕ","ОТКРЫВАЙ.","УДАЛЯЙ.","ДОКАЗАТЕЛЬСТВА.","КЛЮЧ.","ПАПИН.","ЦЕПОЧКА.","ЦЕПОЧКА","ДВЕНАДЦАТЬ,","ДВЕНАДЦАТЬ","ПАПЫ.","ВЕРНУСЬ».","ДВЕРЬ.","ПОЛИЦИЮ.","ТЕБЯ.","ЧЕТЫРЕ","ОДИН","ВЧЕРА.","ШКОЛА.","КЛАСС.","УЧИШЬСЯ».","ВАННОЙ.","ДВЕРИ.","СТО"}
SUBS=[]
for s,a,b in TIMES:
    ws=s.upper().split(); n=len(ws); chunks=[]; cur=[]
    for w in ws:
        cur.append(w)
        if len(cur)>=4 or w[-1] in ",—": chunks.append(cur); cur=[]
    if cur: chunks.append(cur)
    tot=sum(len(" ".join(c)) for c in chunks); c0=a
    for c in chunks:
        d=(b-a)*len(" ".join(c))/tot; txt=" ".join(c)
        SUBS.append((c0,c0+d+0.12,txt,{w for w in c if w in RED})); c0+=d
def subs_at(t):
    E('<g transform="translate(0,400)">'); subtitle(t,SUBS); E('</g>')

# ------------------------------------------------------------- сцены (абсолютное время T)
def scene(T):
    if T<4.3:     # ХУК
        t=T; E(cam(t/4.3,1.12,1.22,540,1100)); BG("hallway")
        put(DIMA,540,1780,1.05,pose(DIMA,t,gx=0,gy=0,wide=1 if t>2.15 else 0,mouth="o" if t>2.15 else None,shrug=8 if t>2.15 else 0))
        E('</g>'); vig(0.6)
        stamp("ДОЛГ: 2 000 000 ₽",540,520,t-2.2,64)
        if t<0.15: E(f'<rect width="1080" height="1920" fill="#fff" opacity="{1-t/0.15:.2f}"/>')
    elif T<14.2:  # ПРЕДЫСТОРИЯ
        t=T-4.3; z=1.0+0.05*t/9.9
        if T>=12.36: z=1.0+0.5*EASE((T-12.36)/0.8)
        E(cam(1,z,z,880,1620 if T>=12.36 else 1300)); BG("kitchen")
        if T<12.36: put(PAPA,330,1470,0.95,pose(PAPA,t,gx=-0.6,gy=0.8,mouth="sad",tilt=-4))
        E('</g>'); vig(0.6); plaque("МЕСЯЦ НАЗАД",border="#e3b23c")
        if 8.98<=T<12.36: icon_card(T-8.98,260,1160,"ТЕЛЕВИЗОР",tv)
        if 10.54<=T<12.36: icon_card(T-10.54,820,1160,"КОЛЬЦО",ring)
    elif T<19.45: # 23:40 дома один, звонок
        t=T-14.2; E(cam(t/5.2,1.0,1.06,540,700 if T<15.8 else 1100)); BG("hallway")
        ring_=T>=18.38
        put(DIMA,300,1760,0.98,pose(DIMA,t,gx=1 if not ring_ else 0.9,gy=-0.6 if ring_ else 0,wide=1 if ring_ else 0,mouth="o" if ring_ else None,
            bob=(-18*math.exp(-(T-18.38)*6) if ring_ else math.sin(t*2)*3)))
        E('</g>'); vig(0.55); plaque("23:40 · ДОМА ОДИН",border="#e5484d")
        if ring_: stamp("ДЗЫНЬ!",760,620,T-18.38,60,"#e3b23c",8)
    elif T<23.45: # глазок
        t=T-19.45; E(cam(t/4,1.0,1.05,540,880)); BG("peephole"); peep_people(t,talk_big=1 if 21.61<=T<23.14 else 0); E('</g>')
        if T>=21.61: bubble(300,300,480,110,"«Открывай,\nмы от Рустама»",34,who="ШРАМ")
        plaque("ВИД В ГЛАЗОК",border="#5b8ff0")
    elif T<25.45: # ручка дёргается
        t=T-23.45; sh=math.sin(t*40)*6
        E(f'<g transform="translate({sh:.1f},0)">'); E(cam2(668,1000,1.9)); handle_close(t,1); E('</g></g>'); vig(0.6); redpulse(t)
    elif T<29.6: # ПРАВИЛО 1
        t=T-25.45
        rule_screen(T,1,"hallway","ОТКРЫВАТЬ ДВЕРЬ",mini("hallway",200,500,680,380,lambda: put(DIMA,640,1000,0.55,pose(DIMA,t,R=(80,820,-1),kR="open",gx=1))),
                    "МОЛЧАТЬ И НЕ ПОДХОДИТЬ",mini("hallway",0,1000,1080,600,lambda: put(DIMA,200,1560,0.55,pose(DIMA,t,gx=1,mouth="none"))),26.63,27.69)
    elif T<34.7: # «папа должен 2 млн»
        t=T-29.6; E(cam(t/5,1.0,1.06,540,880)); BG("peephole"); peep_people(t,talk_big=1); E('</g>')
        bubble(250,280,580,150,"«Папа твой должен\nдва миллиона»" if T<32.04 else "«Срок вышел вчера.\nОткрой, поговорим»",34,who="ШРАМ")
        n=int(2000000*EASE((T-29.9)/1.8)); stamp(f"{n:,} ₽".replace(","," "),540,1330,T-30.0,70)
    elif T<41.95: # телефон: фото школы
        t=T-34.7
        if T<37.46: z,cx,cy=1.0,540,960
        elif T<40.21: z,cx,cy=1.0+0.55*EASE((T-37.46)/0.6),500,650
        else: z,cx,cy=1.0+0.45*EASE((T-40.21)/0.6),520,1000
        sh=(math.sin(T*90)*5 if 35.84<=T<36.6 else 0)
        E(f'<g transform="translate({sh:.1f},0)">'); E(cam(1,z,z,cx,cy)); BG("phone"); E('</g></g>'); vig(0.4)
        if T<35.84: dark(0.55)
    elif T<48.6: # ПРАВИЛО 2
        def del_scr(): E('<rect x="-40" y="-60" width="80" height="100" rx="8" fill="#e5484d"/>'); label("УДАЛИТЬ",14,0,60,"#fff",800)
        bad=lambda: phone_icon(lambda: (E('<path d="M -30 -50 L 30 -50 L 24 30 L -24 30 Z" fill="#9aa0a8" stroke="#1d1b22" stroke-width="5"/><rect x="-36" y="-64" width="72" height="14" rx="4" fill="#9aa0a8" stroke="#1d1b22" stroke-width="5"/>'),label("УДАЛИТЬ",16,0,66,"#e5484d",800)))
        good=lambda: phone_icon(lambda: (E(f'<circle cx="0" cy="-20" r="30" fill="#e5484d" opacity="{0.5+0.5*((T*2)%2<1)}"/>'),label("REC",22,0,50,"#fff",800)))
        rule_screen(T,2,"phone","УДАЛЯТЬ СООБЩЕНИЯ",mini_icon(bad),"СНИМАТЬ И СОХРАНЯТЬ ВСЁ",mini_icon(good),43.08,44.47)
    elif T<53.7: # запись глазка, Тощий снимает в ответ
        t=T-48.6; up=EASE((T-50.07)/0.8) if T>=50.07 else 0
        E(cam(t/5.1,1.0,1.08,700,700)); BG("peephole"); peep_people(t,thin_phone=up); E('</g>')
        E('<g stroke="#fff" stroke-width="8" fill="none"><path d="M 70 300 L 70 220 L 150 220"/><path d="M 1010 300 L 1010 220 L 930 220"/><path d="M 70 1360 L 70 1440 L 150 1440"/><path d="M 1010 1360 L 1010 1440 L 930 1440"/></g>')
        if (T*2)%2<1.3: E('<circle cx="140" cy="300" r="16" fill="#e5484d"/>')
        label("REC",36,180,314,"#fff",800,anchor="start"); label(f"00:00:{int(T-48.6):02d}",30,930,314,"#fff",800,anchor="start") if False else label(f"00:00:{int(T-48.6):02d}",30,880,314,"#fff",800)
    elif T<60.6: # ключ с брелоком
        t=T-53.7; BG("peephole"); dark(0.78)
        z=1.0+0.25*EASE((T-55.56)/1) if T>=55.56 else 1.0
        sw=math.sin(t*3)*10
        E(f'<g transform="translate(540,880) scale({z:.3f}) rotate({sw:.1f})">')
        E('<path d="M 0 -380 L 0 -120" stroke="#9aa0a8" stroke-width="10"/>')
        E('<circle cx="0" cy="-60" r="70" fill="none" stroke="#1d1b22" stroke-width="30"/><circle cx="0" cy="-60" r="70" fill="none" stroke="#c9cfd5" stroke-width="18"/>')
        E('<g transform="translate(-10,10) rotate(20)"><rect x="-40" y="0" width="80" height="80" rx="30" fill="#c9a466" stroke="#1d1b22" stroke-width="8"/><rect x="-14" y="70" width="28" height="260" fill="#c9a466" stroke="#1d1b22" stroke-width="8"/><path d="M 14 200 L 50 200 L 50 230 L 30 230 L 30 260 L 14 260 M 14 290 L 44 290 L 44 320 L 14 320" fill="#c9a466" stroke="#1d1b22" stroke-width="7"/></g>')
        E('<g transform="translate(60,-60) rotate(-15)"><path d="M 0 40 C -90 -20 -60 -110 0 -60 C 60 -110 90 -20 0 40 Z" transform="translate(110,120) scale(1.3)" fill="#e5484d" stroke="#1d1b22" stroke-width="7"/>')
        label("ПАПЕ",24,110,140,"#fff",800); label("ОТ ДИМЫ",18,110,166,"#fff",800); E('</g>')
        E('</g>'); vig(0.5)
        if T>=56.68: stamp("ПАПИН КЛЮЧ",540,1420,T-56.68,60,"#e3b23c",-4)
    elif T<63.85: # ключ в замке, цепочка спасает
        t=T-60.6; jerk=(math.exp(-(T-62.2)*5)*math.sin((T-62.2)*50)*16 if T>=62.2 else 0)
        E(f'<g transform="translate({jerk:.1f},0)">'); E(cam2(690,930,1.6)); BG("hallway")
        if T>=60.9: E('<g transform="translate(722,935)"><rect x="-6" y="-40" width="12" height="44" fill="#c9a466" stroke="#1d1b22" stroke-width="4"/></g>')
        E('</g></g>'); vig(0.6); redpulse(t,0.2)
    elif T<68.1: # ПРАВИЛО 3
        t=T-63.85
        rule_screen(T,3,"hallway","СТОЯТЬ У ДВЕРИ",mini("hallway",200,500,680,380,lambda: put(DIMA,540,1000,0.55,pose(DIMA,t,gx=0,wide=1,mouth="o"))),
                    "ЗАПЕРЕТЬСЯ В КОМНАТЕ",mini("bathroom",0,900,1080,620,lambda: put(DIMA,820,1560,0.6,pose(DIMA,t,gx=-1,mouth="none"))),64.96,66.92)
    elif T<72.15: # ванная, дрожь
        t=T-68.1; tr=math.sin(t*45)*4
        E(cam(t/4,1.0,1.12,540,1000)); BG("bathroom")
        put(DIMA,540+tr,1820,1.0,pose(DIMA,t,gx=-1,gy=0.2,wide=1,mouth="o",R=(40,860,-1),kR="fist"))
        E('</g>'); vig(0.55); redpulse(t,0.15)
        if T>=70.73: bubble(560,520,420,100,"Позвонить папе?",34,who="ТЫ")
    elif T<79.15: # ПРАВИЛО 4
        bad=lambda: phone_icon(lambda: (label("Папа",24,0,-30,"#fff",800),E('<circle cx="0" cy="40" r="22" fill="#2fb35a"/>')))
        good=lambda: (phone_icon(lambda: (label("112",44,0,-10,"#fff",800),E('<circle cx="0" cy="50" r="22" fill="#2fb35a"/>'))),label("АДРЕС",26,-240,-40,"#fff",800),label("2 ЧЕЛОВЕКА",26,-240,0,"#fff",800),label("КЛЮЧ",26,-240,40,"#fff",800))
        rule_screen(T,4,"bathroom","ЗВОНИТЬ ПАПЕ",mini_icon(bad),"112: АДРЕС · СКОЛЬКО · ЧТО В РУКАХ",mini_icon(good),73.46,75.51)
    elif T<84.65: # 112 + цепочка + батарея
        t=T-79.15
        if T<81.34:
            E(cam(t/2,1.05,1.1,540,1000)); BG("bathroom")
            put(DIMA,540,1820,1.0,pose(DIMA,t,gx=-0.6,wide=1,mouth="none",R=(70,660,-1),kR="fist")); E('</g>'); vig(0.5)
            bubble(150,420,780,110,"«Полиция будет через 12 минут»",34,who="112")
        else:
            jerk=math.sin(T*30)*10*math.exp(-((T-81.34)%1.2)*3)
            E(f'<g transform="translate({jerk:.1f},0)">'); E(cam2(690,880,1.6)); BG("hallway"); E('</g></g>'); vig(0.6); redpulse(t,0.3)
        left=12*60-int(max(0,T-79.2)); stamp(f"{left//60:02d}:{left%60:02d}",540,300,T-79.3,62,"#2fb35a",0)
        if T>=82.77:
            E('<g transform="translate(540,1420)">'); E('<rect x="-90" y="-44" width="170" height="88" rx="16" fill="none" stroke="#fff" stroke-width="10"/><rect x="84" y="-16" width="16" height="32" rx="4" fill="#fff"/>')
            if (T*3)%2<1.4: E('<rect x="-76" y="-30" width="14" height="60" rx="4" fill="#e5484d"/>')
            label("4%",48,0,-70,"#e5484d",800); E('</g>')
    elif T<92.15: # голос папы
        t=T-84.65; E(cam(t/7.5,1.0,1.25,540,900)); BG("bathroom"); dark(0.35)
        put(DIMA,540,1820,1.0,pose(DIMA,t,gx=-1,gy=0,wide=1 if T>87 else 0,mouth="o" if T>87 else "none",blink=0))
        E('</g>'); vig(0.65); redpulse(t,0.3)
        if T>=87.01: bubble(40,360,560,150,"«Сынок… открой.»" if T<88.85 else "«…я не вернусь»",38,who="ПАПА?",tail=(0,1))
    else: # ВЫБОР
        t=T-92.15; BG("hallway"); dark(0.65)
        s="ТВОЙ ВЫБОР"; w=text_w(s,40,800)+60
        E(f'<rect x="{540-w/2:.0f}" y="192" width="{w:.0f}" height="66" rx="33" fill="#141217" stroke="#f2c94c" stroke-width="6"/>'); label(s,40,540,240,"#fff",800)
        if T>=93.47: v3.card2(60,290,960,450,"#3d7bf0","1 · ОТКРЫТЬ ДВЕРЬ","ВАРИАНТ 1",mini("hallway",200,300,680,600,lambda: put(PAPA,540,1500,0.0001,pose(PAPA))),EASE((T-93.47)*4))
        if T>=95.08: v3.card2(60,790,960,450,"#f08a24","2 · ЖДАТЬ ПОЛИЦИЮ","ВАРИАНТ 2",mini("bathroom",0,900,1080,620,lambda: put(DIMA,540,1560,0.6,pose(DIMA,t,gx=-1,mouth="none"))),EASE((T-95.08)*4))
        if T>=98.4:
            left=max(0,5-int(T-98.4)); frac=(T-98.4)%1 if left>0 else 1
            circle(540,1420,70,"#141217",7)
            E(f'<circle cx="540" cy="1420" r="70" fill="none" stroke="#e5484d" stroke-width="12" stroke-dasharray="{440*(1-frac):.0f} 440" transform="rotate(-90 540 1420)"/>')
            label(str(left),72,540,1446,"#fff",800)
            label("ПИШИ В КОММЕНТАХ: 1 ИЛИ 2",44,540,1620,"#fff",800)
    if T<92.15 or T<98.4: subs_at(T)

TOTAL=103.4
def frame(T):
    reset(); prims.DETAIL[0]=False
    scene(T)
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{"".join(defs)}</defs>'+"".join(out)+'</svg>'
def render(i):
    p=f"/home/claude/v5f/f_{i:05d}.png"
    if os.path.exists(p): return
    sp=f"/home/claude/v5f/tmp_{i}.svg"; open(sp,"w").write(frame(i/25))
    subprocess.run(["rsvg-convert","-w","1080","-h","1920",sp,"-o",p],check=True); os.remove(sp)
if __name__=="__main__":
    if sys.argv[1]=="test":
        from PIL import Image
        ts=[float(x) for x in sys.argv[2].split(",")]; ims=[]
        for T in ts:
            sp=f"/home/claude/v5f/test.svg"; open(sp,"w").write(frame(T)); subprocess.run(["rsvg-convert","-w","270",sp,"-o",f"/tmp/t_{T}.png"],check=True); ims.append(Image.open(f"/tmp/t_{T}.png"))
        c=Image.new("RGB",(270*len(ims),480)); [c.paste(im,(k*270,0)) for k,im in enumerate(ims)]; c.save("/tmp/test.png")
    else:
        a,b,step=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
        for i in range(a,b,step): render(i)
