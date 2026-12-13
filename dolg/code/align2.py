import re, json, subprocess, sys
from functools import lru_cache
sys.setrecursionlimit(10000)
mp3=sys.argv[1]; txt=open(sys.argv[2]).read()
txt=re.sub(r"\[[^\]]*\]","",txt)
S=[s.strip() for s in re.split(r"(?<=[\.\?\!:»])\s+|\n",txt) if s.strip() and re.search(r"\w",s)]
o=subprocess.run(["ffmpeg","-i",mp3,"-af","silencedetect=noise=-35dB:d=0.2","-f","null","-"],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",o)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",o)]
dur=float(re.findall(r"Duration: (\d+):(\d+):([\d.]+)",o)[0][2])+60*float(re.findall(r"Duration: (\d+):(\d+):([\d.]+)",o)[0][1])
segs=[]; prev=0.0
for a,b in zip(st,en):
    if a-prev>0.08: segs.append((prev,a))
    prev=b
if dur-prev>0.1: segs.append((prev,dur))
syl=[max(1,len(re.findall('[аеёиоуыэюяАЕЁИОУЫЭЮЯ]',s))) for s in S]
n,m=len(S),len(segs); rate=sum(syl)/sum(b-a for a,b in segs); INF=1e9
@lru_cache(None)
def f(i,j):
    if i==n and j==m: return 0,()
    if i==n or j==m: return INF,()
    best=(INF,())
    for a in range(1,4):
        for b in range(1,4):
            if i+a>n or j+b>m or (a>1 and b>1): continue
            sy=sum(syl[i:i+a]); d=segs[j+b-1][1]-segs[j][0]
            c=(sy/rate-d)**2; r=f(i+a,j+b)
            if c+r[0]<best[0]: best=(c+r[0],((i,a,j,b),)+r[1])
    return best
cost,path=f(0,0); out=[]
for i,a,j,b in path:
    t0,t1=segs[j][0],segs[j+b-1][1]
    tot=sum(syl[i:i+a]); c=t0
    for k in range(i,i+a):
        d=(t1-t0)*syl[k]/tot; out.append([S[k],round(c,2),round(c+d,2)]); c+=d
json.dump(out,open(sys.argv[3],"w"),ensure_ascii=False,indent=0)
for x in out: print(x)
print("cost",round(cost,2),"n",n,"m",m)
