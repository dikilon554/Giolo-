import numpy as np,wave,glob,subprocess
SR=48000;D=4.6;o=np.zeros(int(SR*(D+1)));rng=np.random.default_rng(4)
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
add(0,whoosh(1.25,180,2200,.28),.26)
for k in range(9): add(.05+k*k*.012,tick(420+k*25),.09)
for k in range(8): add(1.14+k*.085,tick(560+k*55),.15);add(1.14+k*.085,thud(120,.12),.1)
add(2.42,ks[0],.4);add(2.46,whoosh(.55,260,2600,.6),.24);add(2.98,thud(58,.5),.36)
for k in range(26):
    q=3.14+.92*(1-(1-k/25)**.45) if k<25 else 4.02
    add(3.14+.9*(k/25)**1.7,tick(500+k*16),.1)
add(4.02,thud(54,.6),.46);add(4.03,bell([523,659,784,1046],.55),.13)
e=np.zeros_like(o)
for d,g in((.031,.16),(.053,.11),(.087,.07)): k=int(d*SR);e[k:]+=o[:-k]*g
o=(o+bp(e,200,3500))[:int(SR*D)];o=np.clip(o,-1,1)
w=wave.open('sfx_ch.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype(np.int16).tobytes());w.close()
