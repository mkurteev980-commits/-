# «ДОЛГ» серия 1 — v2: без правил 3/4, движения, детальные правила
import sys, os, math, subprocess
sys.path.insert(0,"/home/claude")
import video5 as V
from video5 import *
CUTS=[]
TOTAL=93.6
def told(tn):
    t=tn
    for a,b in CUTS:
        if t>=a: t+=b-a
    return t
def lerp(a,b,k): return a+(b-a)*k
def walk(ch,t,x0,x1,t0,t1,yf,s,**kw):
    """идёт из x0 в x1 за t0..t1, возвращает x и позу"""
    k=max(0,min(1,(t-t0)/(t1-t0))); x=lerp(x0,x1,EASE(k) if kw.pop("ease",False) else k)
    P=pose(ch,t,**kw)
    if 0<k<1:
        ph=t*9; a=math.sin(ph)
        P["ank"]={-1:(0,-max(0,a)*34),1:(0,-max(0,-a)*34)}
        P["bob"]=-abs(a)*10
        L,R=P["L"],P["R"]; P["L"]=(L[0]+a*30,L[1],L[2]); P["R"]=(R[0]-a*30,R[1],R[2])
    put(ch,x,yf,s,P); return x
def table_fg(): # передний план стола на кухне поверх героя
    c=nid("tf"); defs.append(f'<clipPath id="{c}"><rect x="0" y="1476" width="1080" height="444"/></clipPath>')
    E(f'<image href="bg/kitchen.png" x="0" y="0" width="1080" height="1920" clip-path="url(#{c})"/>')
def door_gap(open_px, hand=False, t=0):
    """дверь приоткрыта на цепочке: тёмная щель у правого края + натянутая цепь + рука в перчатке"""
    x=780-open_px
    E(f'<path d="M {x} 372 L 782 372 L 782 1478 L {x} 1478 Z" fill="#07080c"/>')
    E(f'<path d="M {x-14} 372 L {x} 372 L {x} 1478 L {x-14} 1478 Z" fill="#4e2d1e" stroke="#1d1b22" stroke-width="4"/>')
    E(f'<path d="M 650 874 L 826 862" stroke="#1d1b22" stroke-width="9"/><path d="M 650 874 L 826 862" stroke="#d6dbe0" stroke-width="5" stroke-dasharray="14 6"/>')
    if hand:
        wig=math.sin(t*18)*10
        E(f'<g transform="translate({x+10+wig:.0f},{820+wig*0.5:.0f})"><path d="M 0 0 L -90 -10 Q -120 0 -110 30 L -20 40 Z" fill="#1d1f26" stroke="#1d1b22" stroke-width="5"/>'
          f'<path d="M -110 0 L -140 -6 M -112 14 L -146 14 M -110 28 L -140 34" stroke="#1d1f26" stroke-width="14" stroke-linecap="round"/></g>')

