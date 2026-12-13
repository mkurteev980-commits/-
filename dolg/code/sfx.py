import numpy as np, wave, os
SR=44100; rng=np.random.default_rng(7)
def t(d): return np.arange(int(SR*d))/SR
def env(n,a=0.005,dec=0.2):
    x=np.arange(n)/SR; e=np.minimum(1,x/max(a,1e-4))*np.exp(-x/dec); return e
def lp(x,fc):
    from scipy.signal import lfilter
    a=np.exp(-2*np.pi*fc/SR); return lfilter([1-a],[1,-a],x)
def lp_slow(x,fc):
    a=np.exp(-2*np.pi*fc/SR); y=np.zeros_like(x); s=0
    for i in range(len(x)): s=(1-a)*x[i]+a*s; y[i]=s
    return y
def hp(x,fc): return x-lp(x,fc)
def bp(x,lo,hi): return hp(lp(x,hi),lo)
def reverb(x,dec=0.6,mix=0.3):
    n=int(SR*dec*1.5); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR/dec*3); ir=lp(ir,4000); ir/=np.abs(ir).sum()/20
    y=np.convolve(x,ir)[:len(x)+n]; out=np.zeros(len(y)); out[:len(x)]+=x*(1-mix); out+=y*mix; return out
def save(name,x,gain=0.9):
    x=x/ (np.abs(x).max()+1e-9)*gain; x=(x*32767).astype(np.int16)
    with wave.open(f"sfx/{name}.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
def cat(*xs): return np.concatenate(xs)
def sil(d): return np.zeros(int(SR*d))
def thud(f=110,dec=0.12,noise=0.6):
    tt=t(0.4); s=np.sin(2*np.pi*f*tt*(1-0.3*tt))*env(len(tt),0.002,dec)
    n=lp(rng.standard_normal(len(tt)),900)*env(len(tt),0.001,0.04)*noise; return s+n
# стук в дверь (3 удара)
k=cat(thud(),sil(0.12),thud(105),sil(0.12),thud(100)); save("knock",reverb(k,0.5,0.25))
# тяжёлые удары кулаком
k=cat(thud(80,0.2,1),sil(0.25),thud(75,0.2,1)); save("bang",reverb(k,0.8,0.35))
# звонок в дверь (дзинь-донн)
def bell(f,d=1.0):
    tt=t(d); return sum(np.sin(2*np.pi*f*h*tt)/h**1.3 for h in (1,2.01,3.02,4.2))*env(len(tt),0.003,0.35)
save("doorbell",reverb(cat(bell(880,0.6)[:int(SR*0.45)],bell(698,1.2)),0.7,0.25))
# ручка дёргается
x=sil(1.4)
for i in range(9):
    p=int(SR*(0.05+i*0.15+rng.uniform(-0.02,0.02))); b=bp(rng.standard_normal(int(SR*0.06)),1500,5000)*env(int(SR*0.06),0.001,0.015)
    b+=np.sin(2*np.pi*rng.uniform(2200,3400)*t(0.06))*env(int(SR*0.06),0.001,0.02)*0.6
    x[p:p+len(b)]+=b*rng.uniform(0.6,1)
save("handle",reverb(x,0.4,0.2))
# ключ в замке: скрежет + щелчок
tt=t(0.7); scr=bp(rng.standard_normal(len(tt)),2000,6000)*(0.3+0.7*np.abs(np.sin(2*np.pi*9*tt)))*np.minimum(1,tt*8)
clk=np.zeros(int(SR*0.5)); c=bp(rng.standard_normal(1500),1000,7000)*env(1500,0.0005,0.006); clk[:1500]+=c*2; clk[:len(thud(180,0.05))]+=thud(180,0.05)*0.6
save("key",cat(scr*0.5,clk))
# цепочка натянулась
x=sil(1.0)
for i in range(14):
    p=int(SR*rng.uniform(0,0.35)); n=int(SR*0.15); f=rng.uniform(2500,6000)
    x[p:p+n]+=np.sin(2*np.pi*f*t(0.15))*env(n,0.001,0.05)*rng.uniform(0.3,1)
x[int(SR*0.4):int(SR*0.4)+len(thud(220,0.06))]+=thud(220,0.06)
save("chain",reverb(x,0.4,0.2))
# уведомление телефона
def tone(f,d,dec=0.12): tt=t(d); return (np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt))*env(len(tt),0.003,dec)
save("ping",cat(tone(1318,0.12,0.06),tone(1760,0.35,0.12)))
# вибрация
tt=t(0.45); v=np.sin(2*np.pi*165*tt)*(0.6+0.4*np.sin(2*np.pi*30*tt))*np.minimum(1,tt*40)*np.minimum(1,(0.45-tt)*40)
save("vibrate",cat(v,sil(0.18),v))
# сердце
def lub(f=55): tt=t(0.25); return np.sin(2*np.pi*f*tt)*env(len(tt),0.005,0.07)
hb=cat(lub(60),sil(0.12),lub(50)*0.8,sil(0.5)); save("heartbeat",np.tile(hb,4))
# вжух (переход)
tt=t(0.6); n=rng.standard_normal(len(tt)); w=bp(n,300,3000)*np.sin(np.pi*tt/0.6)**2
save("whoosh",w)
# удар-«бум» для хука/правил
tt=t(1.6); b=np.sin(2*np.pi*(70*np.exp(-tt*1.5)+35)*tt)*env(len(tt),0.002,0.5)+lp(rng.standard_normal(len(tt)),400)*env(len(tt),0.001,0.15)*0.8
save("boom",reverb(b,1.2,0.3))
# тик часов
tk=bp(rng.standard_normal(600),2000,8000)*env(600,0.0003,0.004)
x=sil(1.0); x[:600]+=tk; save("tick",x)
# поп интерфейса (карточки, пузыри)
tt=t(0.12); save("pop",np.sin(2*np.pi*(500+2500*tt)*tt)*env(len(tt),0.002,0.03))
# набор 112 (DTMF) и гудки
def dtmf(a,b,d=0.16): tt=t(d); return (np.sin(2*np.pi*a*tt)+np.sin(2*np.pi*b*tt))*np.minimum(1,tt*200)*np.minimum(1,(d-tt)*200)
save("dial",cat(dtmf(697,1209),sil(0.12),dtmf(697,1209),sil(0.12),dtmf(697,1336),sil(0.4),
               np.sin(2*np.pi*425*t(1.0))*0.6,sil(0.6),np.sin(2*np.pi*425*t(1.0))*0.6))
