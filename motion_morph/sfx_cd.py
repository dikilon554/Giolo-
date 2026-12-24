# звуки рилсов C/D: настоящие записи, один звук на смысловое действие. python3 sfx_cd.py C|D длина выход.wav '{"сцена":[t0,warp]}'
import sys,json,re,wave,glob,random
import numpy as np
K,DUR,OUT,M=sys.argv[1],float(sys.argv[2]),sys.argv[3],json.loads(sys.argv[4])
src=open('sfx_real.py').read();i=src.index('import numpy');j=src.index('# правило 23.12');code=src[i:j].replace("K=sys.argv[1];D={'yt':4.6,'fvi2':4.95,'no3b':3.8,'pro2':6.3}[K]","D=DUR")
exec(code)
def at(sc,t):
    """время сцены -> время рилса"""
    t0,W=M[sc]
    if not W: return t0+t
    for (x,y),(u,v) in zip(W,W[1:]):
        if y<=t<=v: return t0+x+(t-y)*(u-x)/(v-y)
    return t0+W[-1][0]
def keys(a,b,g=.16):
    fs=sorted(glob.glob('../исходники/звуки/клавиши/k*.wav'));rnd=random.Random(7);t=a;last=None
    while t<b:
        f=rnd.choice([x for x in fs if x!=last]);last=f;w=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2);w=w/(np.abs(w).max()+1e-9)*g*rnd.uniform(.6,1);q=int(t*SR);m=min(len(w),len(o)-q);o[q:q+m]+=w[:m];t+=rnd.uniform(.055,.13)
if K=='C':
    hit(at('kids',.05),'a4855',.13,.95);hit(at('kids',1.65),'4558',.24)
    hit(at('plate',.45),'bfc1',.2,1.05);hit(at('plate',1.75),'9b77',.15,1.2)
    hit(at('world',.85),'0fae',.16);hit(at('world',2.55),'a4855',.13);hit(at('world',3.6),'a4855',.2,.85)
    hit(at('no3',1.42),'618e',.26,a=.05,b=.12);hit(at('no3',2.6),'ee5e',.26);hit(at('no3',3.45),'8639',.18)
    for t in (.54,2.72,4.55): hit(at('fv',t),'cf8c',.3)
    hit(at('fv',5.76),'ee5e',.22);hit(at('fv',6.56),'ee5e',.22,.94);hit(at('fv',8.9),'5e1a',.3);hit(at('fv',9.8),'a4855',.11);hit(at('fv',12.0),'a485',.16,.9)
if K=='D':
    hit(at('feed',.34),'cf8c',.28) # d_feed2: касание иконки, два свайпа
    for t in (.76,1.14): hit(at('feed',t+.12),'a4855',.1,1.15,b=.35,fo=.15)
    hit(at('feed',1.98),'bfc1',.2,1.05);hit(at('feed',2.52),'4558',.24);hit(at('plate',.4),'9b77',.17,1.2)
    hit(at('yt',.28),'a4855',.11,.9);hit(at('yt',1.3),'4558',.18);hit(at('yt',2.5),'cf8c',.3);hit(at('yt',4.14),'5e1a',.32)
    hit(at('gpt',.46),'cf8c',.22);keys(at('gpt',.62),at('gpt',2.06));hit(at('gpt',2.42),'cf8c',.28);hit(at('gpt',5.4),'0fae',.15)
    hit(at('flip',1.62),'a4855',.16);hit(at('layers',.1),'0fae',.13);hit(at('layers',.9),'0fae',.13,.95);hit(at('layers',1.78),'0fae',.13,1.05);hit(at('layers',2.38),'0fae',.13,.9);hit(at('layers',3.05),'4558',.22)
    for t in (.26,1.12): hit(at('fv',t),'cf8c',.3)
    hit(at('fv',2.16),'5e1a',.3)
hit(at('fvi',.8),'0b20',.24,b=.9,fo=.5);hit(at('fvi',2.75),'e89f',.15)
hit(at('pro',1.6),'0fae',.17);hit(at('pro',2.96),'9b77',.22,1.2);hit(at('pro',3.58),'debe',.38);hit(at('pro',5.42),'a485',.18,.85)
o=np.tanh(o[:int(SR*DUR)]*.62);w=wave.open(OUT,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype(np.int16).tobytes());w.close()
