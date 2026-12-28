import numpy as np
from skimage.measure import find_contours
INK='#23211e';S='#d3ab83';DK='#a0764f';O='#d9653b'
X,Y=np.meshgrid(np.arange(-20,640,1.),np.arange(20,840,1.))
def path(cones,k):
    d=np.full(X.shape,999.)
    for a in cones:
        x1,y1,r1,x2,y2,r2=a if len(a)==6 else (*a,a[0]+.01,*a[1:])
        dx,dy=x2-x1,y2-y1;t=np.clip(((X-x1)*dx+(Y-y1)*dy)/(dx*dx+dy*dy+1e-9),0,1)
        e=np.hypot(X-x1-t*dx,Y-y1-t*dy)-(r1+(r2-r1)*t)
        if k:h=np.maximum(k-abs(d-e),0)/k;d=np.minimum(d,e)-h*h*k/4
        else:d=np.minimum(d,e)
    out=''
    for c in find_contours(d,0):
        c=c[::3];out+='M'+'L'.join(f'{p[1]-20:.1f} {p[0]+20:.1f}' for p in c)+'Z'
    return out
def blob(c,k=14,f='clay',col=S):return f'<path d="{path(c,k)}" fill="{col}" filter="url(#{f})"/>'
def line(d,w=5,o=.6,c=DK):return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>'
def fingers(L):return ''.join(blob(c,1,'clayS') for c in L)
def seg(x1,y1,x2,y2,r,bend=0):
    mx,my=(x1+x2)/2,(y1+y2)/2;nx,ny=-(y2-y1),x2-x1;l=np.hypot(nx,ny);mx+=nx/l*bend;my+=ny/l*bend
    return [(x1,y1,r,mx,my,r*.97),(mx,my,r*.97,x2,y2,r*.84)]
def soft(b,o):return f'<g opacity="{o}">{b}</g>'
def mus(*c):return soft(blob(list(c),12,'clayM'),.5)
def hipArm(q):
    x=lambda v:300+q*v
    a=blob([(x(130),292,46,x(162),350,39),(x(162),350,39,x(188),404,28),(x(188),404,28,x(172),428,31),(x(172),428,31,x(124),472,19),(x(124),472,19,x(102),490,27),(x(102),490,24,x(98),500,27)],12)
    a+=mus((x(157),356,21,x(167),374,18))+mus((x(131),293,33,x(142),312,27))+line(f'M{x(160)} 398 Q{x(168)} 408 {x(178)} 409',4,.55)+line(f'M{x(172)} 420 Q{x(158)} 440 {x(138)} 456',4,.35)
    F=[seg(x(93),470+i*15,x(55+[4,0,3,11][i]),478+i*15.4,9.4,-q*3) for i in range(4)]
    return a+fingers(F[::-1])
def waveArm():
    a=blob([(170,292,46,128,350,39),(128,350,39,84,398,28),(84,398,28,73,360,31),(73,360,31,68,284,19),(68,284,19,68,240,27),(60,234,24,80,236,25)],12)+mus((134,354,21,117,372,18))+mus((169,293,33,158,312,27))+line('M108 388 Q99 391 97 401',4,.55)+line('M78 374 Q76 340 72 312',4,.35)
    F=[seg(49,234,34,190,10.1,-2),seg(62,227,55,174,10.5,-1),seg(76,227,79,172,10.5,1),seg(89,233,102,186,10.2,2)]
    return fingers(F)+fingers([seg(83,260,117,227,11.5,5)])+a+line('M53 240 Q68 230 85 238',4,.4)+line('M85 227 Q75 246 80 264',4,.4)
def downArm():
    a=blob([(430,292,46,450,350,39),(450,350,39,464,408,28),(464,408,28,472,436,31),(472,436,31,475,508,19),(475,508,19,476,538,28)],12)+mus((446,356,21,453,376,18))+mus((431,293,33,439,312,27))+line('M448 406 Q456 413 468 410',4,.55)+line('M466 428 Q472 456 470 486',4,.35)
    F=[seg(491,551,488,590,9.4,2),seg(482,555,478,601,10.0,2),seg(471,555,466,601,10.0,2),seg(461,550,455,590,9.6,2)]
    return fingers(F)+a+fingers([seg(459,530,441,567,10.8,4)])
