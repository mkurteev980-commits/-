import numpy as np, wave, subprocess
SR=44100; TOT=103.4
def rd(p):
    with wave.open(p) as w: x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    return x
subprocess.run(["ffmpeg","-y","-v","error","-i","dl/dolg_voice.mp3","-af","loudnorm=I=-15:TP=-1.5","-ar","44100","-ac","1","dl/dolg_voice.wav"],check=True)
voice=rd("dl/dolg_voice.wav")
mix=np.zeros(int(SR*TOT)+SR)
mix[:len(voice)]+=voice
amb=rd("sfx/ambience.wav"); g=10**(-20/20)
for s in range(0,len(mix),len(amb)): seg=amb[:len(mix)-s]; mix[s:s+len(seg)]+=seg*g
EV=[(0.0,"boom",0),(2.15,"bang",-3),(4.3,"whoosh",-8),(8.98,"pop",-6),(9.25,"wrong",-8),(10.54,"pop",-6),(10.8,"wrong",-8),(12.36,"whoosh",-10),
(14.42,"tick",-10),(15.42,"tick",-10),(16.42,"tick",-10),(17.42,"tick",-10),(18.38,"doorbell",-2),(19.45,"whoosh",-8),(21.0,"knock",-3),
(23.5,"handle",-1),(24.3,"handle",-3),(25.53,"rule",-4),(26.63,"wrong",-7),(27.69,"right",-7),(29.6,"whoosh",-10),(30.0,"knock",-6),(32.04,"bang",-4),
(35.84,"ping",-2),(35.9,"vibrate",-4),(37.46,"pop",-8),(40.21,"pop",-8),(42.01,"rule",-4),(43.08,"wrong",-7),(44.47,"right",-7),(48.73,"pop",-4),
(50.07,"whoosh",-12),(53.83,"chain",-4),(55.56,"boom",-8),(56.68,"pop",-6),(60.81,"key",-2),(62.2,"chain",-2),(62.2,"bang",-3),
(63.86,"rule",-4),(64.96,"wrong",-7),(66.92,"right",-7),(68.25,"heartbeat",-4),(72.18,"rule",-4),(73.46,"wrong",-7),(75.51,"right",-7),
(78.9,"dial",-6),(81.34,"bang",-2),(81.4,"chain",-3),(82.6,"bang",-5),(82.77,"wrong",-10),(84.71,"heartbeat",-3),(87.0,"riser",-8),(88.3,"heartbeat",-4),
(92.2,"boom",-5),(93.47,"pop",-4),(95.08,"pop",-4)]+[(98.4+k,"tick",-5) for k in range(5)]+[(103.0,"boom",-6)]
for t,n,db in EV:
    x=rd(f"sfx/{n}.wav")*10**(db/20); i=int(t*SR); x=x[:len(mix)-i]; mix[i:i+len(x)]+=x
mix=mix[:int(SR*TOT)]
pk=np.abs(mix).max(); mix=np.tanh(mix*0.9)/np.tanh(0.9)*0.9
with wave.open("dl/dolg_mix.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print("ok",pk)
