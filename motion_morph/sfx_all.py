# python sfx_all.py yt|fvi|no3|pro
import numpy as np,wave,glob,subprocess
SR=48000;D={'yt':4.6,'fvi':4.95,'no3':3.8,'pro':6.3}[__import__('sys').argv[1]];o=np.zeros(int(SR*(D+1)));rng=np.random.default_rng(4)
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
K=__import__('sys').argv[1]
if K=='yt':
    add(0,whoosh(1.1,220,2200,.2),.2)
    for k in range(12): add(.04+k*k*.0075,tick(430+k*18),.1)
    for k in range(5): add(1.24+k*.1,tick(600+k*70),.17);add(1.24+k*.1,thud(120,.12),.1)
    add(2.5,tick(520),.26);add(2.54,whoosh(.45,300,2600,.55),.2);add(3.2,tick(520),.26);add(3.24,whoosh(.4,300,1800,.4),.13)
    for k in range(20): add(3.34+.75*(k/19)**1.6,tick(480+k*16),.09)
    add(3.56,whoosh(.55,250,2300,.6),.18);add(4.14,thud(54,.6),.44);add(4.15,bell([523,659,784,1046],.45),.12)
if K=='fvi':
    add(0,whoosh(.4,300,1700,.5),.13)
    for k in range(9): add(.12+k*.075,ks[k%3],.16)
    add(.82,whoosh(.75,250,3200,.85),.28);add(1.55,thud(46,.8),.55);add(1.58,bell([392,523,784,1046],1.2),.17);add(1.9,whoosh(.5,1500,6000,.5),.05)
    for k in range(5): add(1.62+k*.06,tick(640+k*60),.08)
    add(2.6,whoosh(.55,260,2000,.5),.17);add(2.9,whoosh(2.0,250,1900,.55),.16)
    for x,g in((3.12,.4),(3.48,.22),(3.62,.22),(4.2,.46)): add(x,thud(58,.45),g)
    add(4.22,bell([523,659,784],.7),.12)
if K=='no3':
    add(0,whoosh(.5,280,2100,.45),.17);add(.3,thud(80),.16);add(.45,thud(88),.16);add(.62,tick(1100),.16);add(.72,tick(1100),.14)
    for x,f in((1.62,900),(2.36,1100),(3.24,1000)): add(x-.05,ks[1],.3);add(x,whoosh(.52,300,f*3,.55),.27);add(x+.42,thud(66),.24)
    add(3.62,bell([523,784,1046],.4),.11)
if K=='pro':
    add(.1,whoosh(.42,250,1900,.6),.17);add(.42,thud(62,.5),.38)
    for k in range(5): add(1.48+k*.085,whoosh(.14,900,4200,.4),.12);add(1.56+k*.085,tick(520+k*40),.1)
    add(2.5,whoosh(.42,300,2800,.6),.2);add(2.92,thud(60,.5),.36);add(2.94,bell([659,988,1318],1),.13)
    r=bp(rng.normal(size=int(.22*SR)),1200,6500);r*=np.linspace(1,0,len(r))**1.5*(.5+.5*np.sign(np.sin(np.arange(len(r))*2*np.pi*70/SR)));add(3.52,r/np.abs(r).max(),.2)
    add(3.64,whoosh(.4,260,2200,.6),.17);add(4.05,thud(60,.5),.34);add(4.58,tick(700),.18);add(4.6,bell([523,784],.7),.09);add(5.24,whoosh(.7,240,2600,.35),.2)
    for k in range(10): add(5.32+k*.05,tick(480+k*45),.08)
    add(5.42,thud(52,.6),.38);add(5.44,bell([523,659,784,1046],.8),.12)
e=np.zeros_like(o)
for d,g in((.031,.16),(.053,.11),(.087,.07)): k=int(d*SR);e[k:]+=o[:-k]*g
o=(o+bp(e,200,3500))[:int(SR*D)];o=np.clip(o,-1,1)
w=wave.open(f'sfx_{K}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype(np.int16).tobytes());w.close()
