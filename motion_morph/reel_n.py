"""Ночные рилсы 24→25.12 в новом моушне. python3 reel_n.py 57|A|B|C|44|45 plan|stills|render|build [сцены]; build: OUT_NAME=…
Картинки — frames_night.py, сцены-шаблоны — mk6.py. Готовый ролик заменить: READY=файл (и поправить RV/тексты)."""
import json,os,subprocess,sys,time
from pathlib import Path
R=Path('/home/user/Giolo-');I=R/'исходники';A=I/'ночь_2412';SC=Path('/tmp/claude-0/s/528700751458/scratchpad');K=sys.argv[1];MODE=sys.argv[2];ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
J=lambda x:json.dumps(x,ensure_ascii=False)
def words(n):
    d=json.load(open(R/f'монтаж_слова/{n}.words.json'));return d['words'] if isinstance(d,dict) else d
X64=lambda *a:None
# ================= общие тексты
CTA='Программа вышла недавно|поэтому первым пользователям|раздают промокоды|и бесплатный доступ|к полной версии|со всеми функциями|забрать можно по ссылке|в шапке профиля'
BH=['Что будет, если ты упадёшь в чёрную дыру? Сначала ты даже ничего не почувствуешь. Потом ноги начнёт тянуть сильнее, чем голову. Твоё тело вытянется, как макаронина.','Свет звёзд позади сожмётся в одну яркую точку. Друг на корабле увидит, что ты застыл на краю и медленно гаснешь. А для тебя время будет идти как обычно.','Назад дороги уже нет. И что там в самом центре, не знает никто.']
ZM=['В первые 24 часа зомби-апокалипсиса погибнет 90 процентов людей. Но большинство убьёт не зомби, а собственная паника. Запомни три правила, чтобы дожить до второго дня.','Первое. Забудь про супермаркеты: толпа побежит за едой и устроит давку. Ищи маленькие магазины, аптеки или стройматериалы.','Второе. Не сиди на первом этаже. Найди дом с металлической лестницей и сломай первые ступени: зомби не умеют лазать.','Третье. Самый опасный хищник — это человек. Выживание — это не про силу. Это про холодный расчёт.']
MR=['Это самое глубокое место на планете, а знаем мы о нём меньше, чем о Луне. Марианская впадина уходит почти на 11 километров вниз. Давление там раздавило бы человека мгновенно, будто сверху стоят сотни слонов.','И всё равно там живут существа, светящиеся, прозрачные, будто с другой планеты. Но на самом дне нашли не только жизнь. Пластиковый пакет и обёртку от конфет.','Мы ещё не изучили дно океана, но мусор туда уже добрался.']
KS=['Прямо сейчас над твоей головой летают миллионы кусков мусора. Старые спутники, обломки ракет, даже потерянная перчатка космонавта. И всё это несётся со скоростью пули, только в десять раз быстрее.','Один болт на такой скорости пробивает спутник насквозь. Мусора так много, что он грозит запереть нас на планете. Это называется синдром Кесслера.','Обломки бьют друг друга и плодят новые обломки. Тогда орбита станет стеной, и ракетам будет не прорваться.']
MD=['Представь, что ты заболел пять тысяч лет назад. У тебя высокая температура, сильная боль и слабость. Но больниц, таблеток и врачей в привычном понимании ещё не существует.','Как же люди пытались вылечиться? В древности болезни часто считали наказанием богов или воздействием злых духов.','Поэтому первым делом люди обращались к шаманам и жрецам. Те проводили странные ритуалы, читали заклинания и пытались изгнать болезнь из тела.']
FI=['XHq0','XPq2','XRq3','XMq3','XKq6','XEq1','XDq2','XZq3','XRq5','XTq2','XMq4','XPq5','XKq1','XGq1','XRq7','XHq3','XPq1','XEq3','XMq1','XKq4','XTq5','XRq1']
fv=lambda txt,style,fr,L,e,**k:dict(text=' '.join(txt),style=style,fr=fr,k=[fr+f'q{i}' for i in (0,2,4,6)],e=dict(fy=700,**e),f0=99 if not k.get('f0') else k.pop('f0'),**k)
MUS=None;SUBCSS=''
PLAT=(I/'общие/СКОЛЬКО_ПЛАТИТ_ЮТУБ.mp4',.75,1.22)  # съёмка экрана камерой: файл, начало, увеличение
from PIL import Image as _P
INH=_P.open('a/inc_dark.jpg').height
SL=['Что будет, если не спать трое суток? Первая ночь проходит легко: ты смотришь сериалы и думаешь, что победил сон. На вторые сутки мозг начинает засыпать кусочками. Ты моргнул, а прошло пять секунд.','На третий день стены будто дышат, а в тёмном углу кто-то стоит. Там никого нет, это мозг показывает сон прямо наяву. Ты споришь с холодильником и проигрываешь.','А потом тело просто выключает тебя, даже если ты стоишь. Попробуешь не спать сегодня?']
if K=='57':
    N='57_аватар';RD=5.4;RDY=I/'рилс57/готовый_не_спать.mp4'
    E=[(N,.30,50.12),(None,0,RD),(N,50.55,59.40)]
    PH=['Я нашёл|три новые темы|для YouTube|о которых|почти никто не говорит|и в конце покажу|как делать такие же|ролики|первая называется|«Что будет, если»^4|этому каналу|нет и двух месяцев|а у него уже|18 миллионов|просмотров|а вот сколько|YouTube платит|за один миллион|вторая показывает|что творится|с твоими органами|когда ты, например|часами сидишь|в телефоне|здесь уже|больше 9 миллионов|и третья –|уютные ролики|о жизни обычных семей|тут всего|13 роликов|а посмотрели их|больше 3,5 миллионов^4|раз|теперь о том|как делать такие же|выбираешь тему|которая тебе ближе|и просишь ChatGPT^4|написать по ней|сценарий|для минутного ролика|вставляешь его|в Forge Vision^2|выбираешь|формат и стиль|и нажимаешь|«Создать ролик»|он сам|нарисует картинки|озвучит их|и всё смонтирует|через 15 минут|ролик готов|вот такой',None,CTA.replace('первым пользователям','первым|пользователям')]
    RV=(.35,0,5.35,[(.5,1.36,'На вторые сутки'),(1.36,2.5,'Мозг начинает засыпать'),(2.52,3.3,'Кусочками'),(3.5,4.42,'Ты моргнул'),(4.5,5.7,'А прошло 5 секунд')])
    SUBCSS="#sub{top:1560px}#sub span{font:84px ORA!important;letter-spacing:0;padding:8px 40px 18px!important;background:rgba(5,7,6,.88)!important}"
    MUS=('57',-30)
