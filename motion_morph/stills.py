import subprocess,os
S='/home/user/Giolo-/исходники'
R=[('v','две_недели/готовый_новый.mp4',28.65),('p','рилс31/drive/готовый_ролик.mp4',53.08),('m','рилс33/drive/видео_170210.mp4',32.93),('r','рилс34/drive/видео_170523.mp4',57.97),('d','рилс35/drive/готовый_ролик.mp4',45.1),('z','рилс36/drive/готовый_ролик.mp4',48.6),('h','рилс37/drive/готовый_ролик.mp4',47.25),('e','объясняю_просто/готовый_эскимосы.mp4',28.54)]
top={'v':.64,'p':.66,'m':.88,'r':.66,'d':.86,'z':.86,'h':1,'e':1}
want={'v':[3,5,6],'p':[0,3,9],'m':[4,5],'r':[0,7],'d':[3,6],'z':[4,6],'h':[5,1],'e':[1,5]}
D={k:(f,d) for k,f,d in R}; ps=[]
for k,l in want.items():
    f,d=D[k]
    for i in l:
        ps.append(subprocess.Popen(['ffmpeg','-nostdin','-loglevel','error','-y','-ss',f'{(i+.5)*d/10:.2f}','-i',f'{S}/{f}','-frames:v','1','-vf',f'crop=ih*{top[k]}*9/16:ih*{top[k]}:(iw-ow)/2:0,scale=540:960:flags=lanczos','-q:v','3',f'a/{k}{i}.jpg']))
[p.wait() for p in ps]
src=f'{S}/чай/готовый_чд.mp4'
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-ss','0.4','-t','3','-i',src,'-vf','fps=30,scale=810:-1','-q:v','3','a/A%03d.jpg'],check=True)
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-ss','20.8','-t','3.4','-i',src,'-vf','fps=30,scale=810:-1','-q:v','3','a/B%03d.jpg'],check=True)
