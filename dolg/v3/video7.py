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
S(40.2,42.4,"СООБЩЕНИЕ С НЕЗНАКОМОГО НОМЕРА.",[]); S(42.5,44.9,"ФОТО ТВОЕГО КЛАССА.",["КЛАССА."])
S(45.2,47.4,"КЛЮЧ ВХОДИТ В ЗАМОК.",["ЗАМОК."]); S(47.5,51.8,"ЭТО ПАПИН КЛЮЧ. С ТВОИМ БРЕЛОКОМ.",["ПАПИН"])
S(52.2,54.6,"А ЗА ИХ СПИНАМИ НА ЛЕСТНИЦЕ…",[]); S(54.7,57.8,"СТОИТ ПАПА.",["ПАПА."])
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
    elif T<16.0:  # двор, бег к подъезду, джип
        t=T-11.0; E(cam(t/5,1.0,1.05,540,1400)); BG("courtyard")
        if t<4.0: walk(DIMA,t*1.6,1150,330,0.2*1.6,4.0*1.6,1540,0.62,gx=-1,wide=1,mouth="o")
        E('</g>'); vig(0.3); plaque("ДВОР · 19:10",border="#e3b23c")
        if t>2.3: stamp("777",600,1560,t-2.3,44,"#e5484d",0)
        fade(t,5.0)
    elif T<23.0:  # кухня: папа сидит, Дима заходит
        t=T-16.0; E(cam(t/7,1.0,1.06,540,1200)); BG("kitchen")
        P=pose(PAPA,t,gx=0.2,gy=1,mouth="sad",tilt=-5)
        up=EASE((t-3.0)/0.5) if t>3 else 0
        if t<3.0: P["L"]=(-30,560,1); P["R"]=(30,560,1); P["kL"]=P["kR"]="open"; P["hdy"]=12
        else: P["gx"]=1; P["gy"]=0; P["brow"]=0.3
        put(PAPA,250,1680,0.95,P); table_fg()
        if t<1.8: walk(DIMA,t,1200,860,0.0,1.8,1720,0.95,gx=-1)
        else: put(DIMA,860,1720,0.95,pose(DIMA,t,gx=-1,gy=0.2,talk=abs(math.sin(t*12)) if 1.9<t<3.0 else 0))
        E('</g>'); vig(0.3); plaque("КУХНЯ · 19:30",border="#e3b23c")
        tag(250,860,"ПАПА · СЕРГЕЙ"); tag(860,1000,"ТЫ")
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
    elif T<45.0:  # телефон
        t=T-40.0
        if t<2.4: z,cx,cy=1.0,540,960
        else: z,cx,cy=1.0+0.55*EASE((t-2.4)/0.6),500,650
        sh=(math.sin(T*90)*5 if 0.2<=t<0.9 else 0)
        E(f'<g transform="translate({sh:.1f},0)">'); E(cam(1,z,z,cx,cy)); BG("phone"); E('</g></g>'); vig(0.3)
        fade(t,5.0)
    elif T<52.0:  # ключ в замке → дверь на цепочке → брелок
        t=T-45.0
        if t<4.0:
            op=0 if t<1.6 else 46*EASE((t-1.6)*5); jerk=(math.exp(-(t-1.6)*5)*math.sin((t-1.6)*50)*16 if t>=1.6 else 0)
            E(f'<g transform="translate({jerk:.1f},0)">'); E(cam2(690,930,1.45)); BG("hallway")
            if t>=0.3: E('<g transform="translate(722,935)"><rect x="-6" y="-40" width="12" height="44" fill="#c9a466" stroke="#1d1b22" stroke-width="4"/></g>')
            if op>0: door_gap(op,hand=t>2.0,t=T)
            E('</g></g>'); vig(0.45)
        else:
            V.scene(56.0+(t-4.0))
        fade(t,7.0)
    elif T<58.0:  # ТВИСТ: подъезд — бандиты у двери 47, на лестнице папа
        t=T-52.0; E(cam(t/6,1.0,1.12,600,1000)); BG("stairwell")
        papa_in=EASE((t-2.4)/1.0) if t>2.4 else 0
        if papa_in>0:
            P=pose(PAPA,t,gx=-0.5,gy=0.6,mouth="sad"); E(f'<g opacity="{papa_in:.2f}">'); put(PAPA,880,1500,0.82,P); E('</g>')
        PB=pose(BIG,t,gx=1,gy=0); PB["R"]=(80,880,-1); put(BIG,520,1580,0.92,PB)
        put(THIN,260,1560,0.86,pose(THIN,t,gx=1,mouth="smirk",R=(40,760,-1)))
        E('</g>'); vig(0.4)
        plaque("ПОДЪЕЗД · 23:47",border="#e5484d")
        if t>2.6: tag(880,780,"ПАПА","#e5484d")
        if t>2.7: stamp("ПАПА С НИМИ?",540,600,t-2.7,58,"#e5484d",-4)
        if t>4.2: bubble(420,260,560,110,"«Сынок, открой…»",36,who="ПАПА")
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
