import sys, os, json, subprocess
sys.path.insert(0,"/home/claude")
import video3 as v, prims
from prims import E, defs, out
PH0=[(0.07,"ТЫ ПРОСНУЛСЯ В ПОСЛЕДНЕЙ ЭЛЕКТРИЧКЕ."),(2.3,None),(2.4,"ВСЕ ПАССАЖИРЫ СПЯТ —"),(4.04,"С ОТКРЫТЫМИ ГЛАЗАМИ."),(5.5,None),
(5.6,"МАШИНИСТ ОБЪЯВЛЯЕТ СТАНЦИЮ,"),(7.09,"КОТОРОЙ НЕТ НА СХЕМЕ."),(8.5,None),(8.64,"В ТАМБУРЕ — ОБЪЯВЛЕНИЕ."),(10.4,"ПРОПАЛ ПАРЕНЬ В ОРАНЖЕВОЙ КУРТКЕ."),(12.5,None),
(12.69,"КАК У ТЕБЯ."),(13.65,None),(13.76,"ДЕД С ГРИБАМИ ШЕПЧЕТ:"),(15.34,"«ЗНАЕШЬ ПРАВИЛА?»"),(16.6,None)]
PH=PH0+[(16.75,"ПРАВИЛО ПЕРВОЕ."),(17.84,"НЕ ПОКАЗЫВАЙ ЕЙ БИЛЕТ."),(19.36,"СКАЖИ, ЧТО ТЫ С ДЕДОМ."),(20.68,None),
(20.88,"ИЗ ВОСЬМОГО ВАГОНА ИДЁТ КОНТРОЛЁР."),(22.96,"«БИЛЕТИК?»"),(23.84,"— «Я С ДЕДОМ»."),(24.88,"ОНА УЛЫБАЕТСЯ ШИРЕ."),(26.25,None),
(26.4,"ПРАВИЛО ВТОРОЕ."),(27.68,"ДЕВУШКА С ГИТАРОЙ ЖДЁТ,"),(28.96,"КОГДА ТЫ МОРГНЁШЬ."),(30.08,"СМОТРИ ТОЛЬКО В ОКНО."),(31.45,None),
(31.6,"ГЛАЗА ЖЖЁТ."),(32.72,"ТЫ НЕ МОРГАЕШЬ."),(33.7,None),
(33.84,"ПРАВИЛО ТРЕТЬЕ."),(35.04,"В 03:00 ДВЕРИ ОТКРОЮТСЯ."),(37.28,"НЕ ВЫХОДИ."),(38.45,None),
(38.62,"03:00."),(39.6,"ДВЕРИ ОТКРЫЛИСЬ."),(40.72,"КОНТРОЛЁР УЖЕ НА ПЛАТФОРМЕ."),(42.48,"МАШЕТ ТЕБЕ."),(43.4,None),
(43.52,"А В ЖУРНАЛЕ МАШИНИСТА:"),(44.96,"«НЕ ПУСКАТЬ ПАРНЯ В ОРАНЖЕВОЙ КУРТКЕ»"),(47.3,None),
(47.44,"ЧТО ТЫ СДЕЛАЕШЬ?"),(48.72,"А — ВЫЙТИ НА ПЛАТФОРМУ."),(50.72,"Б — БЕЖАТЬ К МАШИНИСТУ."),(52.64,"ПИШИ В КОММЕНТАХ: А ИЛИ Б."),(55.4,None)]
RED={"ПОСЛЕДНЕЙ","ГЛАЗАМИ.","НЕТ","ПРОПАЛ","ТЕБЯ.","ПУСКАТЬ","«НЕ","03:00.","ТЕБЕ.","НЕ","БИЛЕТ.","ДЕДОМ.","МОРГНЁШЬ.","ОКНО.","ВЫХОДИ.","ШИРЕ.","А","Б","Б.","«БИЛЕТИК?»","ЖЖЁТ.","ПЕРВОЕ.","ВТОРОЕ.","ТРЕТЬЕ."}
def subs(t0,t1):
    o=[]
    for i,(a,txt) in enumerate(PH[:-1]):
        if txt and t0<=a<t1:
            b=PH[i+1][0]
            o.append((a-t0,b-t0,txt,{x for x in txt.split() if x in RED}))
    return o
def ctrl_check(t):
    v.bgs2.wagon(t)
    k=min(1,t/2.0); ke=k*k*(3-2*k)
    sc=0.42+0.8*ke; y=1240+640*ke
    if t<2.0: P=v.mv(v.CTRL,v.rig.mv_walk,t,mouth=None,gx=0,gy=0)
    else:
        P=v.mv(v.CTRL,v.rig.mv_idle,t,gx=-0.3,gy=0.2,mouth=("smile" if t>4.0 else None))
        if 2.1<t<3.2: P["R"]=(60,760,1); P["kR"]="open"
    v.put(v.CTRL,540,y,sc,P)
    if t>2.1: v.bubble(560,260,420,130,"«Билетик?»",44,who="КОНТРОЛЁР")
    if t>3.1: v.bubble(80,560,420,130,"«Я с дедом»",44,tail=(1,1),who="ТЫ")
def eyes_check(t):
    v.s_stare(t+2)
    E(f'<rect x="0" y="0" width="1080" height="1920" fill="#a0101a" opacity="{0.12+0.08*abs(__import__("math").sin(t*6)):.2f}"/>')
