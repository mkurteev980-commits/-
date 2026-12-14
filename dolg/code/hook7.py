import sys, os, math, subprocess
sys.path.insert(0,"/home/claude")
import video6 as V6
from video6 import *
H,L=2.96,5.5
SUBH=[(0.08,2.7,"ПАПА ПРОИГРАЛ КВАРТИРУ!",{"КВАРТИРУ!"}),(2.8,3.9,"А ДОЛГ…",{"ДОЛГ…"}),(3.92,5.5,"ПРИШЛИ ЗАБИРАТЬ У ТЕБЯ.",{"ТЕБЯ."})]
def hook(t):
    hit=t>=H; k=EASE((t-H)*4) if hit else 0
    jit=(math.sin(t*70)*12*math.exp(-(t-H)*4) if hit else 0)+(math.sin(t*60)*7*math.exp(-(t-0.96)*5) if t>=0.96 else 0)
    E(f'<g transform="translate({jit:.1f},0)">'); E(cam(t/L,1.12,1.3,540,1100)); BG("hallway")
    P=pose(DIMA,t,gx=0,gy=0,wide=1 if t>0.96 else 0,mouth="o" if t>0.96 else None,shrug=10*k,
           L=(-40,760,1) if hit else (-96,1004,1),R=(40,760,1) if hit else (96,1004,1),kL="open" if hit else "fist",kR="open" if hit else "fist")
    put(DIMA,540,1780+30*k,1.05,P); E('</g></g>'); vig(0.6); redpulse(t,0.25 if t>0.96 else 0)
    stamp("ДОЛГ: 2 000 000 ₽",540,520,t-H,64)
    if t<0.15: E(f'<rect width="1080" height="1920" fill="#fff" opacity="{1-t/0.15:.2f}"/>')
    E('<g transform="translate(0,400)">'); subtitle(t,SUBH); E('</g>')
if __name__=="__main__":
    os.makedirs("/home/claude/v7h",exist_ok=True)
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for i in range(a,b):
        reset(); prims.DETAIL[0]=False; hook(i/25)
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{"".join(defs)}</defs>'+"".join(out)+'</svg>'
        sp=f"/home/claude/v5f/h7_{i}.svg"; open(sp,"w").write(svg)
        subprocess.run(["rsvg-convert","-w","1080","-h","1920",sp,"-o",f"/home/claude/v7h/f_{i:05d}.png"],check=True); os.remove(sp)
