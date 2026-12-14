import numpy as np, wave
SR=44100; TOT=61.0
def rd(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
mix=np.zeros(int(SR*TOT)+SR)
amb=rd("sfx/ambience.wav")
for s in range(0,len(mix),len(amb)): seg=amb[:len(mix)-s]; mix[s:s+len(seg)]+=seg*10**(-18/20)
EV=[(0.0,"schoolbell",-10),(2.0,"boom",-3),(0.6,"steps",-12),(1.5,"steps",-12),(2.4,"steps",-12)]
EV+=[(x,"whoosh",-9) for x in (5.5,11.0,16.0,23.0,28.0,33.0,40.0,45.0,52.0)]
EV+=[(5.7,"steps",-8),(6.6,"steps",-8),(7.3,"pop",-6),(9.3,"vibrate",-12),(11.2,"steps",-6),(11.9,"steps",-6),(12.6,"steps",-6),(13.3,"pop",-4),(12.9,"steps",-9),(13.3,"steps",-10),(13.75,"handle",-3),(14.3,"steps",-12),(15.25,"slam",-4),
     (16.0,"steps",-9),(16.8,"steps",-9),(17.9,"pop",-6),(19.6,"pop",-6),(19.0,"chair",-10),(23.2,"tick",-10),(24.2,"tick",-10),(25.5,"pop",-8),(26.2,"tick",-10),(27.2,"tick",-10),
     (28.2,"steps",-10),(29.0,"steps",-10),(30.5,"doorbell",-2),(33.0,"steps",-8),(33.7,"steps",-8),(35.8,"bang",-1),(35.95,"bang",-3),(35.8,"heartbeat",-8),(36.6,"pop",-6),
     (40.2,"ping",-2),(41.0,"ping",-6),(41.8,"ping",-6),(42.7,"ping",-6),(40.25,"vibrate",-4),(42.4,"pop",-8),(45.3,"key",-1),(46.6,"chain",-1),(46.6,"bang",-3),(48.0,"heartbeat",-5),(49.0,"chain",-8),
     (52.0,"riser",-6),(54.7,"boom",0),(54.8,"heartbeat",-3),(56.2,"pop",-6),(58.0,"boom",-4)]
for t,n,db in EV:
    x=rd(f"sfx/{n}.wav")*10**(db/20); i=int(t*SR); x=x[:len(mix)-i]; mix[i:i+len(x)]+=x
mix=mix[:int(SR*TOT)]; mix=np.tanh(mix*0.9)/np.tanh(0.9)*0.9
with wave.open("dl/dolg3_mix.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print("ok")
