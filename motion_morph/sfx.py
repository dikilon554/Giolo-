import numpy as np,wave,glob,subprocess
SR=48000;D=8.4;o=np.zeros(int(SR*(D+1)));rng=np.random.default_rng(4)
def add(t,x,g): i=int(t*SR);o[i:i+len(x)]+=x[:len(o)-i]*g
def bp(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F*np.exp(-(np.maximum(0,lo-f)/lo*2)**2)*np.exp(-(np.maximum(0,f-hi)/hi*1.6)**2),len(x))
def whoosh(d,lo,hi,pk=.6):
    n=int(d*SR);t=np.linspace(0,1,n);a=bp(rng.normal(size=n),lo,hi);b=bp(rng.normal(size=n),lo*.4,lo*1.6)
    e=np.where(t<pk,(t/pk)**2.2,((1-t)/(1-pk))**1.8);x=(a*t+b*(1-t))*e;return x/np.abs(x).max()
def thud(f=70,d=.35):
    t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*22))/22))*np.exp(-t*11)*np.minimum(1,t*400)
def bell(fs,d=1.1):
    t=np.arange(int(d*SR))/SR;return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(4+k*1.5))/(k+1) for k,f in enumerate(fs))*np.minimum(1,t*250)/2
def tick(f=900):
    t=np.arange(int(.05*SR))/SR;return np.sin(2*np.pi*f*t)*np.exp(-t*110)*np.minimum(1,t*900)
ks=[]
for p in sorted(glob.glob('/home/user/Giolo-/исходники/звуки/клавиши/*.wav'))[:3]:
    w=wave.open(p);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float).reshape(-1,w.getnchannels()).mean(1)/32768;a=np.interp(np.arange(0,len(a),w.getframerate()/SR),np.arange(len(a)),a);ks.append(a/np.abs(a).max())
for k,t in enumerate([.04,.1,.17,.26,.4]): add(t,tick(620+k*50),.16)
add(0,whoosh(.6,500,2600,.2),.13);add(.72,whoosh(.42,400,2200),.16);add(1.1,whoosh(.4,600,3000),.14);add(1.52,whoosh(.4,300,1800),.17);add(1.92,thud(80),.2)
add(2.24,ks[0],.4);add(2.33,thud(62,.5),.42);add(2.33,bell([523,784,1046]),.1)
for k in range(15):
    u=(k+1)/15;t=2.62+1.05*(np.sqrt(u/2) if u<.5 else 1-np.sqrt((1-u)/2));add(t,tick(700+k*35),.11)
add(3.45,whoosh(.55,250,2600,.75),.24);add(3.88,thud(55,.6),.46);add(4.5,whoosh(.36,700,3200),.15);add(4.8,tick(760),.16);add(5.16,whoosh(.36,500,2600),.15)
for k in range(4): add(5.38+k*.06,tick(560+k*70),.13)
add(5.62,ks[1],.26);add(5.98,whoosh(.35,500,3000),.14);add(6.16,bell([659,988,1318]),.12);add(6.42,whoosh(.7,220,2000,.5),.24);add(7.18,thud(75),.32);add(7.48,whoosh(.35,300,2400),.18);add(7.74,thud(58,.6),.45);add(7.76,bell([523,659,784,1046],.9),.12)
e=np.zeros_like(o)
for d,g in((.031,.16),(.053,.11),(.087,.07)): k=int(d*SR);e[k:]+=o[:-k]*g
o=(o+bp(e,200,3500))[:int(SR*D)];o=np.clip(o,-1,1)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype(np.int16).tobytes());w.close()
