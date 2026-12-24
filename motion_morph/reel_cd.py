"""Рилсы C («мультик») и D («лента») в новом моушне. python3 reel_cd.py C|D plan|stills|render|build  (готовый ролик: READY=… READY_SS=…)"""
import json,os,subprocess,sys,re
from pathlib import Path
R=Path('/home/user/Giolo-');I=R/'исходники';SC=Path('/tmp/claude-0/s/528700751458/scratchpad');K=sys.argv[1];MODE=sys.argv[2];ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
J=lambda x:json.dumps(x,ensure_ascii=False)
def words(n):
    d=json.load(open(R/f'монтаж_слова/{n}.words.json'));return d['words'] if isinstance(d,dict) else d
if K=='C':
    A=I/'мультик_мир';H,B,X='C_хук_новый','C_тело','C_вставка_3D';RD=4.3
    # (файл, от, до) — порядок звука; None = готовый ролик
    E=[(H,.25,5.10),(B,4.10,6.75),(B,7.28,9.85),(B,9.95,12.15),(B,12.70,20.05),(X,.85,8.45),(B,29.15,34.55),(None,0,RD),(B,34.95,36.35),(B,36.35,44.50)]
    TX=(I/'мультик_мир/сценарий_для_FV.txt').read_text().strip()
else:
    A=I/'лента_d';H,B='D_хук_новый','D_тело';RD=3.6
    E=[(H,.30,5.72),(B,9.50,14.65),(B,15.48,20.05),(B,20.25,21.62),(B,22.0,28.20),(B,28.62,32.30),(B,32.70,35.95),(None,0,RD),(B,36.75,37.92),(B,37.92,45.75)]
    TX=(I/'лента_d/сценарий_для_FV.txt').read_text().strip()
# голос готового ролика под его кадрами: (секунда в ролике, пауза перед ним, длина, фразы [от, до, текст] по времени ролика)
RV={'C':(26.25,0,4.27,[(26.3,27.3,'От песни звёздочка'),(27.3,28.6,'Засияла так ярко'),(28.74,30.5,'Что взлетела прямо в небо')]),'D':(31.62,.95,2.45,[(31.68,32.34,'И один из них'),(32.34,33.0,'Прямо сейчас'),(33.0,34.0,'Может грызть акула')])}[K]
S=[];t=0
for f,a,b in E: S.append(round(t,3));t+=b-a
VO=round(t,3);TAIL=1.55;DUR=round(VO+TAIL,2)
# ---- субтитры: фраза + сколько слов дорожки в ней
CT=[('Программа вышла недавно',3)],[('Поэтому первым пользователям',3),('Раздают промокоды',2),('И бесплатный доступ',3),('К полной версии',3),('Со всеми функциями',3),('Забрать можно по ссылке',4),('В шапке профиля',3)]
PH={'C':[[('Дети включают',2),('Один и тот же мультик',5),('По 20 раз',3),('И кто-то получает',4),('За это деньги',3),('От YouTube',2)],[('А вот сколько',3),('YouTube платит',2),('За 1 миллион просмотров',4)],[('Такие ролики смотрят',3),('Зрители из разных стран',4)],[('Достаточно озвучить',2),('Ролик на английском',3)],
 [('Такие же мультики',3),('Можно сделать самому',3),('В Forge Vision',3),('Это программа',2),('В которой ролик собирается',4),('Без камеры',2),('Без микрофона',2),('И монтажа',2)],[('Даёшь ему текст',3),('Выбираешь стиль',2),('Например, 3D-мультфильм',3),('И нажимаешь',2),('«Создать ролик»',2),('Ни рисовать',2),('Ни монтировать не нужно',4)],
 [('Через 15 минут',3),('Мультик готов',2),('С монтажом',2),('И озвучкой',2),('Вот что получилось у меня',5)],[],*CT],
 'D':[[('Ты каждый день',3),('Листаешь ролики бесплатно',3),('А мог бы',3),('Их выкладывать',2),('И получать от YouTube',4),('Вот такие деньги',3)],[('Чтобы понять',2),('Что сейчас залетает',3),('Открывай YouTube',2),('И смотри',2),('Что собирает',2),('Миллионы просмотров',2)],[('Чтобы найти идею',3),('И придумать сценарий',3),('Открывай ChatGPT',3),('И попроси его об этом',5)],[('Скопируй готовый текст',3)],
 [('А чтобы превратить',3),('Сценарий в готовый ролик',4),('Открывай Forge Vision',2),('Это настоящая студия',3),('В одной программе',3)],[('Картинка',1),('Озвучка',1),('Субтитры и монтаж',3),('Делаются сами',2)],[('Даёшь ей текст',3),('И через 15 минут',4),('Ролик готов',2)],[],*CT]}[K]
