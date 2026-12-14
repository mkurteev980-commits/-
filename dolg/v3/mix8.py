import numpy as np, wave
SR=44100; TOT=61.0
def rd(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
mix=np.zeros(int(SR*TOT)+SR)
amb=rd("sfx/ambience.wav")
for s in range(0,len(mix),len(amb)): seg=amb[:len(mix)-s]; mix[s:s+len(seg)]+=seg*10**(-18/20)
EV=[(0.0,"boom",0),(0.0,"riser",-10),(2.15,"boom",0),(2.15,"heartbeat",-6),(3.3,"schoolbell",-14),(0.6,"steps",-12),(1.5,"steps",-12),(2.4,"steps",-12)]
EV+=[(x,"whoosh",-9) for x in (5.5,11.0,16.0,23.0,28.0,33.0,40.0,45.0,52.0)]
EV+=[(5.7,"steps",-8),(6.6,"steps",-8),(7.3,"pop",-6),(9.3,"vibrate",-12),(11.2,"steps",-6),(11.9,"steps",-6),(12.6,"steps",-6),(13.3,"pop",-4),(12.9,"steps",-9),(13.3,"steps",-10),(13.75,"handle",-3),(14.3,"steps",-12),(15.25,"slam",-4),
     (16.0,"steps",-9),(16.8,"steps",-9),(17.9,"pop",-6),(19.6,"pop",-6),(19.0,"chair",-10),(23.2,"tick",-10),(24.2,"tick",-10),(25.5,"pop",-8),(26.2,"tick",-10),(27.2,"tick",-10),
     (28.2,"steps",-10),(29.0,"steps",-10),(30.5,"doorbell",-2),(33.0,"steps",-8),(33.7,"steps",-8),(35.8,"bang",-1),(35.95,"bang",-3),(35.8,"heartbeat",-8),(36.6,"pop",-6),
     (40.2,"ping",-2),(41.0,"ping",-6),(41.8,"ping",-6),(42.7,"ping",-6),(40.25,"vibrate",-4),(42.4,"pop",-8),(45.3,"key",-1),(46.6,"chain",-1),(46.6,"bang",-3),(48.0,"heartbeat",-5),(49.0,"chain",-8),
     (52.0,"riser",-6),(54.7,"boom",0),(54.8,"heartbeat",-3),(56.2,"pop",-6),(58.6,"boom",-4)]
for t,n,db in EV:
    x=rd(f"sfx/{n}.wav")*10**(db/20); i=int(t*SR); x=x[:len(mix)-i]; mix[i:i+len(x)]+=x
vo=rd("dl/dolg3_voice.wav"); voice=np.zeros_like(mix)
SEG=[(0.03,5.15,0.15),(6.82,7.8,11.2),(7.88,9.95,13.3),(10.05,11.75,23.2),(11.88,14.25,25.5),(14.36,16.2,28.2),
     (16.3,17.22,30.5),(17.34,18.6,40.2),(18.75,20.4,42.5),(20.58,22.28,45.2),(22.38,24.2,47.5),(24.3,26.55,52.2),(26.7,27.68,54.7)]
for a,b,at in SEG:
    x=vo[int(a*SR):int(b*SR)].copy(); f=int(0.015*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    i=int(at*SR); voice[i:i+len(x)]+=x
env=np.convolve((np.abs(voice)>0.02).astype(np.float32),np.ones(int(0.3*SR))/int(0.3*SR),mode="same")
for nm,a,b,at,g in (("shram",0.1,3.9,7.2,1.0),("shram",4.5,7.7,36.6,1.0),("dima",0.12,2.45,17.9,1.0),("papa",0.12,2.32,20.4,1.0),("papa",2.94,5.2,56.0,1.0)):
    x=rd(f"dl/v3_{nm}.wav")[int(a*SR):int(b*SR)].copy(); f=int(0.015*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    i=int(at*SR); voice[i:i+len(x)]+=x*g
env=np.convolve((np.abs(voice)>0.02).astype(np.float32),np.ones(int(0.3*SR))/int(0.3*SR),mode="same")
mix=mix*(1-0.45*np.clip(env*3,0,1))+voice*1.6
mix=mix[:int(SR*TOT)]; mix=np.tanh(mix*0.9)/np.tanh(0.9)*0.9
with wave.open("dl/dolg3_mix.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print("ok")
