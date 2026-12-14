# «ДОЛГ» серия 1 (v3) — формула «Сына бандита», без озвучки, ~61 с
import sys, os, math, subprocess
sys.path.insert(0,"/home/claude")
import video6 as V6
from video6 import *
TOTAL=61.0
def tag(x,y,s,col="#141217",fg="#fff"):
    w=text_w(s,24,800)+30
    E(f'<rect x="{x-w/2:.0f}" y="{y-34}" width="{w:.0f}" height="44" rx="22" fill="{col}" stroke="#fff" stroke-width="3"/>'); label(s,24,x,y-4,fg,800)
def fade(t,dur,a=0.25):
    if t<a: E(f'<rect width="1080" height="1920" fill="#000" opacity="{1-t/a:.2f}"/>')
    if t>dur-a: E(f'<rect width="1080" height="1920" fill="#000" opacity="{(t-(dur-a))/a:.2f}"/>')
SUBS=[]
def S(a,b,txt,red=()): SUBS.append((a,b,txt,set(red)))
S(0.2,2.0,"ТВОЙ ПАПА ДОЛЖЕН",["ДОЛЖЕН"]); S(2.0,3.6,"БАНДИТАМ 2 000 000.",["2","000","000."])
S(3.6,5.5,"И СЕГОДНЯ ОНИ ЖДУТ ТЕБЯ У ШКОЛЫ.",["ШКОЛЫ."])
S(8.6,10.9,"ОНИ ЗНАЮТ ТВОЁ ИМЯ.",["ИМЯ."])
S(11.2,13.2,"ТЫ БЕЖИШЬ ДОМОЙ.",[]); S(13.3,15.9,"У ПОДЪЕЗДА — ТОТ ЖЕ ЧЁРНЫЙ ДЖИП.",["ДЖИП."])
S(23.2,25.4,"ТЕЛЕВИЗОРА НЕТ УЖЕ НЕДЕЛЮ.",["НЕТ"]); S(25.5,27.9,"А НА КАЛЕНДАРЕ ОБВЕДЕНА ПЯТНИЦА.",["ПЯТНИЦА."])
S(28.2,30.4,"НОЧЬ. МАМА НА СМЕНЕ.",[]); S(30.5,32.9,"ЗВОНОК В ДВЕРЬ.",["ДВЕРЬ."])
S(40.2,42.4,"СООБЩЕНИЕ ОТ ПАПЫ.",["ПАПЫ."]); S(42.5,44.9,"ЗНАЧИТ, ПАПА НЕ С НИМИ?",[])
S(45.2,47.4,"ЗАМОК ПОВОРАЧИВАЕТСЯ САМ.",["САМ."]); S(47.5,51.8,"У НИХ КЛЮЧ ОТ ВАШЕЙ КВАРТИРЫ.",["КЛЮЧ"])
S(52.2,54.6,"А ЗА ИХ СПИНАМИ НА ЛЕСТНИЦЕ…",[]); S(54.7,57.8,"СТОИТ ПАПА.",["ПАПА."])

def door_leaf(th):
    c=math.cos(math.radians(th)); w=144*c; e=144*math.sin(math.radians(th))*0.14
    x0=228; E(f'<path d="M {x0} 1020 L {x0+w:.1f} {1020-e:.1f} L {x0+w:.1f} {1260+e:.1f} L {x0} 1260 Z" fill="#6a3f2c" stroke="#1d1b22" stroke-width="4"/>')
    if w>30:
        E(f'<path d="M {x0+w*0.12:.1f} {1040-e*0.1:.1f} L {x0+w*0.88:.1f} {1040-e*0.9:.1f} L {x0+w*0.88:.1f} {1130-e*0.9:.1f} L {x0+w*0.12:.1f} {1130-e*0.1:.1f} Z" fill="#00000022"/>')
        E(f'<path d="M {x0+w*0.12:.1f} {1150-e*0.1:.1f} L {x0+w*0.88:.1f} {1150-e*0.9:.1f} L {x0+w*0.88:.1f} {1240+e*0.9:.1f} L {x0+w*0.12:.1f} {1240+e*0.1:.1f} Z" fill="#00000022"/>')
        E(f'<rect x="{x0+w-20:.1f}" y="{1130-e:.1f}" width="10" height="34" rx="4" fill="#c9cfd5" stroke="#1d1b22" stroke-width="3"/>')
        E(f'<rect x="{x0+w*0.5-14:.1f}" y="{1060-e*0.5:.1f}" width="28" height="16" fill="#e8e4da" stroke="#1d1b22" stroke-width="2"/>')
