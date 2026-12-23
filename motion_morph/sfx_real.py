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
# правило 23.12: один звук на смысловое действие, примерно 1 в секунду, тихо; мелкие движения без звука
if K=='yt':
    hit(.28,'a4855',.14,.9);hit(1.3,'4558',.2);hit(2.5,'cf8c',.3);hit(4.14,'5e1a',.36)
if K=='fvi2':
    hit(.8,'0b20',.26,b=.9,fo=.5);hit(2.75,'e89f',.16);hit(4.18,'5e1a',.32)
if K=='no3b':
    hit(1.42,'618e',.28,a=.05,b=.12);hit(2.6,'ee5e',.28);hit(3.5,'8639',.2)
if K=='pro2':
    hit(.36,'bfc1',.26,1.05);hit(1.6,'0fae',.17);hit(2.96,'9b77',.24,1.2);hit(3.58,'debe',.42);hit(5.42,'a485',.2,.85)
o=np.tanh(o[:int(SR*D)]*1.05);n=int(.12*SR);o[-n:]*=np.linspace(1,0,n)[:,None]
w=wave.open(f'sfx_{K}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype(np.int16).tobytes());w.close();print(K,round(float(np.abs(o).max()),2))