import math
def exit_doors(t):
    v.bgs2.tambour(t)
    g=min(1,max(0,(t-0.9)/0.5))*270   # doors slide open at "двери открылись"
    if g>2:
        x0,x1=540-g,540+g
        E(f'<rect x="{x0:.0f}" y="330" width="{x1-x0:.0f}" height="1190" fill="#0b1426"/>')
        E(f'<rect x="{x0:.0f}" y="1180" width="{x1-x0:.0f}" height="340" fill="#c9d4e4"/>')
        E(f'<circle cx="{540+g*0.4:.0f}" cy="520" r="40" fill="#f6f1d6"/>')
        E(f'<rect x="{x0:.0f}" y="330" width="{x1-x0:.0f}" height="1190" fill="#ffe7a3" opacity="0.08"/>')
        prims.tube([(x0,340),(x0,1510)],12,"#1a1c1e"); prims.tube([(x1,340),(x1,1510)],12,"#1a1c1e")
    # conductor: stands at doors, then steps out into the night
    if t<0.9:
        v.put(v.CTRL,540,1880,1.05,v.P2(v.CTRL,gx=0.3,gy=0))
    else:
        k=min(1,(t-1.3)/0.9) if t>1.3 else 0
        P=v.mv(v.CTRL,v.rig.mv_walk,t,mouth=None,gx=0,gy=0) if k>0 else v.P2(v.CTRL,gx=-0.6,mouth="smile")
        v.put(v.CTRL,540,1880-560*k,1.05-0.55*k,P)
    E(f'<rect x="0" y="0" width="1080" height="1920" fill="#000" opacity="0.15"/>')
def exit_platform(t):
    v.bgs2.platform(t)
    k=min(1,t/1.6)
    x=235+(720-235)*k; y=1000+(1640-1000)*k; s=0.28+(0.62-0.28)*k
    if t<1.6: P=v.mv(v.CTRL,v.rig.mv_walk,t,mouth=None,gx=0.3,gy=0)
    else: P=v.mv(v.CTRL,v.rig.mv_wave,t-1.6,mouth=None,gx=-0.6,gy=0)
    v.put(v.CTRL,x,y,s,P)
R=v.RULES
S=[ # (t0,t1,fn,dy,plaque)
 (16.6,20.8,lambda t:v.rule3(t,*R[0][:2],R[0][2],R[0][3],R[0][4],R[0][5],2.75),300,None),
 (20.8,26.3,ctrl_check,0,"ВАГОН 7 · 02:59"),
 (26.3,31.5,lambda t:v.rule3(t,*R[1][:2],R[1][2],R[1][3],R[1][4],R[1][5],3.75),300,None),
 (31.5,33.75,eyes_check,0,None),
 (33.75,38.5,lambda t:v.rule3(t,*R[2][:2],R[2][2],R[2][3],R[2][4],R[2][5],3.4),300,None),
 (47.3,60.3,v.choice3,300,None),
 (38.5,40.7,lambda t:exit_doors(t),0,"ТАМБУР · 03:00"),
 (0,2.3,lambda t:v.s_wake(t*3.4/2.3),330,"ВАГОН 7 · 02:58"),
 (2.3,5.5,lambda t:v.s_stare(t*3.8/3.2),330,"ВАГОН 7"),
 (5.5,8.5,lambda t:v.s_cabin(t*4.4/3.0),330,"КАБИНА · 87 КМ/Ч"),
 (8.5,12.5,lambda t:v.s_poster(t*3.8/4.0),330,"ТАМБУР"),
 (12.5,13.65,lambda t:v.s_jacket(t*2.4/1.15),330,"ТАМБУР"),
 (13.65,16.6,lambda t:v.s_ded(t*3.4/2.95),330,None),
 (43.4,47.3,lambda t:v.s_log(t*4.6/3.9),-640,"ЖУРНАЛ МАШИНИСТА"),
 (40.7,43.4,lambda t:exit_platform(t),0,"СОСНОВЫЙ БОР-2 · 03:00"),
]
def frame(si,t):
    t0,t1,fn,dy,plq=S[si]
    prims.reset(); prims.DETAIL[0]=True; defs.append(prims.DETAIL_DEFS)
    defs.append('<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>')
    E(v.cam(min(1,t/(t1-t0)),1.0,1.03)); fn(t); E("</g>"); v.vignette()
    if plq: v.plaque(plq)
    E(f'<g transform="translate(0,{dy})">'); v.subtitle(t,subs(t0,t1)); E('</g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{"".join(defs)}</defs>'+"".join(out)+'</svg>'
if __name__=="__main__":
    si=int(sys.argv[1]); a=int(sys.argv[2]); b=int(sys.argv[3])
    d=f"/home/claude/v3f/s{si}"; os.makedirs(d,exist_ok=True)
    t0,t1=S[si][0],S[si][1]
    n=int(round((t1-t0)*25))
    for i in range(a,min(b,n)):
        p=f"{d}/f_{i:04d}.png"
        if os.path.exists(p): continue
        open(p+".svg","w").write(frame(si,i/25))
        subprocess.run(["rsvg-convert","-w","1080","-h","1920",p+".svg","-o",p],check=True); os.remove(p+".svg")