def walker(x,y,s,t,col,hair,d=-1):
    a=math.sin(t*7)*0.45; bob=abs(math.sin(t*7))*3*s
    for sg in (1,-1):
        E(f'<path d="M {x:.1f} {y-34*s-bob:.1f} L {x+math.sin(a*sg)*24*s:.1f} {y:.1f}" stroke="#2f3f58" stroke-width="{8*s:.1f}" stroke-linecap="round"/>')
    E(f'<rect x="{x-13*s:.1f}" y="{y-82*s-bob:.1f}" width="{26*s:.1f}" height="{50*s:.1f}" rx="{9*s:.1f}" fill="{col}" stroke="#1d1b22" stroke-width="3"/>')
    E(f'<path d="M {x:.1f} {y-74*s-bob:.1f} L {x+math.sin(-a)*16*s:.1f} {y-44*s-bob:.1f}" stroke="{col}" stroke-width="{7*s:.1f}" stroke-linecap="round"/>')
    E(f'<circle cx="{x:.1f}" cy="{y-98*s-bob:.1f}" r="{15*s:.1f}" fill="#ecc29c" stroke="#1d1b22" stroke-width="3"/>')
    E(f'<path d="M {x-15*s:.1f} {y-100*s-bob:.1f} Q {x:.1f} {y-120*s-bob:.1f} {x+15*s:.1f} {y-100*s-bob:.1f} Z" fill="{hair}"/>')
def person_kid(x,y,s,col,a):
    E(f'<g transform="rotate({math.degrees(-a)*0.5:.1f} {x:.1f} {y:.1f})">')
    E(f'<path d="M {x:.1f} {y:.1f} L {x+18*s:.1f} {y+26*s:.1f}" stroke="#2f3f58" stroke-width="{7*s:.1f}" stroke-linecap="round"/>')
    E(f'<rect x="{x-11*s:.1f}" y="{y-42*s:.1f}" width="{22*s:.1f}" height="{40*s:.1f}" rx="{8*s:.1f}" fill="{col}" stroke="#1d1b22" stroke-width="3"/>')
    E(f'<circle cx="{x:.1f}" cy="{y-56*s:.1f}" r="{13*s:.1f}" fill="#ecc29c" stroke="#1d1b22" stroke-width="3"/></g>')
