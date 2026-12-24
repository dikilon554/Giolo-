"""Картинки для ночных рилсов 24.12 (№57, A, B, C, №44, №45): обложки каналов, баннеры, логотипы, первые 4 с и кадры готовых роликов. python3 frames_night.py"""
import subprocess as sp, glob, os
I='../исходники/'; FF=['ffmpeg','-nostdin','-v','error','-y']
def run(L):
    for i in range(0,len(L),6):
        for p in [sp.Popen(c) for c in L[i:i+6]]: assert p.wait()==0,p.args
J=[]
CH={'hr':'thehypotheticalroom','od':'OrganDramaEnglish','lh':'LittleLessHurry','gv':'глубина_вселенной','vj':'выживший'}
for k,d in CH.items():
    for i,f in enumerate(sorted(glob.glob(f'{I}каналы/{d}/[0-9]*.jpg'))[:12]): J.append(FF+['-i',f,'-vf','scale=960:540:force_original_aspect_ratio=increase:flags=lanczos,crop=960:540','-q:v','2',f'a/{k}{i+1:02d}.jpg'])
    J.append(FF+['-i',f'{I}каналы/{d}/аватар.jpg','-vf','scale=400:400','-q:v','2',f'a/{k}ava.jpg'])
for n in ('midjourney','runway','elevenlabs'): J.append(FF+['-i',f'../материалы_для_моушна/скриншоты/рилс22/logos/{n}.png','-update','1',f'a/lg_{n}.png'])
V={'XH':'чай/готовый_чд.mp4','XK':'рилс32/drive/готовый_космос.mp4','XZ':'рилс36/drive/готовый_ролик.mp4','XM':'рилс33/drive/видео_170210.mp4','XD':'рилс25п/25п_готовый.mp4','XP':'рилс29/готовый_ролик.mp4','XR':'рилс34/drive/видео_170523.mp4','XE':'объясняю_просто/готовый_эскимосы.mp4','XG':'рилс37/drive/готовый_ролик.mp4','XT':'рилс35/drive/готовый_ролик.mp4'}
for k,f in V.items():
    J.append(FF+['-i',I+f,'-t','4','-vf','fps=30,scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280','-q:v','3',f'a/{k}%03d.jpg'])
for k,f in V.items():
    d=float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',I+f],capture_output=True,text=True).stdout)
    for i in range(8): J.append(FF+['-ss',f'{d*(i+.6)/8:.2f}','-i',I+f,'-frames:v','1','-vf','scale=540:960:force_original_aspect_ratio=increase,crop=540:960','-q:v','3',f'a/{k}q{i}.jpg'])
run(J);print('готово',len(J))
