"""Тихая зимняя музыка (свой синтез): мягкий пад, редкие колокольчики, без ударных. python scripts/music_ny.py <длина> <выход.wav> [сдвиг]"""
import sys,numpy as np,wave
D=float(sys.argv[1]);OUT=sys.argv[2];TR=int(sys.argv[3]) if len(sys.argv)>3 else 0
SR=44100;N=int(D*SR);L=np.zeros(N+SR*8);R=L.copy();mf=lambda m:440*2**((m+TR-69)/12);rg=np.random.default_rng(7)
B=60/72;BAR=4*B;CH=[(53,57,60,64),(50,57,60,65),(48,55,60,64),(55,58,62,65),(53,57,60,69),(57,60,64,67),(50,53,57,62),(48,55,58,64)]
def put(x,t,g,p=0.):
    i=int(t*SR)
    if i>=N: return
    x=x[:len(L)-i];L[i:i+len(x)]+=x*g*np.sqrt((1-p)/2);R[i:i+len(x)]+=x*g*np.sqrt((1+p)/2)
def pad(m,d):
    t=np.arange(int((d+1.6)*SR))/SR;f=mf(m);x=sum(np.sin(2*np.pi*f*k*(1+dt)*t+rg.random()*6)*a for k,a in((1,1),(2,.22),(3,.07)) for dt in(-.0018,.0017))
    e=np.minimum(1,t/1.3)*np.minimum(1,np.maximum(0,(d+1.6-t)/1.6));return x*e
def bell(m,d=2.6):
    t=np.arange(int(d*SR))/SR;f=mf(m);return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6)+.2*np.sin(2*np.pi*f*2*t)*np.exp(-t*3))*np.exp(-t*2.1)*np.minimum(1,t/.004)
for b in range(int(D/BAR)+1):
    c=CH[b%8];t0=b*BAR
    for j,m in enumerate(c): put(pad(m,BAR),t0,.075,(j-1.5)*.3)
    put(pad(c[0]-12,BAR),t0,.10)
    if b<1: continue
    for s,k in ((0,2),(1.5,3),(2.5,1),(3,2)) if b%2 else ((0,3),(2,2),(3.5,1)): put(bell(c[k]+24),t0+s*B+rg.uniform(-.012,.012),.05*rg.uniform(.7,1),rg.uniform(-.6,.6))
x=np.stack([L[:N],R[:N]]);d=int(.31*SR)
for g in(.3,.18,.1):
    y=np.zeros_like(x);y[:,d:]=x[::-1,:-d]*g;x=x+y;d=int(d*1.37)
f=np.ones(N);n=int(1.5*SR);f[:n]=np.linspace(0,1,n);f[-2*SR:]=np.linspace(1,0,2*SR);x=x*f;x/=np.abs(x).max()/.7
w=wave.open(OUT,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x.T*32767).astype(np.int16).tobytes());w.close();print(OUT,D)