def man(arms,x):
    s='<ellipse cx="300" cy="792" rx="165" ry="13" fill="#000" opacity=".10"/>'
    for q in(-1,1):
        X_=lambda v:300+q*v
        s+=blob([(X_(44),560,34,X_(52),634,31),(X_(52),634,31,X_(54),656,25),(X_(54),656,25,X_(58),694,30),(X_(58),694,30,X_(60),752,14)],12)
        s+=line(f'M{X_(57)} 684 Q{X_(52)} 706 {X_(57)} 728',4,.45)+line(f'M{X_(38)} 664 Q{X_(53)} 673 {X_(68)} 664',4,.55)
        s+=blob([(X_(58),752,25,X_(60),762,25),(X_(60),764,24,X_(98),770,17)],12,'clayM','#f1eadc')
        a,b=sorted((X_(30),X_(120)));s+=f'<rect x="{a}" y="779" width="{b-a}" height="14" rx="7" fill="{O}"/>'
        s+=line(f'M{X_(70)} 750 L{X_(84)} 757 M{X_(64)} 758 L{X_(78)} 765',4,.5,INK)
    s+=blob([(300,205,38,300,252,41),(300,232,24,206,268,26),(300,232,24,394,268,26),(240,322,75,360,322,75),(248,350,63,268,440,56),(352,350,63,332,440,56),(300,440,73,300,490,73),(280,500,30,320,500,30)],24)
    s+=line('M290 262 Q264 268 232 264 M310 262 Q336 268 368 264',5,.45)
    for q in(1,-1):s+=soft(blob([(300+q*33,326,29,300+q*62,324,34),(300+q*62,324,34,300+q*86,304,22)],14,'clayM'),.7)
    for y,w,h in((396,23,16),(425,22,16),(454,20,16)):
        for q in(1,-1):s+=soft(blob([(300+q*h,y,14,300+q*(w+5),y-1,13)],4,'clayS'),.55)
    s+=line('M300 296 V318',4,.5)+line('M232 398 Q240 436 254 470 M368 398 Q360 436 346 470',5,.42)
    s+='<path d="M219 492 Q300 512 381 492 L394 630 Q352 647 310 632 L300 580 L290 632 Q248 647 206 630 Z" fill="#4d5a48" filter="url(#clay)"/><path d="M219 490 Q300 510 381 490 L383 511 Q300 531 217 511 Z" fill="#3b4637"/>'
    s+=line('M292 524 Q286 546 290 558 M306 524 Q314 542 308 554',4,1,'#efe7d9')
    s+=f'<path d="M265 236 Q273 306 300 332 Q327 306 335 236" stroke="{INK}" stroke-width="5" fill="none"/>'
    s+=f'<g filter="url(#clayM)"><circle cx="297" cy="348" r="18" fill="{O}"/><rect x="297" y="330" width="40" height="16" rx="5" fill="{O}"/></g><circle cx="297" cy="348" r="6" fill="{INK}"/>'
    for q in(-1,1):s+=blob([(300+q*65,138,13,300+q*63,154,10)],6,'clayM')+line(f'M{300+q*68} 134 Q{300+q*60} 142 {300+q*66} 152',4,.6)
    s+=blob([(300,118,60,300,150,57),(300,176,44,300,184,38)],24)
    s+=''.join(f'<ellipse cx="{300+q*24}" cy="142" rx="7" ry="8.5" fill="{INK}"/><circle cx="{302+q*24}" cy="139" r="2.4" fill="#fff"/>'+line(f'M{300+q*11} 122 Q{300+q*26} 111 {300+q*43} 122',10,1,INK) for q in(-1,1))
    s+=blob([(300,146,8,300,160,13),(291,163,8,309,163,8)],8,'clayM')
    s+=f'<path d="M300 172 C286 164 266 170 254 184 C246 193 236 192 234 180 C226 200 240 212 258 208 C276 206 292 200 300 190 C308 200 324 206 342 208 C360 212 374 200 366 180 C364 192 354 193 346 184 C334 170 314 164 300 172 Z" fill="{INK}" filter="url(#clayS)"/>'+line('M288 209 Q300 215 312 209',4,.8)
    return f'<g transform="translate({x} 20)">{s}{arms}</g>'
def flt(i,b,sc):return f'<filter id="{i}" filterUnits="userSpaceOnUse" x="-20" y="0" width="660" height="840" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="{b}" result="b"/><feDiffuseLighting in="b" surfaceScale="{sc}" diffuseConstant="1.18" lighting-color="#fff" result="l"><feDistantLight azimuth="235" elevation="56"/></feDiffuseLighting><feComposite in="SourceGraphic" in2="l" operator="arithmetic" k1=".85" k2=".2" k3="0" k4="0" result="m"/><feComposite in="m" in2="SourceAlpha" operator="in"/></filter>'
DEF=f'<defs>{flt("clay",9,9)}{flt("clayM",5,5.4)}{flt("clayS",3.2,3.4)}</defs>'
one=man(hipArm(-1)+hipArm(1),20)+man(waveArm()+downArm(),620)
W=lambda w,h,b:f'<meta charset=utf8><style>@font-face{{font-family:U;src:url(/home/user/Giolo-/assets/fonts/Unbounded_800ExtraBold.ttf)}}body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEF}<rect width="{w}" height="{h}" fill="#ece2d0"/>{b}</svg>'
open('a.html','w').write(W(1240,860,one))
g=lambda t,m:f'<g transform="{t}">{m}</g>'
open('b.html','w').write(W(1280,720,g('translate(800 130) scale(.68)',man(waveArm()+downArm(),0))+f'<text x="90" y="300" font-family="U" font-size="64" fill="{INK}">Отжимания</text><text x="90" y="375" font-family="U" font-size="34" fill="{O}">День 1 из 84</text>'))