subs=[]
for (f,a,b),o,ph in zip(E,S,PH):
    if not f:
        subs+=[[o+RV[1]+x-RV[0],o+RV[1]+y-RV[0],z] for x,y,z in RV[3]];continue
    ws=[w for w in words(f) if w['end']>a+.05 and w['start']<b-.05];assert len(ws)==sum(n for _,n in ph),(f,a,len(ws),[w['word'] for w in ws]);i=0
    for x,n in ph: q=ws[i:i+n];i+=n;subs.append([max(o,o+q[0]['start']-a),min(o+b-a,o+q[-1]['end']-a),x])
for i,s in enumerate(subs):
    nx=subs[i+1][0] if i+1<len(subs) else DUR
    s[1]=nx if nx-s[1]<.45 else s[1]+.2
    s[0],s[1]=round(s[0],3),round(s[1],3)
# ---- картинка
rdy=S[[e[0] for e in E].index(None)]
CTA=S[-1]
def seg(n,t0,t1,sc=None,P=None,W=None,**k): return dict(n=n,t0=round(t0,3),t1=round(t1,3),sc=sc,P=P or {},W=W,**k)
if K=='C':
    ed=(35.95-0)
    fv=dict(text=TX,style=10,fr='CB',k=['CA010','q3','q6','CB060'],zy=-70,e=dict(paste=.62,sc=[[1.25,700,.4],[1.75,1720,.55]],sty=2.72,sp=[540,930],cr=4.55,tg=[5.75,6.55,7.45],t15=8.62,rd=8.85,ed=9.62,vo=10.42,fl=11.85,fd=.55),f0=8.98)
    V=[seg('av1',0,.81,av=(H,.25,1.0)),seg('kids',.81,3.61,'c_kids2.html',None,[[0,0],[.9,.42],[1.75,1.6],[2.8,2.65]]),seg('av2',3.61,4.85,av=(H,3.86,1.14)),
       seg('plate',S[1],S[2],'x_plate.html',dict(dur=2.65,t2=1.1)),seg('world',S[2],S[4],'c_world2.html'),
       seg('fvi',S[4],S[4]+5.0,'x_fvi.html',dict(imgs=['q0','q3','q6','q4','q1','q2','q7','q5','q3','q0','q4','q6','q1','q5','q2','q7','q3','q4','q0','q6','q1','q5'],cap=['Машина','по','производству','контента']),[[0,0],[1.75,1.4],[2.75,2.5],[3.5,3.1],[5.0,4.95]]),
       seg('no3',S[4]+5.0,S[5],'c_no3c.html',None,[[0,1.27],[.24,1.5],[.62,2.1],[1.4,2.92],[2.35,3.85]]),
       seg('fv',S[5],rdy,'x_fv.html',fv),seg('ready',rdy,S[8],ready=(I/'рилс31/drive/готовый_ролик.mp4',48.6)),
       seg('av3',S[8],S[9],av=(B,34.95,1.06)),
       seg('pro',S[9],S[9]+5.65,'pro2.html',None,[[0,.2],[.55,1.46],[1.6,2.55],[2.5,3.5],[3.7,4.5],[4.45,5.3],[5.65,6.6]]),seg('cta',S[9]+5.65,DUR,cta=1)]
else:
    fv=dict(text=TX,style=1,pre=1,fr='DB',k=['n0','n1','n2','n3'],e=dict(paste=.34,sc=[[.62,1080,.36]],cr=1.12,t15=2.05,rd=2.12,fl=2.85,fd=.4),f0=2.12)
    V=[seg('av1',0,.72,av=(H,.30,1.0)),seg('feed',.72,3.5,'d_feed2.html'),seg('plate',3.5,S[1],'x_plate.html',dict(dur=1.92,num=0,t1=.05)),
       seg('yt',S[1],S[2],'d_yt2.html',None,[[0,0],[2.45,2.1],[3.05,2.5],[3.6,3.2],[4.6,4.2],[5.15,4.85]]),
       seg('gpt',S[2],S[4],'d_gpt.html'),seg('flip',S[4],S[4]+2.2,'d_flip2.html',dict(text=TX)),
       seg('fvi',S[4]+2.2,S[5],'x_fvi.html',dict(imgs=['h5','p3','m5','r0','z4','e5','v3','d3','h6','p9','m1','v5','z2','e6','r8','q5','d6','q7','v0','m4','h5','r7'],cap=['Настоящая','студия','в&nbsp;одной','программе']),[[0,.15],[.55,1.35],[1.35,2.35],[1.62,3.08],[2.15,3.44],[2.95,3.7],[3.1,4.12],[3.78,5.1]]),
       seg('layers',S[5],S[6],'d_layers2.html'),seg('fv',S[6],rdy,'x_fv.html',fv),seg('ready',rdy,S[8],ready=(I/'рилс37/drive/готовый_ролик.mp4',21.2)),
       seg('av3',S[8],S[9],av=(B,36.75,1.06)),seg('pro',S[9],S[9]+5.45,'pro2.html',None,[[0,.2],[.55,1.46],[1.55,2.55],[2.6,3.5],[3.5,4.5],[4.35,5.3],[5.45,6.6]]),seg('cta',S[9]+5.45,DUR,cta=1)]
