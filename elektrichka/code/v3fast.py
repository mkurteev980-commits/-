import sys, os, subprocess, math
sys.path.insert(0,"/home/claude")
import v3render as R, video3 as v, prims
from prims import E, defs, out
from PIL import Image
VIG='<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>'
def svg2png(draw,path,bg=True):
    prims.reset(); prims.DETAIL[0]=True; defs.append(prims.DETAIL_DEFS); defs.append(VIG)
    draw()
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{"".join(defs)}</defs>'+"".join(out)+'</svg>'
    open(path+".svg","w").write(s); subprocess.run(["rsvg-convert","-w","1080","-h","1920",path+".svg","-o",path],check=True)
    return Image.open(path).convert("RGBA")
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def build(si, layers, timer=None):
    t0,t1,fn,dy,plq=R.S[si]; d=f"/home/claude/v3f/s{si}"; os.makedirs(d,exist_ok=True)
    # layers: list of (start_time, draw_fn) cumulative states
    bases=[svg2png(lambda f=f:(f(),v.vignette()),f"{d}/base{i}.png") for i,(ts,f) in enumerate(layers)]
    subs=R.subs(t0,t1); n=int(round((t1-t0)*25)); cache={}
    for i in range(n):
        t=i/25
        k=max(j for j,(ts,f) in enumerate(layers) if ts<=t)
        a=ease((t-layers[k][0])*5) if k>0 else 1
        img=Image.blend(bases[k-1],bases[k],a) if (k>0 and a<1) else bases[k]
        # subtitle overlay (key by visible word count)
        key=None; sub=None
        for (a0,b0,txt,red) in subs:
            if a0<=t<b0:
                nw=len(txt.split()); sp=min(nw,int((t-a0)/max(0.01,(b0-a0)*0.8)*nw)+1); pop=min(1,(t-a0)/0.12)
                key=(txt,sp,round(pop,1)); break
        tk=None
        if timer and t>timer: tk=(max(0,5-int(t-timer)),round(((t-timer)%1.0)*10)/10)
        ck=(key,tk)
        if ck!=(None,None):
            if ck not in cache:
                def dr(t=t):
                    E(f'<g transform="translate(0,{dy})">'); v.subtitle(t,subs); E('</g>')
                    if tk:
                        left,frac=tk; frac=frac if left>0 else 1
                        prims.circle(540,1480,64,"#141217",7)
                        E(f'<circle cx="540" cy="1480" r="64" fill="none" stroke="#e5484d" stroke-width="10" stroke-dasharray="{402*(1-frac):.0f} 402" transform="rotate(-90 540 1480)"/>')
                        v.label(str(left),68,540,1504,"#fff",800)
                cache[ck]=svg2png(dr,f"{d}/ov.png")
            img=Image.alpha_composite(img,cache[ck])
        img.convert("RGB").save(f"{d}/f_{i:04d}.jpg",quality=92)
RR=v.RULES
def rule(si,r,ga):
    n,bg,tb,ib,tg,ig=r
    L=[(0,lambda:(bg(0),E('<rect x="0" y="0" width="1080" height="1920" fill="#0b0f1c" opacity="0.55"/>'),v.pill_rule(n))),
       (0.2,lambda:(bg(0),E('<rect x="0" y="0" width="1080" height="1920" fill="#0b0f1c" opacity="0.55"/>'),v.pill_rule(n),v.card2(60,290,960,450,"#e5484d",tb,"НЕЛЬЗЯ",ib,1))),
       (ga,lambda:(bg(0),E('<rect x="0" y="0" width="1080" height="1920" fill="#0b0f1c" opacity="0.55"/>'),v.pill_rule(n),v.card2(60,290,960,450,"#e5484d",tb,"НЕЛЬЗЯ",ib,1),v.card2(60,790,960,450,"#2fb35a",tg,"МОЖНО",ig,1)))]
    build(si,L)
if __name__=="__main__":
    w=sys.argv[1]
    if w=="r1": rule(0,RR[0],2.75)
    if w=="r2": rule(2,RR[1],3.75)
    if w=="r3": rule(4,RR[2],3.4)
    if w=="ch": build(5,[(0,lambda:v.choice3(0.5)),(1.4,lambda:v.choice3(2.2)),(3.4,lambda:v.choice3(4.5))],timer=7.6)