if K=='A':
    H,B='A_хук','A_тело';RDY=None
    E=[(H,.30,5.36),(B,3.90,8.05),(B,8.72,12.12),(B,12.70,15.82),(B,16.50,20.70),(B,21.35,24.72),(B,25.35,26.84),('sil',0,1.12),(B,26.92,33.10),(B,33.72,35.33),(B,38.82,43.36),(B,47.90,56.44)]
    PH=['Нейрогенераторы|стоят очень дорого|а у меня есть метод|как делать ролики|намного дешевле','Вот сколько|по деньгам выходит|три сервиса|которые нужны|для одного ролика','Картинки|Midjourney|120 долларов в месяц','Видео|Runway|95 долларов в месяц','Озвучка|ElevenLabs^2|299 долларов в месяц','Вместе почти 500|долларов в месяц|и это ещё|без монтажа','А можно открыть|Forge Vision',None,'Картинка|анимация|озвучка|субтитры|и монтаж|в одной программе|без токенов|и без лимитов','Shorts|и длинные ролики','На один ролик|уходит 15 минут|так что за вечер|можно сделать|до десятка роликов',CTA]
    RV=None
if K=='B':
    H,B='B_хук','B_тело';RD=8.2;RDY=I/'рилс36/drive/готовый_ролик.mp4'
    E=[(H,.30,4.88),(B,4.45,6.28),(B,7.10,9.02),(B,9.28,11.90),(B,12.55,17.0),(B,17.76,20.10),(B,20.76,25.85),(B,26.58,35.62),(None,0,RD),(B,36.52,40.0),(B,40.82,49.66)]
    PH=['YouTube может платить|вот такие деньги|за ролики|которые делаются|за 15 минут','Сейчас покажу|как это выглядит','Я занимаюсь YouTube|больше 9 лет','Сохрани это видео|чтобы не потерялось|в ленте','Заходишь на YouTube|и находишь любое|вирусное видео|смотришь|сколько у него просмотров','А вот сколько|YouTube платит|за миллион просмотров','Открываешь ChatGPT^3|и просишь написать|сценарий|для минутного ролика|на эту тему|копируешь','Дальше ролик делает|Forge Vision|это программа|в которой можно делать|любые ролики пачками|вставляешь текст|выбираешь стиль|и через 15 минут|ролик готов',None,'Остаётся выложить его|на YouTube|и ждать|пока ролик|наберёт просмотры',CTA]
    RV=(0,0,8.15,[])
if K=='C':
    H,B='C_хук','C_тело24';RD=7.75;RDY=I/'рилс33/drive/видео_170210.mp4'
    E=[(H,.30,4.38),(B,6.55,8.18),(B,8.50,10.92),(B,11.25,16.18),(B,16.38,17.78),(B,18.10,25.68),(B,26.48,30.58),(None,0,RD),(B,30.72,34.05),(B,34.34,45.04)]
    PH=['Ты можешь получать|вот такие выплаты|с YouTube|если повторишь|эти три шага','Сохрани|чтобы не потерять','Смотри|сколько YouTube платит|за миллион просмотров','Ролики я делаю|в Forge Vision^2|это настоящая машина|по производству|качественного контента','Сейчас покажу|как это выглядит','Первое|вставляешь сценарий|это может быть текст|из ChatGPT^3|или любой другой|твой текст|второе|выбираешь стиль|из библиотеки','Третье|нажимаешь|«Создать ролик»|через 15 минут|ролик готов',None,'Картинка|озвучка|субтитры|и монтаж|уже внутри','Остаётся выложить его|на YouTube|и ждать|вот такие выплаты|'+CTA]
    RV=(0,0,7.7,[])
if K=='44':
    N='44_аватар';RD=8.9;RDY=I/'рилс32/drive/готовый_космос.mp4'
    E=[(N,.30,11.12),(N,11.52,45.22),(None,0,RD),(N,45.42,57.30)]
    PH=['С 10 вечера|до 8 утра|ты спишь|с 9 до 5|ты на работе|или в школе|с 6 до 7|листаешь ленту|в кровати|остаётся всего 2 часа|чтобы зарабатывать|сейчас покажу как','Заходишь на YouTube|и находишь любой|популярный канал|смотришь|сколько там просмотров|а вот сколько|YouTube платит|за 1 миллион просмотров|такие ролики|можно делать самому|и я покажу как|открываешь ChatGPT^3|и просишь|придумать идеи|для роликов|похожих на этот канал|выбираешь любую|и просишь написать|по ней сценарий|для минутного ролика|копируешь|дальше открываешь|Forge Vision^1|это программа|в которой ролик|получается сразу|с озвучкой|субтитрами|и без водяного знака|вставляешь текст|выбираешь|формат и стиль|и нажимаешь|«Создать ролик»|через 15 минут|получаешь вот такой|короткий ролик',None,'Выкладывай такие|каждый день|и получай|вот такие выплаты|'+CTA]
    RV=(0,0,8.85,[])
    SUBCSS="#sub{top:1590px}#sub span{font:52px M8!important;letter-spacing:-1px;padding:10px 28px 15px!important;border-radius:24px!important}"
    MUS=('44',-31)
if K=='45':
    N='45_аватар';RD=6.65;RDY=I/'рилс25п/25п_готовый.mp4'
    E=[(N,.30,7.12),(N,7.42,10.55),(N,10.86,13.28),(N,13.36,30.02),(None,0,RD),(N,30.42,41.92)]
    PH=['Ещё недавно ИИ|мог сделать|только пару секунд видео|да и те|выглядели странно|сейчас целый ролик|получается|из одного текста','Я давно занимаюсь|ютубом|и вижу, как быстро|это изменилось','А вот сколько|YouTube платит|за 1 миллион просмотров','Сценарий для ролика|берёшь из ChatGPT^4|открываешь чат|и просишь написать|сценарий|для минутного ролика|на любую тему|ролик из этого сценария|делает Forge Vision^2|ты не рисуешь|не озвучиваешь|и не монтируешь|вставляешь текст|выбираешь|формат и стиль|и через 15 минут|ролик готов',None,'Дальше остаётся|выложить ролик|на YouTube|'+CTA]
    RV=(0,0,6.6,[])
