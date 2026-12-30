import subprocess,sys
o,s,A,V=sys.argv[1:5];A=[tuple(map(float,x.split(':')))for x in A.split()];V=[(tuple(map(float,x.split(':')))+(1,))[:3] for x in V.split()]
fc='';n=len(A);m=len(V)
for i,(a,b) in enumerate(A):fc+=f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-.03:.3f}:d=0.03[a{i}];'
for i,(a,b,k) in enumerate(V):fc+=f'[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{k},fps=30[v{i}];'
fc+=''.join(f'[a{i}]'for i in range(n))+f'concat=n={n}:v=0:a=1[a];'+''.join(f'[v{i}]'for i in range(m))+f'concat=n={m}:v=1:a=0[v]'
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',s,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-c:a','aac','-b:a','192k',o],check=True)