# нарастание
tt=t(3.0); r=sum(np.sin(2*np.pi*f*(1+tt*0.25)*tt) for f in (110,165,220.5))*(tt/3)**2+bp(rng.standard_normal(len(tt)),500,4000)*(tt/3)**3*0.4
save("riser",r)
# гул подъезда/квартиры (атмосфера) 20с
tt=t(20); a=lp(rng.standard_normal(len(tt)),120)*3+np.sin(2*np.pi*50*tt)*0.05+np.sin(2*np.pi*100*tt)*0.02
save("ambience",a,0.5)
# правило: «динь» + удар
save("rule",cat(reverb(tone(1046,0.5,0.25)+tone(1568,0.5,0.2)*0.5,0.6,0.3)))
# ошибка/красный крест и галочка
save("wrong",cat(tone(220,0.18,0.1)+tone(233,0.18,0.1),sil(0.05),tone(208,0.3,0.15)+tone(220,0.3,0.15)))
save("right",cat(tone(784,0.1,0.06),tone(1175,0.3,0.12)))
print(sorted(os.listdir("sfx")))
# шаги
x=sil(0.9)
for k in range(3):
    p=int(SR*k*0.28); s=thud(140,0.05,0.9)*0.7; x[p:p+len(s)]+=s[:len(x)-p]
save("steps",reverb(x,0.4,0.2))
# скрип стула
tt=t(0.6); sc=bp(rng.standard_normal(len(tt)),300,1800)*(0.5+0.5*np.sin(2*np.pi*14*tt))*np.sin(np.pi*tt/0.6)
save("chair",sc)
# захлопнутая дверь
s=thud(70,0.25,1.2); save("slam",reverb(s,0.9,0.35))