# ================= время
S=[];t=0
for f,a,b in E: S.append(round(t,3));t+=b-a
VO=round(t,3);DUR=round(VO+1.5,2)
def at(sec,f=None):
    """секунда дорожки -> секунда рилса"""
    for (n,a,b),o in zip(E,S):
        if n and n!='sil' and (f is None or n==f) and a-.001<=sec<=b+.001: return round(o+sec-a,3)
    raise Exception((K,f,sec))
subs=[];WT={}
import re
for (f,a,b),o,ph in zip(E,S,PH):
    if not f: subs+=[[o+RV[1]+x-RV[0],o+RV[1]+y-RV[0],z] for x,y,z in RV[3]];continue
    if f=='sil': continue
    ws=[w for w in words(f) if w['end']>a+.05 and w['start']<b-.05 and (w['start']+w['end'])/2<b and w['word'].strip() not in('Продолжение','следует...')];P_=[]
    for p in ph.split('|'):
        m=re.match(r'(.*)\^(\d+)$',p);P_.append((m[1],int(m[2])) if m else (p,len(p.split())))
    assert len(ws)==sum(n for _,n in P_),(f,a,len(ws),sum(n for _,n in P_),[w['word'] for w in ws],P_);i=0
    for x,n in P_:
        q=ws[i:i+n];i+=n;x=x[0].upper()+x[1:] if x[0]!='«' else x;subs.append([max(o,o+q[0]['start']-a),min(o+b-a,o+q[-1]['end']-a),x.replace(' –','')])
for i,s in enumerate(subs):
    nx=subs[i+1][0] if i+1<len(subs) else DUR
    s[1]=nx if nx-s[1]<.45 else s[1]+.2
    s[0],s[1]=round(s[0],3),round(s[1],3)
r_=None in [e[0] for e in E] and [e[0] for e in E].index(None);rdy=S[r_] if r_ else None;aft=S[r_+1] if r_ else None
def seg(n,t0,t1,sc=None,P=None,W=None,**k): return dict(n=n,t0=round(t0,3),t1=round(t1,3),sc=sc,P=dict(P or {},_sub=SUBCSS),W=W,**k)
def wt(txt,f=None):
    """время фразы субтитров (первая с таким началом)"""
    return next(s[0] for s in subs if s[2].lower().startswith(txt.lower()))
def tail():
    """концовка: аватар «Программа вышла недавно» → промокоды → СТА"""
    p0,p1=wt('Программа вышла'),wt('Поэтому первым');g=lambda x:wt(x)-p1+.04
    ln=next(e for e in E[::-1] if e[0] not in(None,'sil'));fz=ln[1]+p0-S[-1]
    W=[[0,.2],[.5,1.46],[g('Раздают промокоды'),2.55],[g('И бесплатный доступ'),3.5],[g('К полной версии'),4.5],[g('Со всеми функциями'),5.3],[g('Забрать можно')-.04,6.6]]
    return [seg('av9',p0-.04,p1-.04,av=(ln[0],round(fz-.04,3),1.06)),seg('pro',p1-.04,wt('Забрать можно'),'pro2.html',None,W,fx=[[1.6,'0fae',.17],[2.96,'9b77',.22,1.2],[3.58,'debe',.38],[5.42,'a485',.18,.85]]),seg('cta',wt('Забрать можно'),DUR,cta=1)]
VW=[[0,0],[1.1,1.0],[2.0,2.1],[2.8,2.5],[3.4,3.25],[4.5,4.85]]
FVI=[[.8,'0b20',.24],[2.75,'e89f',.15]]
def tm(name,t0,t1,fr,ready=.55,style=1,text=BH,fl=None):
    """только таймер 00:00→15:00 и ролик с кнопкой: конец сцены Forge Vision"""
    d=t1-t0;o=1.36;q=o+d-ready
    return seg(name,t0,t1,'x_fv3.html',dict(text=' '.join(text),style=style,pre=1,fr=fr,k=[fr+'q0']*4,f0=99,pb=q+ready-.32,e=dict(paste=.2,sc=[],cr=.8,t15=q-.12,rd=q,fl=fl or q+ready-.3,fd=.28)),[[0,o],[d,o+d]],fx=[[q+ready-.3,'a485',.16,.9]])
