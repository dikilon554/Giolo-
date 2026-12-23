# python sfx_real.py yt|fvi2|no3b|pro2 — настоящие звуки (исходники/звуки/sfx), удар ставится точно на кадр
import numpy as np,subprocess,json,sys,wave
SR=48000;R='/home/user/Giolo-/исходники/звуки/sfx/';IX=json.load(open(R+'index.json'));C={}
K=sys.argv[1];D={'yt':4.6,'fvi2':4.95,'no3b':3.8,'pro2':6.3}[K];o=np.zeros((int(SR*(D+3)),2))
def ld(i):
    if i not in C: C[i]=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',R+i+'.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float); C[i]/=np.abs(C[i]).max()+1e-9
    return C[i]
def hit(t,i,g,p=1,pan=0,a=None,b=None,fo=.05):
    """t — момент удара; p — высота; pan −1..1; a,b — сколько оставить до и после удара"""
    f=next(k for k in IX if k.startswith(i));x=ld(f);pk=int(IX[f]['peak']*SR)
    s=0 if a is None else max(0,pk-int(a*SR));e=len(x) if b is None else min(len(x),pk+int(b*SR));x=x[s:e].copy();pk-=s
    n=min(len(x),int(.004*SR));x[:n]*=np.linspace(0,1,n)[:,None];n=min(len(x),int(fo*SR));x[-n:]*=np.linspace(1,0,n)[:,None]
    if p!=1: ix=np.arange(0,len(x)-1,p);x=np.stack([np.interp(ix,np.arange(len(x)),x[:,c]) for c in(0,1)],1);pk=int(pk/p)
    x[:,0]*=1-max(0,pan)*.7;x[:,1]*=1-max(0,-pan)*.7;q=int(t*SR)-pk
    if q<0: x=x[-q:];q=0
    m=min(len(x),len(o)-q);o[q:q+m]+=x[:m]*g
if K=='yt':
    hit(.22,'9d5be',.2,1.15);hit(.3,'a4855',.2,.9)
    for k in range(5): hit(1.3+k*.1,'4558',.3,1+k*.09,(-1)**k*.3)
    hit(2.12,'4ccf',.14);hit(2.5,'cf8c',.4);hit(2.7,'00ca',.3);hit(3.2,'cf8c',.4,1.1);hit(3.42,'4ccf',.24,.85)
    hit(3.6,'7925',.3,1.35,a=.25,b=.55,fo=.12);hit(4.14,'5e1a',.6);hit(4.16,'28b6',.24,b=.7,fo=.3)
if K=='fvi2':
    hit(.42,'bfc1',.4,1.1);hit(.8,'0b20',.42,b=1.1,fo=.5);hit(1.4,'7a88',.13,b=1.2,fo=.6);hit(2.62,'e89f',.26)
    for t,i,p in((3.0,'4ccf',-.6),(3.35,'00ca',.6),(3.7,'4ccf',-.5),(4.05,'a485',.6),(4.5,'00ca',-.5)): hit(t,i,.17,.85+abs(p)*.3,p)
    for t,g in((3.12,.4),(3.5,.26),(3.66,.26)): hit(t,'8b1a',g)
    hit(4.18,'5e1a',.5);hit(4.2,'ca9b',.2,a=.1,b=.8,fo=.4)
if K=='no3b':
    hit(.25,'a485',.26);hit(1.4,'618e',.42,a=.12,b=.2);hit(2.05,'00ca',.32,1,-.6);hit(2.24,'8d4a',.4);hit(2.6,'ee5e',.45);hit(2.88,'e89f',.28,.9)
    hit(3.04,'9d5b',.28,1.2,a=.12,b=.3);hit(3.12,'7e44',.22);hit(3.56,'8639',.32,1,.6);hit(3.6,'35aa',.2,b=.3,fo=.15)
if K=='pro2':
    hit(.36,'bfc1',.45,1.05)
    for k in range(5): hit(1.56+k*.11,'0fae',.28,.85+k*.1,[-.6,.6,-.3,.3,0][k])
    hit(2.36,'9b77',.34,1.25);hit(2.62,'e89f',.24);hit(2.96,'55bb',.26);hit(2.98,'8d4a',.4);hit(3.2,'7a88',.1,b=.8,fo=.5)
    hit(3.58,'debe',.62);hit(3.98,'8639',.3,.9);hit(4.02,'12b3',.24);hit(4.64,'4de5',.36);hit(5.36,'a485',.32,.85);hit(5.46,'5e1a',.5);hit(5.5,'35aa',.26)
o=np.tanh(o[:int(SR*D)]*1.05);n=int(.12*SR);o[-n:]*=np.linspace(1,0,n)[:,None]
w=wave.open(f'sfx_{K}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype(np.int16).tobytes());w.close();print(K,round(float(np.abs(o).max()),2))