# ------------------------------------------------- карточки правил (сцены с фонами)
def r1_bad(x,y,w,h):
    E(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="60 560 960 400" preserveAspectRatio="xMidYMid slice">'); BG("hallway")
    E('<path d="M 300 370 L 700 370 L 700 1480 L 300 1480 Z" fill="#20262a"/>')
    E('<rect x="300" y="370" width="400" height="1110" fill="#3f5a4a" opacity="0.7"/><circle cx="500" cy="420" r="30" fill="#fff2c4"/>')
    put(BIG,440,1420,0.95,pose(BIG,0,gx=0.6,gy=0.2)); put(THIN,640,1330,0.85,pose(THIN,0,gx=0.6,mouth="smirk"))
    E('<path d="M 700 370 L 800 330 L 800 1520 L 700 1480 Z" fill="#6a3f2c" stroke="#1d1b22" stroke-width="6"/>')
    put(DIMA,880,1230,0.85,pose(DIMA,0,gx=-1,wide=1,mouth="o",L=(-120,880,1),kL="open"))
    E('</svg>')
def r1_good(x,y,w,h):
    E(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="60 560 960 400" preserveAspectRatio="xMidYMid slice">'); BG("hallway")
    put(DIMA,230,1230,0.85,pose(DIMA,0,gx=1,mouth="none",R=(12,700,-1),kR="point"))
    label("ТУК-ТУК",54,560,720,"#e5484d",800)
    E('</svg>')
    E(f'<rect x="{x+w-230}" y="{y+h-70}" width="210" height="50" rx="25" fill="#2fb35a" stroke="#1d1b22" stroke-width="4"/>'); label("ЦЕПОЧКА ✓".replace("✓",""),24,x+w-125,y+h-36,"#fff",800)
def r2_bad(x,y,w,h):
    E(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="180 430 720 336" preserveAspectRatio="xMidYMid slice">'); BG("phone")
    E('<rect x="0" y="0" width="1080" height="1920" fill="#000" opacity="0.45"/>')
    E('<rect x="290" y="560" width="500" height="200" rx="26" fill="#2a2f3d" stroke="#1d1b22" stroke-width="5"/>')
    label("Удалить чат?",34,540,620,"#fff",800)
    E('<rect x="320" y="650" width="440" height="80" rx="18" fill="#e5484d"/>'); label("Удалить",34,540,703,"#fff",800)
    E('</svg>')
def r2_good(x,y,w,h):
    E(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="120 560 960 400" preserveAspectRatio="xMidYMid slice">'); BG("hallway")
    P=pose(DIMA,0,gx=1,gy=-0.2,mouth="none",R=(150,700,-1),kR="fist"); put(DIMA,400,1230,0.85,P)
    E('<g transform="translate(560,640) rotate(-8)"><rect x="-44" y="-74" width="88" height="148" rx="14" fill="#1d1b22"/><rect x="-36" y="-64" width="72" height="128" rx="8" fill="#2a3346"/>'
      '<circle cx="0" cy="-10" r="18" fill="#e5484d"/></g>')
    label("REC",26,560,710,"#fff",800)
    E('</svg>')
    E(f'<rect x="{x+w-260}" y="{y+h-70}" width="240" height="50" rx="25" fill="#2fb35a" stroke="#1d1b22" stroke-width="4"/>'); label("СОХРАНЕНО",24,x+w-140,y+h-36,"#fff",800)
def r3_bad(x,y,w,h):
    E(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="200 560 960 400" preserveAspectRatio="xMidYMid slice">'); BG("hallway"); door_gap(46,hand=True,t=0.3)
    put(DIMA,560,1230,0.85,pose(DIMA,0,gx=1,wide=1,mouth="o",R=(90,860,1),kR="open")); E('</svg>')
def r3_good(x,y,w,h):
    E(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 520 1080 450" preserveAspectRatio="xMidYMid slice">'); BG("bathroom")
    put(DIMA,620,1250,0.85,pose(DIMA,0,gx=-1,mouth="none",L=(-60,900,1),kL="fist")); E('</svg>')
    E(f'<rect x="{x+w-250}" y="{y+h-70}" width="230" height="50" rx="25" fill="#2fb35a" stroke="#1d1b22" stroke-width="4"/>'); label("ЩЕКОЛДА",24,x+w-135,y+h-36,"#fff",800)
def phone_in_hand(x,y,txt,col="#2fb35a",ang=-8):
    E(f'<g transform="translate({x},{y}) rotate({ang})"><rect x="-50" y="-86" width="100" height="172" rx="16" fill="#1d1b22"/><rect x="-42" y="-76" width="84" height="152" rx="10" fill="#0f1422"/>')
    label(txt,26 if len(txt)>3 else 36,0,-6,"#fff",800); E(f'<circle cx="0" cy="44" r="18" fill="{col}"/></g>')
def r4_bad(x,y,w,h):
    E(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 520 1080 450" preserveAspectRatio="xMidYMid slice">'); BG("bathroom")
    put(DIMA,420,1250,0.85,pose(DIMA,0,gx=1,gy=0.4,mouth="sad",R=(140,820,-1),kR="fist")); phone_in_hand(600,800,"Папа"); E('</svg>')
def r4_good(x,y,w,h):
    E(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 520 1080 450" preserveAspectRatio="xMidYMid slice">'); BG("bathroom")
    put(DIMA,300,1250,0.85,pose(DIMA,0,gx=1,mouth="talk",talk=0.5,R=(60,620,-1),kR="fist"))
    E('<rect x="560" y="600" width="440" height="300" rx="24" fill="#141217" stroke="#2fb35a" stroke-width="6"/>')
    for i,tx in enumerate(("📍 АДРЕС: КВ. 47","👥 ИХ ДВОЕ","🔑 КЛЮЧ ОТ ДВЕРИ")): label(tx.split(" ",1)[1],34,590,670+i*80,"#fff",800,anchor="start"); E(f'<circle cx="980" cy="{658+i*80}" r="14" fill="#2fb35a"/>')
    E('</svg>')
def rule_screen2(T,n,bgname,tb,ib,tg,ig,bad_at,good_at):
    BG(bgname); dark(0.5)
    g=nid("rg"); defs.append(f'<radialGradient id="{g}" cx="50%" cy="30%" r="60%"><stop offset="0" stop-color="#e5484d" stop-opacity="0.25"/><stop offset="1" stop-color="#e5484d" stop-opacity="0"/></radialGradient>')
    E(f'<rect width="1080" height="1920" fill="url(#{g})"/>')
    v3.pill_rule(n)
    if T>=bad_at: v3.card2(50,290,980,470,"#e5484d",tb,"НЕЛЬЗЯ",ib,EASE((T-bad_at)*4))
    if T>=good_at: v3.card2(50,800,980,470,"#2fb35a",tg,"МОЖНО",ig,EASE((T-good_at)*4))

# ------------------------------------------------- сцены (T = исходное время озвучки)
def scene(T):
    if T<4.3:     # ХУК: удар в дверь, Дима отскакивает
        t=T; hit=T>=2.15; k=EASE((T-2.15)*4) if hit else 0
        jit=(math.sin(T*70)*10*math.exp(-(T-2.15)*4) if hit else 0)
        E(f'<g transform="translate({jit:.1f},0)">'); E(cam(t/4.3,1.12,1.22,540,1100)); BG("hallway")
        P=pose(DIMA,t,gx=0,gy=0,wide=1 if hit else 0,mouth="o" if hit else None,shrug=10*k,
               L=(-40,760,1) if hit else (-96,1004,1),R=(40,760,1) if hit else (96,1004,1),kL="open" if hit else "fist",kR="open" if hit else "fist")
        put(DIMA,540,1780+30*k,1.05,P); E('</g></g>'); vig(0.6)
        stamp("ДОЛГ: 2 000 000 ₽",540,520,t-2.2,64)
        if t<0.15: E(f'<rect width="1080" height="1920" fill="#fff" opacity="{1-t/0.15:.2f}"/>')
    elif T<14.2:  # ПРЕДЫСТОРИЯ: папа заходит, садится, голова в руках
        t=T-4.3
        if T<12.36:
            E(cam(t/8,1.0,1.06,540,1200)); BG("kitchen")
            if T<6.0: walk(PAPA,T,1150,250,4.3,6.0,1470,0.95,gx=-1,gy=0.6,mouth="sad")
            else:
                k=EASE((T-6.0)/0.7); P=pose(PAPA,t,gx=0,gy=1,mouth="sad",tilt=-6*k)
                if T>6.9:
                    kk=EASE((T-6.9)/0.6); P["L"]=(lerp(-60,-30,kk),lerp(940,560,kk),1); P["R"]=(lerp(108,30,kk),lerp(930,560,kk),1); P["kL"]=P["kR"]="open"; P["hdy"]=12*kk
                put(PAPA,250,1470+210*k,0.95,P)
            table_fg(); E('</g>')
        else:
            z=1.0+0.5*EASE((T-12.36)/0.8); E(cam(1,z,z,880,1620)); BG("kitchen"); E('</g>')
        vig(0.6); plaque("МЕСЯЦ НАЗАД",border="#e3b23c")
        if 8.98<=T<12.36: icon_card(T-8.98,700,700,"ТЕЛЕВИЗОР",tv)
        if 10.54<=T<12.36: icon_card(T-10.54,700,1080,"КОЛЬЦО",ring)
    elif T<19.45: # 23:40, звонок, идёт к глазку
        t=T-14.2; E(cam(t/5.2,1.0,1.06,540,700 if T<15.8 else 1100)); BG("hallway")
        ring_=T>=18.38
        if T<15.6: x=walk(DIMA,T,-200,260,14.3,15.6,1760,0.98,gx=1)
        elif T<18.6:
            put(DIMA,260,1760,0.98,pose(DIMA,t,gx=0.9 if not ring_ else 1,gy=-0.6 if ring_ else 0.2,wide=1 if ring_ else 0,mouth="o" if ring_ else None,
                bob=(-22*math.exp(-(T-18.38)*6) if ring_ else math.sin(t*2)*3)))
        else:
            x=walk(DIMA,T,260,560,18.6,19.3,1760,0.98,gx=1,wide=1)
        E('</g>'); vig(0.55); plaque("23:40 · ДОМА ОДИН",border="#e5484d")
        if ring_: stamp("ДЗЫНЬ!",760,620,T-18.38,60,"#e3b23c",8)
    elif T<23.45: # глазок: Шрам бьёт кулаком в дверь
        t=T-19.45; hitt=[21.0,21.13,21.27]
        sh=sum(math.exp(-(T-h)*14)*math.sin((T-h)*60)*8 for h in hitt if T>=h)
        E(f'<g transform="translate({sh:.1f},{sh*0.4:.1f})">'); E(cam(t/4,1.0,1.05,540,880)); BG("peephole")
        punch=max([max(0,1-abs(T-h)/0.08) for h in hitt]+[0])
        peep2(t,talk_big=1 if 21.61<=T<23.14 else 0,punch=punch); E('</g></g>')
        if T>=21.61: bubble(300,300,480,110,"«Открывай,\nмы от Рустама»",34,who="ШРАМ")
        if 21.0<=T<21.6: stamp("БАХ!",760,560,T-21.0,70,"#e5484d",10)
        plaque("ВИД В ГЛАЗОК",border="#5b8ff0")
    elif T<25.45: # ручка дёргается, Дима пятится
        t=T-23.45; sh=math.sin(t*40)*6
        E(f'<g transform="translate({sh:.1f},0)">'); E(cam2(600,1000,1.35)); handle_close(t,1)
        x=lerp(560,330,EASE((T-23.6)/1.2)); put(DIMA,x,1780,0.98,pose(DIMA,t,gx=1,wide=1,mouth="o",L=(-40,780,1),kL="open"))
        E('</g></g>'); vig(0.6); redpulse(t)
    elif T<29.6: # ПРАВИЛО 1
        rule_screen2(T,1,"hallway","ОТКРЫВАТЬ ДВЕРЬ",r1_bad,"МОЛЧАТЬ · ДВЕРЬ НА ЦЕПОЧКЕ",r1_good,26.63,27.69)
    elif T<34.7: # «папа должен 2 млн», кулак в дверь на «срок вышел»
        t=T-29.6; hitt=[32.04,32.2]
        sh=sum(math.exp(-(T-h)*14)*math.sin((T-h)*60)*8 for h in hitt if T>=h)
        E(f'<g transform="translate({sh:.1f},0)">'); E(cam(t/5,1.0,1.06,540,880)); BG("peephole")
        punch=max([max(0,1-abs(T-h)/0.08) for h in hitt]+[0])
        peep2(t,talk_big=1,punch=punch); E('</g></g>')
        bubble(250,280,580,150,"«Папа твой должен\nдва миллиона»" if T<32.04 else "«Срок вышел вчера.\nОткрой, поговорим»",34,who="ШРАМ")
        n=int(2000000*EASE((T-29.9)/1.8)); stamp(f"{n:,} ₽".replace(","," "),540,1330,T-30.0,70)
    elif T<41.95:
        V.scene(T)
        return
    elif T<48.6: # ПРАВИЛО 2
        rule_screen2(T,2,"phone","УДАЛЯТЬ ПЕРЕПИСКУ",r2_bad,"СНИМАТЬ ГЛАЗОК · СОХРАНЯТЬ ВСЁ",r2_good,43.08,44.47)
    elif T<53.7: # REC: Тощий снимает в ответ
        t=T-48.6; up=EASE((T-50.07)/0.8) if T>=50.07 else 0
        E(cam(t/5.1,1.0,1.08,700,700)); BG("peephole"); peep2(t,thin_phone=up); E('</g>')
        E('<g stroke="#fff" stroke-width="8" fill="none"><path d="M 70 300 L 70 220 L 150 220"/><path d="M 1010 300 L 1010 220 L 930 220"/><path d="M 70 1360 L 70 1440 L 150 1440"/><path d="M 1010 1360 L 1010 1440 L 930 1440"/></g>')
        if (T*2)%2<1.3: E('<circle cx="140" cy="300" r="16" fill="#e5484d"/>')
        label("REC",36,180,314,"#fff",800,anchor="start"); label(f"00:00:{int(T-48.6):02d}",30,880,314,"#fff",800)
    elif T<60.6:
        V.scene(T); return
    elif T<63.7: # ключ в замке, дверь открывается на цепочку, рука в щели
        t=T-60.6; op=0 if T<62.2 else 46*EASE((T-62.2)*5)
        jerk=(math.exp(-(T-62.2)*5)*math.sin((T-62.2)*50)*16 if T>=62.2 else 0)
        E(f'<g transform="translate({jerk:.1f},0)">'); E(cam2(690,930,1.45)); BG("hallway")
        if T>=60.9: E('<g transform="translate(722,935)"><rect x="-6" y="-40" width="12" height="44" fill="#c9a466" stroke="#1d1b22" stroke-width="4"/></g>')
        if op>0: door_gap(op,hand=T>62.5,t=T)
        E('</g></g>'); vig(0.6); redpulse(t,0.25)
    elif T<68.1: # ПРАВИЛО 3
        rule_screen2(T,3,"hallway","СТОЯТЬ У ДВЕРИ",r3_bad,"УЙТИ И ЗАПЕРЕТЬСЯ",r3_good,64.96,66.92)
    elif T<69.65: # бежит в ванную
        t=T-68.1; E(cam(1,1.0,1.0)); BG("hallway"); door_gap(46,hand=True,t=T)
        walk(DIMA,T,520,1300,68.1,69.5,1780,0.98,gx=1,wide=1,mouth="o"); E('</g>'); vig(0.55)
    elif T<72.02: # ванная: захлопнул, дрожит, хочет звонить папе → набирает 112
        t=T-69.65; tr=math.sin(t*45)*4
        E(cam(t/2.4,1.0,1.1,540,1000)); BG("bathroom")
        P=pose(DIMA,t,gx=-1,gy=0.2,wide=1,mouth="o",R=(60,820-80*EASE((T-71.0)*2),-1),kR="fist")
        put(DIMA,540+tr,1820,1.0,P); E('</g>'); vig(0.55); redpulse(t,0.15)
        if T>=70.73: bubble(560,520,420,100,"Позвонить папе?",34,who="ТЫ")
        if T>=71.4:
            E('<g transform="translate(820,1250) rotate(-8)">'); E('<rect x="-60" y="-100" width="120" height="200" rx="18" fill="#1d1b22"/><rect x="-50" y="-88" width="100" height="176" rx="12" fill="#0f1422"/>')
            label("112",40,0,0,"#fff",800); E('<circle cx="0" cy="54" r="20" fill="#2fb35a"/></g>')
    elif T<79.05: # ПРАВИЛО 4
        rule_screen2(T,4,"bathroom","ЗВОНИТЬ ПАПЕ",r4_bad,"112 · ГОВОРИ ЧЁТКО",r4_good,73.46,75.51)
    elif T<84.65:
        t=T-79.05
        if T<81.34:
            E(cam(t/2,1.05,1.1,540,1000)); BG("bathroom")
            put(DIMA,540,1820,1.0,pose(DIMA,t,gx=-0.6,wide=1,mouth="none",R=(70,660,-1),kR="fist")); E('</g>'); vig(0.5)
            bubble(150,420,780,110,"«Полиция будет через 12 минут»",34,who="112")
        else:
            jerk=math.sin(T*30)*10*math.exp(-((T-81.34)%1.2)*3)
            E(f'<g transform="translate({jerk:.1f},0)">'); E(cam2(690,880,1.45)); BG("hallway"); door_gap(40+math.sin(T*8)*8,hand=True,t=T); E('</g></g>'); vig(0.6); redpulse(t,0.3)
        left=12*60-int(max(0,T-79.2)); stamp(f"{left//60:02d}:{left%60:02d}",540,300,T-79.3,62,"#2fb35a",0)
        if T>=82.77:
            E('<g transform="translate(540,1420)">'); E('<rect x="-90" y="-44" width="170" height="88" rx="16" fill="none" stroke="#fff" stroke-width="10"/><rect x="84" y="-16" width="16" height="32" rx="4" fill="#fff"/>')
            if (T*3)%2<1.4: E('<rect x="-76" y="-30" width="14" height="60" rx="4" fill="#e5484d"/>')
            label("4%",48,0,-70,"#e5484d",800); E('</g>')
    elif T<92.15: # голос папы: Дима медленно идёт к щеколде и тянет руку
        t=T-84.65; E(cam(t/7.5,1.0,1.2,400,1000)); BG("bathroom"); dark(0.35)
        if T<88.5: put(DIMA,540,1820,1.0,pose(DIMA,t,gx=-1,gy=0,wide=1 if T>87 else 0,mouth="o" if T>87 else "none",blink=0))
        else:
            if T<90.3: x=walk(DIMA,T,540,300,88.5,90.3,1820,1.0,gx=-1,mouth="sad")
            else:
                k=EASE((T-90.3)/1.2); P=pose(DIMA,t,gx=-1,gy=-0.2,mouth="sad",L=(lerp(-96,-230,k),lerp(1004,900,k),1),kL="open")
                E('<rect width="1080" height="1920" fill="#000" opacity="0"/>'); put(DIMA,300,1820,1.0,P)
        E('</g>'); vig(0.65); redpulse(t,0.3)
        if T>=87.01: bubble(40,360,560,150,"«Сынок… открой.»" if T<88.85 else "«…я не вернусь»",38,who="ПАПА?",tail=(0,1))
    else: # КЛИФФХЭНГЕР
        t=T-92.15; BG("bathroom"); put(DIMA,300,1820,1.0,pose(DIMA,10,gx=-1,gy=-0.2,mouth="sad",L=(-230,900,1),kL="open"))
        dark(min(0.85,0.35+t*0.4)); vig(0.7)
        if t>0.3: stamp("ПРОДОЛЖЕНИЕ СЛЕДУЕТ…",540,900,t-0.3,54,"#e5484d",-3)
        return
    subs_at(T)

def peep2(t,talk_big=0,thin_phone=0,punch=0):
    c=nid("pc"); defs.append(f'<clipPath id="{c}"><circle cx="540" cy="880" r="500"/></clipPath>')
    E(f'<g clip-path="url(#{c})">')
    PB=pose(BIG,t,gx=0,gy=0.1,talk=talk_big*abs(math.sin(t*14)),brow=0)
    if punch>0: PB["R"]=(40,lerp(900,640,punch),-1); PB["kR"]="fist"
    put(BIG,380,1560+(-20*punch),1.02+0.12*punch,PB)
    PT=pose(THIN,t,gx=0,gy=0,mouth="smirk")
    if thin_phone>0: PT["R"]=(20,820-260*thin_phone,-1)
    put(THIN,760,1520,0.95,PT)
    E('</g>')
    g=nid("fe"); defs.append(f'<radialGradient id="{g}"><stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.85"/></radialGradient>')
    E(f'<circle cx="540" cy="880" r="500" fill="url(#{g})"/>')

def frame(tn):
    reset(); prims.DETAIL[0]=False
    scene(told(tn))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{"".join(defs)}</defs>'+"".join(out)+'</svg>'
def render(i):
    p=f"/home/claude/v6f/f_{i:05d}.png"
    if os.path.exists(p): return
    sp=f"/home/claude/v5f/tmp6_{i}.svg"; open(sp,"w").write(frame(i/25))
    subprocess.run(["rsvg-convert","-w","1080","-h","1920",sp,"-o",p],check=True); os.remove(sp)
# убрать одиночные «—» из субтитров
_new=[]
for s in V.SUBS:
    if s[2].strip("— ")=="" and _new:
        a,b,txt,red=_new[-1]; _new[-1]=(a,s[1],txt,red)
    else: _new.append(s)
V.SUBS[:]=_new

if __name__=="__main__":
    os.makedirs("/home/claude/v6f",exist_ok=True)
    if sys.argv[1]=="test":
        from PIL import Image
        ts=[float(x) for x in sys.argv[2].split(",")]; ims=[]
        for T in ts:  # T — исходное время
            reset(); prims.DETAIL[0]=False; scene(T)
            svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{"".join(defs)}</defs>'+"".join(out)+'</svg>'
            sp="/home/claude/v5f/test6.svg"; open(sp,"w").write(svg); subprocess.run(["rsvg-convert","-w","270",sp,"-o",f"/tmp/t6_{T}.png"],check=True); ims.append(Image.open(f"/tmp/t6_{T}.png"))
        c=Image.new("RGB",(270*len(ims),480)); [c.paste(im,(k*270,0)) for k,im in enumerate(ims)]; c.save("/tmp/test6.png")
    else:
        a,b,step=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
        for i in range(a,b,step): render(i)