V=[]
if K=='57':
    a=lambda x:at(x,N) if x<50.3 else at(x,N)
    CHV=lambda c:[[x['название'],x['коротко']] for x in (lambda d:d.get('ролики') or d['видео_список'])(json.load(open(I/f'каналы/{c}/данные.json')))[:12]]
    def ch(i,k,c,name,h,sb,n,date,total,t0,t1,T,**kw):
        D=t1-t0;T={x:([[q[0]-t0,q[1]] for q in y] if x=='vid' else y-t0) for x,y in T.items()}
        fx=[[.12,'4558',.2]]+[[q[0],'cf8c',.2] for q in T.get('vid',[])][:1]+[[T['ab'],'a4855',.1,.9]]+[[T[x],'cf8c',.26] for x in('date','n') if x in T]+[[T['view'],'0fae',.2]]
        return seg('ch'+str(i),t0,t1,'n_ch.html',dict(i=i,k=k,name=name,h=h,subs=sb,n=n,date=date,total=total,v=CHV(c),t=T,dur=round(D,2),**kw),fx=fx)
    TH=[dict(l='«Что будет,<br>если»',im='hr01',ic='lock'),dict(l='Твои<br>органы',im='od01',ic='lock'),dict(l='Жизнь<br>семей',im='lh01',ic='lock')]
    V=[seg('av1',0,a(1.98),av=(N,.30,1.0)),seg('three',a(1.98),a(5.98),'n_three.html',dict(c=[dict(ic='lock',l='Тема')]*3,t=[.02,.22,.42],shake=.9,go='Как делать такие же',goT=a(3.72)-a(1.98)),fx=[[.1,'a4855',.11,.9],[.95,'4ce5',.16],[1.85,'4558',.2]]),
       ch(1,'hr','thehypotheticalroom','Hypo Room','@thehypotheticalroom','83,8 тыс.','64','1 нояб. 2026 г.','18 398 281',a(5.98),a(12.66),dict(vid=[[a(7.1),0],[a(7.9),1]],ab=a(8.75),date=a(9.5),view=a(11.0))),
       seg('plate',a(12.66),a(15.3),clip=PLAT),
       ch(2,'od','OrganDramaEnglish','Organ Drama','@organdramaenglish','20,6 тыс.','94','28 сент. 2026 г.','9 505 291',a(15.3),a(22.5),dict(vid=[[a(17.3),0],[a(19.2),1]],ab=a(20.5),view=a(21.35))),
       ch(3,'lh','LittleLessHurry','Little Less Hurry','@littlelesshurry','4,09 тыс.','13','8 нояб. 2026 г.','3 824 399',a(22.5),a(30.3),dict(vid=[[a(23.7),0],[a(24.7),1]],ab=a(25.75),n=a(26.7),view=a(28.7))),
       seg('av2',a(30.3),a(32.6),av=(N,30.3,1.12)),
       seg('pick',a(32.6),a(34.75),'n_three.html',dict(c=TH,t=[.02,.1,.18],open=.02,pick=1.35),fx=[[.1,'a4855',.11,.9],[1.35,'cf8c',.28]]),
       seg('gpt',a(34.75),a(38.42),'n_gpt.html',dict(Q='Напиши сценарий на минуту: что будет, если не спать трое суток?',hd='Сценарий · «Что будет, если»',L=SL),[[0,.1],[.3,.62],[1.35,2.06],[1.6,2.42],[2.75,4.3],[3.67,5.5]],fx=[['keys',.62,2.06],[2.42,'cf8c',.26]]),
       seg('fv',a(38.42),a(43.48),'x_fv3.html',fv(SL,19,'XN',0,dict(paste=a(39.0)-a(38.42),sc=[[a(39.75)-a(38.42),700,.5]],fmt=a(40.75)-a(38.42),sf=[a(40.9)-a(38.42),.4],sty=a(41.5)-a(38.42),cr=a(42.6)-a(38.42),t15=30,rd=40,fl=60)),fx=[[a(39.0)-a(38.42),'cf8c',.3],[a(40.75)-a(38.42),'cf8c',.26],[a(42.6)-a(38.42),'cf8c',.32]]),
       seg('fvi',a(43.48),a(47.2),'x_fvi.html',dict(imgs=FI,cap=['Картинки,','озвучка,','<br>монтаж']),[[0,.1],[.6,1.9],[1.0,3.0],[1.8,3.42],[2.95,3.6],[3.72,4.6]],fx=FVI),
       tm('tm',a(47.2),rdy,'XN',.55,19,SL),seg('ready',rdy,aft,ready=1)]+tail()
if K=='A':
    a=lambda x:at(x,B);h=lambda x:at(x,H)
    r0=S[2]-.05;rt=lambda x:a(x)-r0;te=S[6]-.02
    V=[seg('av1',0,h(2.24),av=(H,.30,1.0)),seg('slider',h(2.24),S[1],'n_slider.html',dict(d=1.7),fx=[[.1,'a4855',.12,.9],[.8,'cf8c',.24]]),
       seg('three',S[1],r0,'n_three.html',dict(c=[dict(ic='pic',l='Картинки'),dict(ic='play',l='Видео'),dict(ic='mic',l='Озвучка')],t=[.05,.35,.65],shake=a(5.25)-S[1]),fx=[[.15,'0fae',.16],[.45,'0fae',.16,.95],[.75,'0fae',.16,1.05]]),
       seg('receipt',r0,te,'n_receipt.html',dict(t=dict(n=[rt(8.8),rt(12.8),rt(16.6)],p=[rt(10.45),rt(14.2),rt(18.75)],sum=rt(21.6),mt=rt(24.1),out=te-r0-.42)),fx=[[rt(8.8),'9b77',.2,1.1],[rt(10.5),'4558',.18],[rt(12.8),'9b77',.2,1.15],[rt(14.25),'4558',.18],[rt(16.6),'9b77',.2,1.05],[rt(18.8),'4558',.18],[rt(21.95),'12b3',.22],[rt(24.1),'cf8c',.2],[te-r0-.4,'debe',.3]]),
       seg('fvi',te,S[8]-.02,'x_fvi.html',dict(imgs=FI,cap=['&nbsp;']),[[0,.2],[.75,1.1],[1.4,1.95],[S[8]-.02-te,2.95]],fx=FVI[:1]),
       seg('icons',S[8]-.02,a(31.5),'n_icons.html',dict(items=[dict(k='pic',l='Картинка',t=.02),dict(k='anim',l='Анимация',t=a(27.72)-S[8]),dict(k='mic',l='Озвучка',t=a(28.66)-S[8]),dict(k='sub',l='Субтитры',t=a(29.54)-S[8]),dict(k='cut',l='Монтаж',t=a(30.15)-S[8])],ck=a(30.75)-S[8]),fx=[[a(x)-S[8]+.08,'0fae',.14,p] for x,p in((26.95,1),(27.72,.95),(28.66,1.05),(29.54,.9),(30.15,1.1))]+[[a(30.85)-S[8],'4558',.2]]),
       seg('nolim',a(31.5),S[9],'n_icons.html',dict(items=[dict(k='coin',l='Токены',t=.08,off=1),dict(k='inf',l='Лимиты',t=a(32.3)-a(31.5),off=1)],lh=.32),fx=[[.36,'ee5e',.22],[a(32.3)-a(31.5)+.28,'ee5e',.22,.94]]),
       seg('fmt',S[9],S[10],'n_fmt2.html',dict(fr='XG',t2=a(34.35)-S[9]),fx=[[a(34.4)-S[9],'a4855',.13,1.05]]),
       seg('ten',S[10],S[11],'n_ten.html',dict(im=['XHq0','XPq5','XZq3','XMq3','XRq3','XKq6','XEq1','XTq2','XDq5','XGq1'],t2=a(40.95)-S[10],st=.17),fx=[[.1,'0fae',.13],[a(40.95)-S[10]+.2,'82832',.1]])]+tail()
