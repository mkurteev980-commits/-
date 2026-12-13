import sys,os,subprocess,shutil
sys.path.insert(0,"/home/claude")
import v3render as R
for si in (1,3):
    t0,t1=R.S[si][0],R.S[si][1]; n=int(round((t1-t0)*25)); d=f"/home/claude/v3f/s{si}"; os.makedirs(d,exist_ok=True)
    for i in range(0,n,2):
        p=f"{d}/f_{i:04d}.png"
        open(p+".svg","w").write(R.frame(si,i/25))
        subprocess.run(["rsvg-convert","-w","1080","-h","1920",p+".svg","-o",p],check=True); os.remove(p+".svg")
        if i+1<n: shutil.copy(p,f"{d}/f_{i+1:04d}.png")
print("done")
