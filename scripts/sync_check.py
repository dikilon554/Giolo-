"""Совпал ли голос с картинкой: sync_check.py ролик.mp4 дорожка.mp4 секунда_в_дорожке ожидаемая_секунда_в_ролике"""
import sys,subprocess,numpy as np
def rd(f,ss=0,t=None):
    c=["ffmpeg","-v","error","-ss",str(ss)]+(["-t",str(t)] if t else [])+["-i",f,"-ac","1","-ar","8000","-f","s16le","-"]
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.int16).astype(float)
a=rd(sys.argv[1]);x=rd(sys.argv[2],float(sys.argv[3]),3);n=len(a)+len(x)
c=np.fft.irfft(np.fft.rfft(a,n)*np.conj(np.fft.rfft(x,n)),n);r=np.argmax(c[:len(a)])/8000
print(round(r,3),'ждали',sys.argv[4],'ОК' if abs(r-float(sys.argv[4]))<.05 else 'СДВИГ')