if K=='B':
    a=lambda x:at(x,B);h=lambda x:at(x,H);f0=a(31.5);rl=lambda x:round(a(x)-f0,3)
    V=[seg('av1',0,h(1.26),av=(H,.30,1.0)),seg('pay',h(1.26),h(2.9),'n_inc.html',dict(im='inc_dark',w=1800,h=INH,box=[336,966,640,96],dur=1.6),fx=[[.05,'a4855',.12,.9],[.92,'4558',.2]]),tm('t15',h(2.9),S[1],'XZ',.55,58,ZM,99),
       seg('av2',S[1],S[2],av=(B,4.45,1.0)),seg('av3',S[2],S[3],av=(B,7.10,1.18)),seg('save',S[3],S[4],'n_ig.html',dict(fr='SB',n=90,prev='XEq5',sw=.12,t=.98,cap='YouTube без съёмки ...'),fx=[[.12,'a4855',.11,.9],[.98,'cf8c',.3]]),
       seg('yt',S[4],S[5],'n_yt_B.html',None,VW,fx=[[.28,'a4855',.11,.9],[1.3,'4558',.18],[2.5,'cf8c',.3]]),seg('plate',S[5],S[6],clip=PLAT),
       seg('gpt',S[6],S[7],'n_gpt.html',dict(Q='Напиши сценарий для минутного ролика: как выжить в зомби-апокалипсисе',hd='Сценарий · «Зомби-апокалипсис»',L=ZM),[[0,0],[.6,.46],[2.3,2.06],[2.6,2.42],[3.9,4.3],[4.3,4.66],[4.75,5.28],[5.09,5.6]],fx=[[.46,'cf8c',.22],['keys',.62,2.06],[2.42,'cf8c',.28]]),
       seg('fvi',S[7],f0,'x_fvi.html',dict(imgs=FI,cap=['Любые','ролики','<em>пачками</em>','']),[[0,.15],[.9,1.35],[1.7,2.2],[a(30.15)-S[7],3.08],[a(30.53)-S[7],3.44],[a(30.85)-S[7],3.62],[f0-S[7],4.7]],fx=FVI),
       seg('fv',f0,rdy,'x_fv3.html',dict(fv(ZM,58,'XZ',0,dict(paste=rl(31.85),sc=[],sf=[rl(32.2),.85],sty=rl(33.3),cr=rl(33.95),t15=rl(34.95),rd=rl(35.0),fl=rdy-f0-.3,fd=.28)),pb=rdy-f0-.32),fx=[[rl(31.85),'cf8c',.3],[rl(33.3),'cf8c',.28],[rl(33.95),'cf8c',.32]]),
       seg('ready',rdy,aft,ready=1),seg('up',aft,wt('Программа вышла')-.04,'n_up.html',dict(fr='XZ',drop=.5,g=dict(t=a(38.1)-aft,d=1.25)),fx=[[.5,'cf8c',.26],[1.12,'4558',.24],[a(38.15)-aft,'a4855',.12]])]+tail()
if K=='C':
    PO=[s[0] for s in subs if s[2]=='Вот такие выплаты'][-1]-.06
    a=lambda x:at(x,B);h=lambda x:at(x,H);f0=S[5];rl=lambda x:round(a(x)-f0,3)
    V=[seg('av1',0,h(.98),av=(H,.30,1.0)),seg('pay',h(.98),h(2.56),'n_inc.html',dict(im='inc_dark',w=1800,h=1962,box=[336,966,640,96],dur=1.55),fx=[[.05,'a4855',.12,.9],[.92,'4558',.2]]),
       seg('three',h(2.56),S[1],'n_three.html',dict(c=[dict(ic='doc',l='Сценарий'),dict(ic='brush',l='Стиль'),dict(ic='play',l='Ролик')],t=[.0,.3,.6],shake=1.15),fx=[[.1,'0fae',.16],[.4,'0fae',.16,.95],[.7,'0fae',.16,1.05]]),
       seg('save',S[1],S[2],'n_ig.html',dict(fr='SC',n=60,prev='XEq5',sw=.05,t=.72,cap='Три шага ...'),fx=[[.05,'a4855',.11,.9],[.72,'cf8c',.3]]),seg('plate',S[2],S[3],clip=PLAT),
       seg('fvi',S[3],S[4],'x_fvi.html',dict(imgs=FI,cap=['Машина','по','производству','контента']),[[0,.1],[1.05,1.4],[1.9,2.3],[a(13.95)-S[3],3.08],[a(14.32)-S[3],3.44],[a(14.5)-S[3],3.6],[a(15.55)-S[3],4.12],[S[4]-S[3],4.7]],fx=FVI),
       seg('av2',S[4],S[5],av=(B,16.38,1.1)),
       seg('fv',S[5],rdy,'x_fv3.html',dict(fv(MR,1,'XM',0,dict(paste=rl(19.2),sc=[],sf=[rl(23.75),.7],sty=rl(24.75),cr=rl(27.85),t15=rl(29.65),rd=rl(29.75),fl=rdy-f0-.3,fd=.28)),pb=rdy-f0-.32,zy=-20,nz=[rl(19.7),rl(23.3)],notes=[[rl(20.95),'Из ChatGPT',110],[rl(22.05),'Или свой текст',540]],steps=[[.02,'Вставь сценарий'],[rl(23.35),'Выбери стиль'],[rl(26.5),'Создай ролик']],stEnd=[rl(28.9)]),fx=[[.1,'0fae',.16],[rl(19.2),'cf8c',.3],[rl(23.4),'0fae',.16,.95],[rl(21.05),'0fae',.13],[rl(22.15),'0fae',.13,.95],[rl(24.75),'cf8c',.28],[rl(26.55),'0fae',.16,1.05],[rl(27.85),'cf8c',.32]]),
       seg('ready',rdy,aft,ready=1),
       seg('icons',aft,S[-1],'n_icons.html',dict(items=[dict(k='pic',l='Картинка',t=.02),dict(k='mic',l='Озвучка',t=a(31.55)-aft),dict(k='sub',l='Субтитры',t=a(32.36)-aft),dict(k='cut',l='Монтаж',t=a(32.95)-aft)],ck=a(33.42)-aft,lh=.28),fx=[[a(x)-aft+.08,'0fae',.14,p] for x,p in((30.74,1),(31.55,.95),(32.36,1.05),(32.95,.9))]+[[a(33.45)-aft,'4558',.2]]),
       seg('up',S[-1],PO,'n_up.html',dict(fr='XM',drop=.42),fx=[[.42,'cf8c',.26],[1.05,'4558',.24]]),
       # второй раз тот же скрин: другой план, наезд на график
       seg('pay2',PO,wt('Программа вышла')-.04,'n_inc.html',dict(im='inc_dark',w=1800,h=INH,box=[560,1290,1130,480],dur=.8,s=1.45),fx=[[.05,'a4855',.12,.9]])]+tail()