def phone_msg(t):
    E('<g transform="translate(240,330)">')
    E('<rect x="0" y="0" width="600" height="1180" rx="70" fill="#111216" stroke="#1d1b22" stroke-width="8"/>')
    E('<rect x="22" y="22" width="556" height="1136" rx="52" fill="#e9e6df"/>')
    E('<rect x="22" y="22" width="556" height="150" rx="52" fill="#2b5c8a"/><rect x="22" y="120" width="556" height="52" fill="#2b5c8a"/>')
    E('<circle cx="100" cy="110" r="36" fill="#c9a466" stroke="#fff" stroke-width="4"/>'); label("П",34,100,122,"#fff",800)
    label("Папа",34,155,105,"#fff",800,anchor="start"); label("был(а) только что",22,155,140,"#cfe0f0",800,anchor="start")
    msgs=[(0.3,"Сынок"),(1.0,"Не открывай им."),(1.8,"Что бы ни случилось."),(2.7,"Я скоро буду.")]
    y=300
    for i,(t0,m) in enumerate(msgs):
        if t<t0: break
        k=EASE(min(1,(t-t0)/0.25)); w=text_w(m,38,800)+60
        E(f'<g opacity="{k:.2f}" transform="translate(0,{(1-k)*20:.0f})"><rect x="50" y="{y}" width="{w:.0f}" height="84" rx="26" fill="#fff" stroke="#c9c4b8" stroke-width="2"/>')
        label(m,38,80,y+56,"#1d1b22",800,anchor="start"); label("23:44",20,60+w,y+76,"#8a8f99",800,anchor="start"); E('</g>'); y+=106
    if t>3.2 and int(t*3)%2==0: label("Папа печатает…",30,60,y+40,"#2b5c8a",800,anchor="start")
    E('<rect x="50" y="1060" width="500" height="64" rx="32" fill="#fff" stroke="#c9c4b8" stroke-width="2"/>'); label("Сообщение",26,80,1102,"#a8a296",800,anchor="start")
    E('</g>')
