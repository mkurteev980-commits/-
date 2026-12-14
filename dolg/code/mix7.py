import numpy as np, wave, subprocess
SR=44100
CUTS=[]
def newt(t):
    s=0
    for a,b in CUTS:
        if a<=t<b: return None
        if t>=b: s+=b-a
    return t-s
def rd(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
v=rd("dl/dolg_voice.wav"); hook=rd("dl/hook2.wav")[:int(5.5*44100)]; OFF=5.5-4.32
parts=[]; prev=0
for a,b in CUTS:
    parts.append(v[int(prev*SR):int(a*SR)]); prev=b
parts.append(v[int(prev*SR):])
# короткие фейды на стыках
for i in range(len(parts)):
    f=int(0.02*SR); p=parts[i].copy()
    if i>0: p[:f]*=np.linspace(0,1,f)
    if i<len(parts)-1: p[-f:]*=np.linspace(1,0,f)
    parts[i]=p
voice=np.concatenate(parts)[:int(91.95*SR)]; voice=np.concatenate([hook,np.zeros(int(5.5*SR)-len(hook)),voice[int(4.32*SR):]]); f=int(0.15*SR); voice[-f:]*=np.linspace(1,0,f)
TOT=2370/25
mix=np.zeros(int(SR*TOT)+SR); mix[:len(voice)]+=voice
amb=rd("sfx/ambience.wav")
for s in range(0,len(mix),len(amb)): seg=amb[:len(mix)-s]; mix[s:s+len(seg)]+=seg*10**(-20/20)
EV=[(0.0,"boom",0),(2.15,"bang",-3),(4.3,"whoosh",-8),(4.4,"steps",-10),(5.0,"steps",-10),(6.0,"chair",-8),(8.98,"pop",-6),(9.25,"wrong",-8),(10.54,"pop",-6),(10.8,"wrong",-8),(12.36,"whoosh",-10),
(14.3,"steps",-10),(14.9,"steps",-10),(15.42,"tick",-10),(16.42,"tick",-10),(17.42,"tick",-10),(18.38,"doorbell",-2),(18.6,"steps",-8),(19.45,"whoosh",-8),
(21.0,"bang",-3),(21.13,"bang",-5),(21.27,"bang",-5),(23.5,"handle",-1),(24.3,"handle",-3),(23.7,"steps",-12),(25.53,"rule",-4),(26.63,"wrong",-7),(27.69,"right",-7),
(29.6,"whoosh",-10),(32.04,"bang",-2),(32.2,"bang",-4),(35.84,"ping",-2),(35.9,"vibrate",-4),(37.46,"pop",-8),(40.21,"pop",-8),
(42.01,"rule",-4),(43.08,"wrong",-7),(44.47,"right",-7),(48.73,"pop",-4),(50.07,"whoosh",-12),(53.83,"chain",-4),(55.56,"boom",-8),(56.68,"pop",-6),
(60.81,"key",-2),(62.2,"chain",-2),(62.2,"bang",-3),(63.86,"rule",-4),(64.96,"wrong",-7),(66.92,"right",-7),(72.18,"rule",-4),(73.46,"wrong",-7),(75.51,"right",-7),(78.6,"dial",-6),(68.1,"steps",-6),(68.7,"steps",-6),(69.6,"slam",-2),(69.7,"heartbeat",-4),
(81.34,"bang",-2),(81.4,"chain",-3),(82.6,"bang",-5),(82.77,"wrong",-10),(84.71,"heartbeat",-3),(87.0,"riser",-8),(88.3,"heartbeat",-4),(88.5,"steps",-12),(89.2,"steps",-12),
(92.0,"boom",-2)]
EV=[(0.0,'boom',0),(0.96,'bang',-4),(2.96,'bang',-2)]+[((t+OFF) if t>=4.3 else None,n,db) for t,n,db in EV if t>=4.3]
for t,n,db in EV:
    nt=t
    if nt is None: continue
    x=rd(f"sfx/{n}.wav")*10**(db/20); i=int(nt*SR); x=x[:len(mix)-i]; mix[i:i+len(x)]+=x
mix=mix[:int(SR*TOT)]; mix=np.tanh(mix*0.9)/np.tanh(0.9)*0.9
with wave.open("dl/dolg_mix3.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print("ok",TOT)