if K=='44':
    a=lambda x:at(x,N);f0=a(37.9);rl=lambda x:round(a(x)-f0,3)
    ID=['1. Почему инопланетяне до сих пор не прилетели','2. Космический мусор: ловушка вокруг Земли','3. Что будет, если Солнце погаснет на сутки','4. Один день на Марсе: что случится с телом','5. Что скрывает обратная сторона Луны'];ga,gb,gc=a(21.95),a(27.62),a(31.08)
    LAY=dict(items=[dict(k='mic',l='Озвучка',t=.18),dict(k='sub',l='Субтитры',t=a(36.02)-a(35.12)),dict(k='drop',l='Водяной знак',t=a(36.88)-a(35.12),off=1,fs=38)],lh=.35)
    V=[seg('strip',0,S[1],'n_strip2.html',dict(t=[[.25,2.0],[2.6,4.55],[5.0,6.85],7.42,8.0],coin=9.05),fx=[[.3,'59de',.2],[2.0,'44078',.26,1.2,.35],[4.55,'44078',.26,1.25,.35],[6.85,'44078',.26,1.15,.35],[8.0,'4558',.24],[9.1,'d813',.12]]),
       seg('yt',S[1],a(16.02),'n_yt_44.html',None,VW,fx=[[.28,'a4855',.11,.9],[1.3,'4558',.18],[2.5,'cf8c',.3]]),seg('plate',a(16.02),a(18.8),clip=PLAT),
       seg('av2',a(18.8),ga,av=(N,18.8,1.08)),
       seg('gpt',ga,gb,'n_gpt.html',dict(link=dict(q='Придумай 5 идей для роликов в стиле этого канала:',url='youtube.com/@kosmoblack',ava='gvava',name='Глубина Вселенной',sub='6,54 тыс. подписчиков'),hd='Идеи для роликов',L=ID,pick=4.9,sel=1),[[0,0],[.95,.5],[3.0,2.06],[3.3,2.42],[4.3,4.3],[5.1,4.9],[5.67,5.35]],fx=[[.46,'cf8c',.22],['keys',.62,2.06],[2.42,'cf8c',.28],[4.9,'cf8c',.28]]),
       seg('gpt2',gb,gc,'n_gpt.html',dict(Q='Напиши сценарий для минутного ролика по второй идее',hd='Сценарий · «Космический мусор»',L=KS,prev=ID,sel=1),[[0,.4],[1.0,2.06],[1.2,2.42],[2.5,4.3],[2.72,4.66],[3.15,5.28],[3.46,5.6]],fx=[['keys',.62,2.06],[2.42,'cf8c',.28]]),
       seg('fvi',gc,a(35.12),'x_fvi.html',dict(imgs=FI,cap=['Ролик','получается','сразу']),[[0,.1],[.75,1.3],[1.6,2.25],[a(34.0)-gc,3.08],[a(34.35)-gc,3.44],[a(34.76)-gc,3.6],[a(35.12)-gc,4.2]],fx=FVI),
       seg('icons',a(35.12),f0,'n_icons.html',LAY,fx=[[.26,'0fae',.14],[a(36.1)-a(35.12),'0fae',.14,.95],[a(37.2)-a(35.12),'ee5e',.22]]),
       seg('fv',f0,rdy,'x_fv3.html',dict(fv(KS,1,'XK',0,dict(paste=rl(38.45),sc=[[rl(38.95),700,.5]],fmt=rl(39.75),sf=[rl(39.9),.4],sty=rl(40.38),cr=rl(41.45),t15=rl(43.3),rd=rl(43.6),fl=rdy-f0-.3,fd=.28)),pb=rdy-f0-.32),fx=[[rl(38.45),'cf8c',.3],[rl(39.75),'cf8c',.26],[rl(41.45),'cf8c',.32]]),
       seg('ready',rdy,aft,ready=1),seg('week',aft,a(46.86),'n_week2.html',None,fx=[[.1,'0fae',.13],[.42,'0fae',.13,.94],[.95,'4558',.18]]),seg('pay',a(46.86),wt('Программа вышла')-.04,'n_inc.html',dict(im='inc_dark',w=1800,h=1962,box=[336,966,640,96],dur=1.5),fx=[[.05,'a4855',.12,.9],[.92,'4558',.2]])]+tail()