def scene7(T):
    if T<5.5:   # ШКОЛА: Дима выходит из ворот, бандиты ждут
        t=T; E(cam(t/5.5,1.0,1.08,540,1300)); BG("school")
        put(BIG,860,1530,0.78,pose(BIG,t,gx=-0.8,gy=0.2)); put(THIN,990,1510,0.7,pose(THIN,t,gx=-0.8,mouth="smirk"))
        x=walk(DIMA,t,540,420,0.6,3.4,1600,0.82,gx=0.3) if t<3.4 else 420
        if t>=3.4: put(DIMA,420,1600,0.82,pose(DIMA,t,gx=1,gy=0,wide=1,mouth="o"))
        E('</g>'); vig(0.25)
        plaque("ШКОЛА № 14 · 14:30",border="#5b8ff0")
        tag(420,970,"ТЫ · ДИМА") if t>0.8 else None
        if t>1.5: tag(860,850,"ШРАМ","#c8323a"); tag(990,960,"ТОЩИЙ","#c8323a")
        stamp("2 000 000 ₽",540,520,t-2.0,64)
        fade(t,5.5)
    elif T<11.0:  # у ворот: Шрам подходит, Тощий показывает фото
        t=T-5.5; E(cam(1,1.45,1.45,640,1240)); BG("school")
        xb=walk(BIG,t,880,700,0.2,1.6,1560,0.95,gx=-1,gy=0.2) if t<1.6 else 700
        if t>=1.6:
            P=pose(BIG,t,gx=-1,gy=0.2,talk=abs(math.sin(t*12)) if 1.8<t<4.5 else 0); P["R"]=(-60,820,1); P["kR"]="open"; put(BIG,700,1560,0.95,P)
        PT=pose(THIN,t,gx=-1,mouth="smirk"); PT["R"]=(-40,800-120*EASE((t-2.5)/0.6),-1); put(THIN,900,1540,0.88,PT)
        dx=lerp(430,380,EASE((t-3.8)/0.8)); put(DIMA,dx,1640,1.0,pose(DIMA,t,gx=1,gy=-0.2,wide=1,mouth="o" if t>2 else None))
        E('</g>'); vig(0.3)
        if t>1.8: bubble(420,320,620,150,"«Дима? Передай папе:\nсрок — пятница»",34,who="ШРАМ")
        fade(t,5.5)
    elif T<16.0:  # двор: бежит по тротуару → к подъезду → открывает дверь → заходит
        t=T-11.0; E(cam(t/5,1.0,1.04,400,1300)); BG("courtyard")
        # качели с детьми
        for sx,ph in ((925,0.0),(1000,1.7)):
            a=0.55*math.sin(t*3.2+ph); ex,ey=sx+math.sin(a)*110,1180+math.cos(a)*110
            E(f'<path d="M {sx} 1180 L {ex:.0f} {ey:.0f}" stroke="#1d1b22" stroke-width="3"/>')
            person_kid(ex,ey+4,0.8,"#e5484d" if ph==0 else "#5b8ff0",a)
            E(f'<rect x="{ex-16:.0f}" y="{ey-2:.0f}" width="32" height="8" rx="3" fill="#8a5530" stroke="#1d1b22" stroke-width="3"/>')
        # прохожие
        k=min(1,t/5); walker(lerp(1080,760,k),1262,1.05,t,"#6a7a5a","#3a2a22")
        k=min(1,t/5); walker(lerp(470,700,k),lerp(1460,1330,k),lerp(1.35,1.15,k),t+0.4,"#c46a8a","#8a5a2a",d=1)
        if t<2.7: th=0
        elif t<3.9: th=78*EASE(min(1,(t-2.7)/0.35))
        else: th=78*(1-EASE(min(1,(t-3.9)/0.35)))
        if t<3.1: door_leaf(th)
        # Дима
        if t<1.6: walk(DIMA,t*1.25,1180,300,0,2.0,1515,0.6,gx=-1,wide=1,mouth="o")
        elif t<2.5:
            k=(t-1.6)/0.9; y=lerp(1515,1262,k); sc=lerp(0.6,0.40,k)
            P=pose(DIMA,t,gx=-0.2,gy=-0.6,wide=1); a_=math.sin(t*9)
            P["ank"]={-1:(0,-max(0,a_)*34),1:(0,-max(0,-a_)*34)}; P["bob"]=-abs(a_)*10
            put(DIMA,300,y,sc,P)
        elif t<3.8:
            k=max(0,(t-3.1)/0.7); y=lerp(1262,1250,k); sc=lerp(0.40,0.37,k)
            P=pose(DIMA,t,gx=-0.4,gy=-0.8)
            if k>0: a_=math.sin(t*9); P["ank"]={-1:(0,-max(0,a_)*30),1:(0,-max(0,-a_)*30)}
            put(DIMA,300+lerp(0,6,k),y,sc,P)
            if k>0: E(f'<rect x="228" y="1020" width="144" height="240" fill="#0c0d12" opacity="{min(0.97,k*1.2):.2f}"/>')
        else:
            E('<rect x="228" y="1020" width="144" height="240" fill="#0c0d12"/>')
        if t>=3.1: door_leaf(th)
        E('</g>'); vig(0.25); plaque("ДВОР · 19:10",border="#e3b23c")
        if t>2.3: stamp("777",620,1640,t-2.3,44,"#e5484d",0)
        fade(t,5.0)
    elif T<23.0:  # кухня: папа сидит, Дима заходит
        t=T-16.0; E(cam(t/7,1.0,1.06,540,1200)); BG("kitchen")
        P=pose(PAPA,t,gx=0.2,gy=1,mouth="sad",tilt=-5)
        up=EASE((t-3.0)/0.5) if t>3 else 0
        if t<3.0: P["L"]=(-30,560,1); P["R"]=(30,560,1); P["kL"]=P["kR"]="open"; P["hdy"]=12
        else: P["gx"]=1; P["gy"]=0; P["brow"]=0.3
        put(PAPA,250,1680,0.95,P)
        if t<1.8: walk(DIMA,t,1200,840,0.0,1.8,1490,0.82,gx=-1)
        else: put(DIMA,840,1490,0.82,pose(DIMA,t,gx=-1,gy=0.2,talk=abs(math.sin(t*12)) if 1.9<t<3.0 else 0))
        table_fg()
        E('</g>'); vig(0.3); plaque("КУХНЯ · 19:30",border="#e3b23c")
        tag(250,860,"ПАПА · СЕРГЕЙ"); tag(840,830,"ТЫ")
        if 1.9<t<3.6: bubble(520,300,520,110,"«Пап, кто такой Рустам?»",32,who="ТЫ")
        if t>=3.6: bubble(60,300,560,150,"«Не лезь в это.\nИди к себе.»",34,who="ПАПА",tail=(0,1))
        fade(t,7.0)
    elif T<28.0:  # пустое место ТВ + календарь
        t=T-23.0
        if t<2.4: E(cam2(240,830,2.0+0.1*t)); BG("kitchen"); E('</g>')
        else: E(cam2(700,590,2.2+0.15*(t-2.4))); BG("kitchen"); E('</g>')
        vig(0.35); fade(t,5.0,0.18)
    elif T<33.0:  # прихожая ночь, звонок
        t=T-28.0; ring_=t>=2.5; E(cam(t/5,1.0,1.05,540,1100)); BG("hallway")
        if t<2.0: walk(DIMA,t,-150,300,0.2,2.0,1760,0.98,gx=1)
        else: put(DIMA,300,1760,0.98,pose(DIMA,t,gx=1,gy=-0.5 if ring_ else 0,wide=1 if ring_ else 0,mouth="o" if ring_ else None,
                  bob=(-22*math.exp(-(t-2.5)*6) if ring_ else 0)))
        E('</g>'); vig(0.45); plaque("23:40 · ДОМА ОДИН",border="#e5484d")
        if ring_: stamp("ДЗЫНЬ!",760,620,t-2.5,60,"#e3b23c",8)
        fade(t,5.0)
    elif T<40.0:  # к глазку → вид в глазок, удар, реплика
        t=T-33.0
        if t<1.6:
            E(cam(1,1.0,1.0)); BG("hallway"); walk(DIMA,t,300,560,0.0,1.4,1760,0.98,gx=1,wide=1); E('</g>'); vig(0.45)
        else:
            tt=t-1.6; hits=[1.2,1.35]
            sh=sum(math.exp(-(tt-h)*14)*math.sin((tt-h)*60)*8 for h in hits if tt>=h)
            E(f'<g transform="translate({sh:.1f},0)">'); E(cam(tt/5.4,1.0,1.06,540,880)); BG("peephole")
            punch=max([max(0,1-abs(tt-h)/0.08) for h in hits]+[0])
            peep2(tt,talk_big=1 if 2.0<tt<4.8 else 0,punch=punch); E('</g></g>')
            plaque("ВИД В ГЛАЗОК",border="#5b8ff0")
            if 1.2<=tt<1.7: stamp("БАХ!",760,560,tt-1.2,70,"#e5484d",10)
            if tt>2.0: bubble(240,280,620,150,"«Открывай, Дима.\nМы знаем, что ты один»",34,who="ШРАМ")
        fade(t,7.0)
    elif T<45.0:  # сообщение от папы
        t=T-40.0; sh=(math.sin(T*90)*5 if 0.0<=t<0.7 else 0)
        E(f'<g transform="translate({sh:.1f},0)">'); E(cam2(540,960,1.0+0.04*t)); BG("hallway"); E('</g>')
        E('<rect width="1080" height="1920" fill="#05060a" opacity="0.6"/>')
        phone_msg(t); E('</g>'); vig(0.3)
        fade(t,5.0)
    elif T<52.0:  # ключ в замке → дверь на цепочке → брелок
        t=T-45.0
        if True:
            op=0 if t<1.6 else 46*EASE((t-1.6)*5); jerk=(math.exp(-(t-1.6)*5)*math.sin((t-1.6)*50)*16 if t>=1.6 else 0)
            E(f'<g transform="translate({jerk:.1f},0)">'); E(cam2(690,930,1.45)); BG("hallway")
            if t>=0.3: E('<g transform="translate(722,935)"><rect x="-6" y="-40" width="12" height="44" fill="#c9a466" stroke="#1d1b22" stroke-width="4"/></g>')
            if op>0: door_gap(op,hand=t>2.0,t=T)
            E('</g></g>'); vig(0.45)
        if t>4.2: stamp("ЦЕПОЧКА!",540,520,t-4.2,60,"#e5484d",-5)
        fade(t,7.0)
    elif T<58.0:  # ТВИСТ: подъезд — дверь 47 на цепочке, бандиты, на лестнице папа
        t=T-52.0; E(cam(t/6,1.0,1.08,600,1000)); BG("stairwell")
        E('<path d="M 940 584 L 978 588 L 978 1436 L 940 1440 Z" fill="#07080c"/>')
        E('<rect x="952" y="700" width="22" height="160" fill="#e3b23c" opacity="0.85"/>')   # Дима за щелью
        E('<path d="M 930 960 L 990 952" stroke="#1d1b22" stroke-width="9"/><path d="M 930 960 L 990 952" stroke="#d6dbe0" stroke-width="5" stroke-dasharray="12 5"/>')
        papa_in=EASE((t-2.4)/1.0) if t>2.4 else 0
        if papa_in>0:
            P=pose(PAPA,t,gx=1,gy=0.6,mouth="sad",talk=abs(math.sin(t*11)) if t>4.2 else 0); E(f'<g opacity="{papa_in:.2f}">'); put(PAPA,lerp(60,220,papa_in),1470,0.74,P); E('</g>')
        put(THIN,560,1570,0.86,pose(THIN,t,gx=1,mouth="smirk"))
        PB=pose(BIG,t,gx=1,gy=0); PB["R"]=(120,860,-1); put(BIG,780,1590,0.92,PB)
        E('</g>'); vig(0.4)
        plaque("ПОДЪЕЗД · 23:47",border="#e5484d")
        if t>2.6: tag(220,760,"ПАПА","#e5484d")
        if t>2.7: stamp("ПАПА С НИМИ?",540,600,t-2.7,58,"#e5484d",-4)
        if t>4.2: bubble(300,220,600,150,"«Сынок, сними\nцепочку…»",36,who="ПАПА")
    else:  # конец
        t=T-58.0; E('<rect width="1080" height="1920" fill="#0b0a0d"/>')
        label("ПРОДОЛЖЕНИЕ",78,540,860,"#fff",800); label("СЛЕДУЕТ…",78,540,950,"#fff",800)
        label("СЕРИЯ 2 — ЗАВТРА",40,540,1040,"#e5484d",800); label("ДОЛГ · СЕРИЯ 1",28,540,1100,"#8a8f99",800)
        if t<0.3: E(f'<rect width="1080" height="1920" fill="#000" opacity="{1-t/0.3:.2f}"/>')
        return
    E('<g transform="translate(0,400)">'); subtitle(T,SUBS); E('</g>')