W=SC/f'cd_{K}';W.mkdir(exist_ok=True)
def env(v):
    e=dict(os.environ);e['PARAMS']=J(v['P']);e['WARP']=J(v['W']);e['SUBS']=J([[a-v['t0'],b-v['t0'],x] for a,b,x in subs if b>v['t0'] and a<v['t1']] or [[-2,-1,'']]);return e
fr=lambda v:(round(v['t0']*30),round(v['t1']*30))
if MODE=='plan':
    print('голос',VO,'ролик',DUR)
    for v in V: print(v['n'],v['t0'],v['t1'],round(v['t1']-v['t0'],2))
    for s in subs: print(s)
if MODE=='stills':
    ps=[]
    for v in V:
        if not v['sc'] or (ONLY and v['n'] not in ONLY): continue
        d=v['t1']-v['t0'];n=int(os.environ.get('N','6'));o=W/f"st_{v['n']}";subprocess.run(['rm','-rf',o]);o.mkdir()
        ts=','.join(f'{d*(i+.6)/n:.2f}' for i in range(n));ps.append((o,n,subprocess.Popen(['node','rr.js',v['sc'],str(o),'0','0','0',ts],env=env(v))))
        if len(ps)%4==0: [p.wait() for *_,p in ps]
    for o,n,p in ps:
        p.wait();subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-pattern_type','glob','-i',f'{o}/*.jpg','-vf',f'scale=260:-1,tile={n}x1','-frames:v','1',f'{o}.png'])
if MODE=='render':
    for v in V:
        if not v['sc'] or (ONLY and v['n'] not in ONLY): continue
        a,b=fr(v);n=b-a;o=W/f"r_{v['n']}";subprocess.run(['rm','-rf',o]);o.mkdir();h=n//4+1
        ps=[subprocess.Popen(['node','rr.js',v['sc'],str(o),str(k*h),str(min(n,(k+1)*h)),'6'],env=env(v)) for k in range(4) if k*h<n];[p.wait() for p in ps]
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-framerate','180','-i',f'{o}/%06d.jpg','-vf',r"tmix=frames=6,select='eq(mod(n\,6)\,5)',setpts=N/30/TB,format=yuv420p",'-r','30','-frames:v',str(n),'-c:v','libx264','-crf','14','-preset','fast',W/f"v_{v['n']}.mp4"],check=True)
        subprocess.run(['rm','-rf',o]);print(v['n'],n,flush=True)
# ================= сборка =================
def run(*c): subprocess.run([str(x) for x in c],check=True)
FFQ=['ffmpeg','-nostdin','-v','error','-y']
X264=['-r','30','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-video_track_timescale','15360']
if MODE=='build':
    OUT=R/f"монтаж_2026-12-24/рилс{K}";OUT.mkdir(parents=True,exist_ok=True);NAME=os.environ['OUT_NAME'];dst=OUT/f'{NAME}.mp4';assert not dst.exists(),'такой файл уже есть'
    ready=os.environ.get('READY');stub=not ready
    # субтитры на аватаре и концовке + метка заглушки — прозрачные PNG тем же шрифтом
    items=[]
    for v in V:
        if v['sc']: continue
        for a,b,x in subs:
            if b>v['t0']+.02 and a<v['t1']-.02: items.append((v['n'],max(a,v['t0'])-v['t0'],min(b,v['t1'])-v['t0'],x))
    pj=W/'pngs.json';pj.write_text(J([x for *_,x in items]+['ЗАГЛУШКА · сюда встанет твой ролик']))
    (W/'p.js').write_text('''const {chromium}=require('playwright'),fs=require('fs');(async()=>{const L=JSON.parse(fs.readFileSync(process.argv[2])),b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});fs.writeFileSync(process.argv[4]+'/_p.html','<meta charset=utf-8><style>@font-face{font-family:M8;src:url(a/Manrope_800ExtraBold.ttf)}*{margin:0}body{background:transparent;color:#fff}#s{position:absolute;left:0;right:0;top:1584px;text-align:center}#s span{display:inline-block;padding:14px 34px 18px;border-radius:28px;background:rgba(5,7,6,.9);font:58px M8;white-space:nowrap}</style><div id=s><span></span></div>');await p.goto('file://'+process.argv[4]+'/_p.html');await p.evaluate(()=>document.fonts.load('10px M8','Аа1'));
for(let i=0;i<L.length;i++){await p.evaluate(([t,z])=>{const s=document.querySelector('#s'),q=s.firstChild;q.textContent=t;s.style.top=z?'150px':'1584px';q.style.fontSize=z?'38px':'58px';q.style.background=z?'#ecc66e':'rgba(5,7,6,.9)';q.style.color=z?'#1a1204':'#fff'},[L[i],i==L.length-1]);await p.screenshot({path:process.argv[3]+'/s'+i+'.png',omitBackground:true})}await b.close();fs.unlinkSync(process.argv[4]+'/_p.html')})()''')
    subprocess.run(['cp',W/'p.js','_p.js']);run('node','_p.js',pj,W,os.getcwd());os.remove('_p.js')
    ps=[]
    for v in V:
        n=fr(v)[1]-fr(v)[0];o=W/f"v_{v['n']}.mp4"
        if v['sc']: continue
        its=[(i,a,b) for i,(m,a,b,x) in enumerate(items) if m==v['n']]
        if v.get('av'):
            f,ss,z=v['av'];inp=['-ss',ss,'-i',A/f'{f}.mp4'];vf=f"fps=30,scale={int(1080*z/2)*2}:-2:flags=lanczos,crop=1080:1920:(iw-1080)/2:(ih-1920)*0.3"
        elif v.get('ready'):
            f,ss=v['ready']
            if ready: f,ss=ready,float(os.environ.get('READY_SS','0'))
            inp=['-ss',ss,'-i',f];vf="fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920"
            if stub: its=[(len(items),0,99)]
        else: inp=['-i',I/'общие/СТА_ПОД_РИЛСЫ.mp4'];d=v['t1']-v['t0'];vf=f"select='not(between(t,2.21,2.74))',setpts=N/FRAME_RATE/TB,setpts=PTS*{max(1,d/3.5):.4f},fps=30,scale=1080:-2:flags=lanczos,pad=1080:1920:0:(oh-ih)*0.45:color=0x0b0f14"
        fc=f'[0:v]{vf},setsar=1[b0]';pre='b0'
        for k,(i,a,b) in enumerate(its): inp+=['-i',W/f's{i}.png'];fc+=f";[{pre}][{k+1}:v]overlay=enable='between(t,{a:.3f},{b-.001:.3f})'[b{k+1}]";pre=f'b{k+1}'
        ps.append(subprocess.Popen([str(x) for x in FFQ+inp+['-filter_complex',fc+f';[{pre}]tpad=stop_mode=clone:stop_duration=1[o]','-map','[o]','-an','-frames:v',n]+X264+[o]]))
    assert all(p.wait()==0 for p in ps)
    (W/'l.txt').write_text(''.join(f"file 'v_{v['n']}.mp4'\n" for v in V))
    run(*FFQ,'-f','concat','-safe','0','-i',W/'l.txt',*X264,W/'video.mp4')
    # голос
    inp=[];fc='';n=0
    for f,a,b in E:
        if f:
            inp+=['-ss',a,'-t',b-a,'-i',A/f'{f}.mp4'];fc+=f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.012,afade=t=out:st={b-a-.02:.3f}:d=0.02,apad,atrim=0:{b-a:.4f},asetpts=PTS-STARTPTS[a{n}];'
        elif ready: inp+=['-ss',RV[0],'-t',RV[2],'-i',ready];fc+=f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={os.environ.get('RV_DB','0')}dB,afade=t=in:d=0.03,afade=t=out:st={RV[2]-.06:.3f}:d=0.06,adelay={int(RV[1]*1000)}:all=1,aresample=48000:async=1:first_pts=0,apad,atrim=0:{b-a:.4f},asetpts=PTS-STARTPTS[a{n}];"
        else: inp+=['-f','lavfi','-t',b-a,'-i','anullsrc=r=48000:cl=stereo'];fc+=f'[{n}:a]atrim=0:{b-a:.4f},asetpts=PTS-STARTPTS[a{n}];'
        n+=1
    fc+=''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,apad=pad_dur=4,loudnorm=I=-16:TP=-3,atrim=0:{DUR}[o]'
    run(*FFQ,*inp,'-filter_complex',fc,'-map','[o]','-ar','48000',W/'voice.wav')
    run('python3','sfx_cd.py',K,DUR,W/'sfx.wav',J({v['n']:[v['t0'],v['W']] for v in V}))
    run(*FFQ,'-i',W/'video.mp4','-i',W/'voice.wav','-i',W/'sfx.wav','-filter_complex',f'[1:a][2:a]amix=inputs=2:duration=longest:normalize=0,apad=pad_dur=4,loudnorm=I=-14:TP=-2,atrim=0:{DUR}[a]','-map','0:v','-map','[a]','-c:v','libx264','-b:v','6M','-maxrate','8M','-bufsize','12M','-preset','medium','-c:a','aac','-b:a','192k','-ar','48000','-t',DUR,'-movflags','+faststart',dst);print(dst)