if K=='45':
    from PIL import Image as _I
    _w,_h=_I.open('a/OLD001.jpg').size if Path('a/OLD001.jpg').exists() else (16,9);_k=min(960/_w,1000/_h);OLDW,OLDH=round(_w*_k),round(_h*_k)
    a=lambda x:at(x,N);f0=a(25.68);rl=lambda x:round(a(x)-f0,3);g0=S[3];w0=a(1.0)
    V=[seg('av1',0,w0,av=(N,.30,1.0)),seg('was',w0,a(4.42),'n_old.html',dict(fr='OLD',n=105,w=OLDW,h=OLDH,lb='ИИ-видео, май 2023',t2=round(a(3.1)-w0,2)),fx=[[.1,'a4855',.12,.9]]),
       seg('now',a(4.42),S[1],'d_flip3.html',None,[[0,.05],[.9,.95],[1.75,1.9],[2.4,2.5]],fx=[[.1,'0fae',.16],[1.2,'4558',.2]]),
       seg('av2',S[1],S[2],av=(N,7.42,1.12)),seg('plate',S[2],S[3],clip=PLAT),
       seg('gpt',g0,a(19.72),'n_gpt.html',dict(Q='Напиши сценарий для минутного ролика: как лечились в древности',hd='Сценарий · «Ты заболел 5000 лет назад»',L=MD),[[0,0],[1.05,.5],[3.95,2.06],[4.25,2.42],[5.5,4.3],[6.36,5.0]],fx=[[.46,'cf8c',.22],['keys',.62,2.06],[2.42,'cf8c',.28]]),
       seg('fvi',a(19.72),a(22.72),'x_fvi.html',dict(imgs=FI,cap=['Ролик','из&nbsp;одного','текста']),[[0,.1],[.7,1.0],[1.5,1.9],[2.05,3.0],[2.4,3.6],[3.0,4.2]],fx=FVI[:1]),
       seg('no3',a(22.72),f0,'n_icons.html',dict(items=[dict(k='pen',l='Рисовать',t=.05,off=1),dict(k='mic',l='Озвучивать',t=a(23.88)-a(22.72),off=1),dict(k='cut',l='Монтировать',t=a(24.75)-a(22.72),off=1,fs=42)]),fx=[[.33,'ee5e',.22],[a(24.15)-a(22.72),'ee5e',.22,.94],[a(25.02)-a(22.72),'ee5e',.22,.88]]),
       seg('fv',f0,rdy,'x_fv3.html',dict(fv(MD,1,'XD',0,dict(paste=rl(26.2),sc=[[rl(26.55),700,.45]],fmt=rl(27.28),sf=[rl(27.4),.35],sty=rl(27.85),cr=rl(28.35),t15=rl(29.25),rd=rl(29.35),fl=rdy-f0-.3,fd=.28)),pb=rdy-f0-.32),fx=[[rl(26.2),'cf8c',.3],[rl(27.28),'cf8c',.26],[rl(28.35),'cf8c',.32]]),
       seg('ready',rdy,aft,ready=1),seg('up',aft,wt('Программа вышла')-.04,'n_up.html',dict(fr='XD',drop=.5),fx=[[.5,'cf8c',.26],[1.12,'4558',.24]])]+tail()
for u,v in zip(V,V[1:]):
    if abs(u['t1']-v['t0'])<.06: u['t1']=v['t0']
    assert u['t1']==v['t0'],(u['n'],u['t1'],v['n'],v['t0'])
assert V[0]['t0']==0 and V[-1]['t1']==DUR
W=SC/f'n_{K}';W.mkdir(exist_ok=True)
def env(v):
    e=dict(os.environ);e['PARAMS']=J(v['P']);e['WARP']=J(v['W']);e['SUBS']=J([[a-v['t0'],b-v['t0'],x] for a,b,x in subs if b>v['t0']+.03 and a<v['t1']-.03] or [[-2,-1,'']]);return e
fr=lambda v:(round(v['t0']*30),round(v['t1']*30))
def loc(v,t):
    """время сцены -> время рилса"""
    w=v['W']
    if not w: return v['t0']+t
    for (x,y),(u,q) in zip(w,w[1:]):
        if y<=t<=q: return v['t0']+x+(t-y)*(u-x)/(q-y)
    return v['t0']+(0 if t<w[0][1] else w[-1][0])
if MODE=='plan':
    print('голос',VO,'ролик',DUR)
    for v in V: print(v['n'],v['t0'],v['t1'],round(v['t1']-v['t0'],2))
    for s in subs: print(s)