def frame7(T):
    reset(); prims.DETAIL[0]=False; scene7(T)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{"".join(defs)}</defs>'+"".join(out)+'</svg>'
if __name__=="__main__":
    os.makedirs("/home/claude/v8f",exist_ok=True)
    if sys.argv[1]=="test":
        from PIL import Image
        ts=[float(x) for x in sys.argv[2].split(",")]; ims=[]
        for T in ts:
            sp="/home/claude/v5f/t7.svg"; open(sp,"w").write(frame7(T)); subprocess.run(["rsvg-convert","-w","216",sp,"-o",f"/tmp/t7_{T}.png"],check=True); ims.append(Image.open(f"/tmp/t7_{T}.png"))
        c=Image.new("RGB",(216*len(ims),384)); [c.paste(im,(k*216,0)) for k,im in enumerate(ims)]; c.save("/tmp/test7.png")
    else:
        a,b,st=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
        for i in range(a,b,st):
            p=f"/home/claude/v8f/f_{i:05d}.png"
            if os.path.exists(p): continue
            sp=f"/home/claude/v5f/t7_{i}.svg"; open(sp,"w").write(frame7(i/25))
            subprocess.run(["rsvg-convert","-w","1080","-h","1920",sp,"-o",p],check=True); os.remove(sp)
