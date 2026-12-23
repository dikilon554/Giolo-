import json, subprocess, shutil, os
R='/home/user/Giolo-'
# --- склейка A: ролик → «ты досмотрел» → новый хук → остальное
os.makedirs(f'{R}/исходники/рилсdA2', exist_ok=True)
fc=('[0:v]split=3[a][b][c];[a]trim=6.88:20.24,setpts=PTS-STARTPTS[v0];[b]trim=0:6.88,setpts=PTS-STARTPTS[v1];[c]trim=start=20.24,setpts=PTS-STARTPTS[v2];'
    '[0:a]asplit=3[d][e][f];[d]atrim=6.88:20.24,asetpts=PTS-STARTPTS[a0];[e]atrim=0:6.88,asetpts=PTS-STARTPTS[a1];[f]atrim=start=20.24,asetpts=PTS-STARTPTS[a2];'
    '[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][au]')
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{R}/исходники/рилсdA/dA_аватар.mp4','-filter_complex',fc,'-map','[v]','-map','[au]','-c:v','libx264','-crf','17','-c:a','aac','-b:a','192k',f'{R}/исходники/рилсdA2/dA2_аватар.mp4'],check=True)
j=json.load(open(f'{R}/монтаж_слова/dA_аватар.words.json'))
def mv(t): return t-6.88 if 6.88<=t<20.24 else (t+13.36 if t<6.88 else t)
for w in j['words']:
    d=w['end']-w['start']; w['start']=round(mv(w['start']),2); w['end']=round(w['start']+d,2)
j['words'].sort(key=lambda w:w['start']); j['source']='dA2_аватар.mp4'
json.dump(j,open(f'{R}/монтаж_слова/dA2_аватар.words.json','w'),ensure_ascii=False)
shutil.copytree(f'{R}/hf_ui_test/assets/rdA',f'{R}/hf_ui_test/assets/rdA2',dirs_exist_ok=True)
import glob
for i in (2,3): shutil.copy(glob.glob(f'{R}/исходники/рилс29/drive2/s{i}_*.jpg')[0], f'{R}/hf_ui_test/assets/rdA2/s{i}.jpg')

