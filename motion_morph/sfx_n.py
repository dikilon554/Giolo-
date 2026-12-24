# звуки ночных рилсов: python3 sfx_n.py длина выход.wav '[[t,"id",громкость,высота],["keys",a,b],…]'  (один звук на действие)
import sys,json,wave,glob,random,subprocess
import numpy as np
DUR,OUT,L=float(sys.argv[1]),sys.argv[2],json.loads(sys.argv[3])
src=open('sfx_real.py').read();exec(src[src.index('import numpy'):src.index('# правило 23.12')].replace("K=sys.argv[1];D={'yt':4.6,'fvi2':4.95,'no3b':3.8,'pro2':6.3}[K]","D=DUR"))
rnd=random.Random(7);KS=[np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2) for f in sorted(glob.glob('../исходники/звуки/клавиши/k*.wav'))]
for x in L:
    if x[0]=='keys':
        t,last=x[1],-1
        while t<x[2]:
            i=rnd.choice([k for k in range(len(KS)) if k!=last]);last=i;w=KS[i];w=w/(np.abs(w).max()+1e-9)*.16*rnd.uniform(.6,1);q=int(t*SR);m=min(len(w),len(o)-q);o[q:q+m]+=w[:m];t+=rnd.uniform(.055,.13)
    else: hit(x[0],x[1],x[2],x[3] if len(x)>3 else 1,b=x[4] if len(x)>4 else None)
o=np.tanh(o[:int(SR*DUR)]*.62);w=wave.open(OUT,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype(np.int16).tobytes());w.close()
