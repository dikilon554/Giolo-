"""Кадры готовых роликов 24.12 (медвежонок, интернет) целиком 9:16 — для сцен C и D. python3 frames_2412.py"""
import subprocess
C = '../исходники/мультик_мир/готовый_медвежонок.mp4'
D = '../исходники/лента_d/готовый_интернет.mp4'
FF = ['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss']
jobs = [(C, 18.85, 'CB'), (C, 1, 'CA'), (C, 5.3, 'CC'), (C, 9.3, 'CE'), (D, 28.27, 'DB'), (D, 1.7, 'DA')]
ps = [subprocess.Popen(FF + [str(t), '-t', '4', '-i', f, '-vf', 'fps=30,scale=720:1280', '-q:v', '3', f'a/{n}%03d.jpg']) for f, t, n in jobs]
ps += [subprocess.Popen(FF + [str(t), '-i', C, '-frames:v', '1', '-vf', 'scale=540:960', '-q:v', '3', f'a/q{i}.jpg'])
       for i, t in enumerate([2.4, 7.2, 12, 16.6, 24.6, 27, 31.5, 35.5])]
assert all(p.wait() == 0 for p in ps)
print('готово')