if MODE=='stills':
    ps=[];n=int(os.environ.get('N','6'))
    for v in V:
        if not v['sc'] or (ONLY and v['n'] not in ONLY): continue
        d=v['t1']-v['t0'];o=W/f"st_{v['n']}_{int(time.time())}";o.mkdir()
        ts=','.join(f'{d*(i+.6)/n:.2f}' for i in range(n));ps.append((o,n,subprocess.Popen(['node','rr.js',v['sc'],str(o),'0','0','0',ts],env=env(v))))
        if len(ps)%4==0: [p.wait() for *_,p in ps]
    L=[]
    for o,n,p in ps:
        p.wait();q=f'{o}.jpg';L+=['-i',q];subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-pattern_type','glob','-i',f'{o}/*.jpg','-vf',f'scale=216:-1,tile={n}x1','-frames:v','1',q])
    m=len(L)//2
    if m>1: subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*L,'-filter_complex',f'vstack={m}',W/'stills.jpg'])
    else: subprocess.run(['cp',L[1],W/'stills.jpg'])
    print(W/'stills.jpg',m)
if MODE=='render':
    for v in V:
        if not v['sc'] or (ONLY and v['n'] not in ONLY): continue
        a,b=fr(v);n=b-a;o=W/f"r_{v['n']}";o.mkdir(exist_ok=True);h=n//4+1
        ps=[subprocess.Popen(['node','rr.js',v['sc'],str(o),str(k*h),str(min(n,(k+1)*h)),'6'],env=env(v)) for k in range(4) if k*h<n];[p.wait() for p in ps]
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-framerate','180','-i',f'{o}/%06d.jpg','-vf',r"tmix=frames=6,select='eq(mod(n\,6)\,5)',setpts=N/30/TB,format=yuv420p",'-r','30','-frames:v',str(n),'-c:v','libx264','-crf','14','-preset','fast',W/f"v_{v['n']}.mp4"],check=True)
        print(v['n'],n,flush=True)
def run(*c): subprocess.run([str(x) for x in c],check=True)
FFQ=['ffmpeg','-nostdin','-v','error','-y']
X264=['-r','30','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-video_track_timescale','15360']
if MODE=='build':
    OUT=R/f"монтаж_2026-12-25/рилс{K}";OUT.mkdir(parents=True,exist_ok=True);NAME=os.environ['OUT_NAME'];dst=OUT/f'{NAME}.mp4';assert not dst.exists(),'такой файл уже есть'
    items=[(v['n'],max(a,v['t0'])-v['t0'],min(b,v['t1'])-v['t0'],x) for v in V if not v['sc'] for a,b,x in subs if b>v['t0']+.03 and a<v['t1']-.03]
    (W/'pngs.json').write_text(J([x for *_,x in items]));js=f'_p{K}.js'
    Path(js).write_text('''const {chromium}=require('playwright'),fs=require('fs');(async()=>{const L=JSON.parse(fs.readFileSync(process.argv[2])),b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});await p.addInitScript('window.PARAMS='+process.argv[4]);const h=process.argv[5];fs.writeFileSync(h,'<meta charset=utf-8><script src="gsap.min.js"></script><script src="base.js"></script><script src="lib2.js"></script><style>html,body,#st{background:transparent!important}</style><div id=st></div><script>start([],()=>{});document.querySelectorAll("#st>div:not(#sub)").forEach(e=>e.remove())</script>');await p.goto('file://'+process.cwd()+'/'+h);await p.evaluate(()=>window.ready);await p.evaluate(()=>document.fonts.load('10px ORA','Аа1').catch(()=>0));
for(let i=0;i<L.length;i++){await p.evaluate(async t=>{window.SUBS=[[0,9,t]];window.ST=undefined;seek(1);await document.fonts.ready},L[i]);await p.screenshot({path:process.argv[3]+'/s'+i+'.png',omitBackground:true})}await b.close();fs.unlinkSync(h)})()''')
    run('node',js,W/'pngs.json',W,J(dict(_sub=SUBCSS)),f'_p{K}.html');os.remove(js)
    ps=[]
    for v in V:
        n=fr(v)[1]-fr(v)[0];o=W/f"v_{v['n']}.mp4"
        if v['sc']: continue
        its=[(i,a,b) for i,(m,a,b,x) in enumerate(items) if m==v['n']]
        if v.get('av'):
            f,ss,z=v['av'];inp=['-ss',ss,'-i',A/f'{f}.mp4'];vf=f"fps=30,scale={int(1080*z/2)*2}:-2:flags=lanczos,crop=1080:1920:(iw-1080)/2:(ih-1920)*0.3"
        elif v.get('clip'):
            f,ss,z=v['clip'];inp=['-ss',ss,'-i',f];vf=f"fps=30,scale={int(1080*z/2)*2}:-2:flags=lanczos,crop=1080:1920:iw-1080:(ih-1920)*0.35,unsharp=5:5:0.5"
        elif v.get('ready'): inp=['-ss',RV[0],'-i',os.environ.get('READY') or RDY];vf="fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920"
        else: inp=['-i',I/'общие/СТА_ПОД_РИЛСЫ.mp4'];d=v['t1']-v['t0'];vf=f"select='lt(t,2.21)+between(t,2.74,2.82)',setpts=N/FRAME_RATE/TB,setpts=PTS*{max(1,d/3.3):.4f},fps=30,scale=1080:-2:flags=lanczos,pad=1080:1920:0:(oh-ih)*0.45:color=0x0b0f14"
        fc=f'[0:v]{vf},setsar=1[b0]';pre='b0'
        for k,(i,a,b) in enumerate(its): inp+=['-i',W/f's{i}.png'];fc+=f";[{pre}][{k+1}:v]overlay=enable='between(t,{a:.3f},{b-.001:.3f})'[b{k+1}]";pre=f'b{k+1}'
        ps.append(subprocess.Popen([str(x) for x in FFQ+inp+['-filter_complex',fc+f';[{pre}]tpad=stop_mode=clone:stop_duration=3[o]','-map','[o]','-an','-frames:v',n]+X264+[o]]))
    assert all(p.wait()==0 for p in ps)
    (W/'l.txt').write_text(''.join(f"file 'v_{v['n']}.mp4'\n" for v in V));run(*FFQ,'-f','concat','-safe','0','-i',W/'l.txt',*X264,W/'video.mp4')
    inp=[];fc='';n=0
    for f,a,b in E:
        if f and f!='sil': inp+=['-ss',a,'-t',b-a,'-i',A/f'{f}.mp4'];fc+=f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.012,afade=t=out:st={b-a-.02:.3f}:d=0.02,apad,atrim=0:{b-a:.4f},asetpts=PTS-STARTPTS[a{n}];'
        elif f=='sil': inp+=['-f','lavfi','-t',b-a,'-i','anullsrc=r=48000:cl=stereo'];fc+=f'[{n}:a]atrim=0:{b-a:.4f},asetpts=PTS-STARTPTS[a{n}];'
        else: inp+=['-ss',RV[0],'-t',RV[2],'-i',os.environ.get('READY') or RDY];fc+=f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I={os.environ.get('RV_I','-17')}:TP=-3,aresample=48000,afade=t=in:d=0.02,afade=t=out:st={RV[2]-.08:.3f}:d=0.08,apad,atrim=0:{b-a:.4f},asetpts=PTS-STARTPTS[a{n}];"
        n+=1
    fc+=''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,apad=pad_dur=4,loudnorm=I=-16:TP=-3,atrim=0:{DUR}[o]'
    run(*FFQ,*inp,'-filter_complex',fc,'-map','[o]','-ar','48000',W/'voice.wav')
    fx=[]
    for v in V:
        for x in v.get('fx',[]): fx.append(['keys',loc(v,x[1]),loc(v,x[2])] if x[0]=='keys' else [loc(v,x[0]),*x[1:]])
    run('python3','sfx_n.py',DUR,W/'sfx.wav',J(fx))
    mi=[];mx='[1:a][2:a]amix=inputs=2:duration=longest:normalize=0'
    if MUS: mi=['-i',A/f'музыка_{MUS[0]}.wav'];mx=f'[3:a]atrim=0:{DUR},loudnorm=I={MUS[1]}:TP=-6,aresample=48000,afade=t=out:st={DUR-1.2}:d=1.2[m];[1:a][2:a][m]amix=inputs=3:duration=first:normalize=0'
    run(*FFQ,'-i',W/'video.mp4','-i',W/'voice.wav','-i',W/'sfx.wav',*mi,'-filter_complex',f'{mx},apad=pad_dur=4,loudnorm=I=-14:TP=-2,atrim=0:{DUR}[a]','-map','0:v','-map','[a]','-c:v','libx264','-b:v','6M','-maxrate','8M','-bufsize','12M','-preset','medium','-c:a','aac','-b:a','192k','-ar','48000','-t',DUR,'-movflags','+faststart',dst);print(dst)
