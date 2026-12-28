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
def hipArm(q):
    x=lambda v:300+q*v
    a=blob([(x(143),292,51,x(180),350,43),(x(180),350,43,x(205),404,30),(x(205),404,30,x(186),434,33),(x(186),434,33,x(136),474,20),(x(136),474,20,x(112),494,25),(x(112),494,25,x(108),504,25)],16)
    a+=line(f'M{x(172)} 398 Q{x(180)} 410 {x(192)} 412',5,.5)+line(f'M{x(112)} 318 Q{x(124)} 348 {x(146)} 362',5,.45)
    F=[seg(x(104),480+i*15,x(62+[4,0,3,12][i]),490+i*15.5,9.2,-q*3) for i in range(4)]
    return a+fingers(F[::-1])
def waveArm():
    a=blob([(157,292,51,112,350,42),(112,350,42,66,402,30),(66,402,30,54,356,33),(54,356,33,50,270,20),(50,270,20,50,228,29),(40,222,24,64,224,25)],16)+line('M98 392 Q88 396 86 408',5,.5)+line('M188 318 Q176 348 154 362',5,.45)
    F=[seg(27,212,9,160,9.8,-2),seg(42,204,34,142,10.3,-1),seg(59,204,63,140,10.3,1),seg(75,211,90,156,9.9,2)]
    return fingers(F)+fingers([seg(68,244,108,206,11.5,5)])+a+line('M32 228 Q50 216 70 226',4,.4)+line('M70 212 Q58 234 64 256',4,.4)
def downArm():
    a=blob([(443,292,51,466,350,43),(466,350,43,482,410,30),(482,410,30,492,440,34),(492,440,34,496,514,20),(496,514,20,497,546,26)],16)+line('M462 408 Q472 416 486 412',5,.5)+line('M412 318 Q424 348 440 360',5,.45)
    F=[seg(515,562,511,606,9,2),seg(504,566,499,618,9.6,2),seg(491,566,485,618,9.6,2),seg(479,560,472,606,9.2,2)]
    return fingers(F)+a+fingers([seg(476,538,456,580,10.5,4)])
def man(arms,x):
    s='<ellipse cx="300" cy="792" rx="165" ry="13" fill="#000" opacity=".10"/>'
    for q in(-1,1):
        X_=lambda v:300+q*v
        s+=blob([(X_(48),540,42,X_(57),632,37),(X_(57),632,37,X_(58),655,33),(X_(58),655,33,X_(63),692,37),(X_(63),692,37,X_(62),752,20)],14)
        s+=line(f'M{X_(38)} 668 Q{X_(56)} 678 {X_(74)} 668',5,.5)
        s+=blob([(X_(58),752,25,X_(60),762,25),(X_(60),764,24,X_(98),770,17)],12,'clayM','#f1eadc')
        a,b=sorted((X_(30),X_(120)));s+=f'<rect x="{a}" y="779" width="{b-a}" height="14" rx="7" fill="{O}"/>'
        s+=line(f'M{X_(70)} 750 L{X_(84)} 757 M{X_(64)} 758 L{X_(78)} 765',4,.5,INK)
    s+=blob([(300,205,38,300,252,42),(300,232,28,196,268,30),(300,232,28,404,268,30),(236,322,80,364,322,80),(300,340,108,300,470,82),(264,506,36,336,506,36)],30)
    s+=line('M300 266 V280 M288 262 Q262 268 226 264 M312 262 Q338 268 374 264',5,.4)
    s+=line('M196 338 Q214 374 252 372 Q286 370 298 344 M404 338 Q386 374 348 372 Q314 370 302 344',6)
    s+=line('M300 300 V336 M300 384 V468',5,.45)+line('M268 412 Q284 418 296 412 M332 412 Q316 418 304 412 M268 444 Q284 450 296 444 M332 444 Q316 450 304 444',5,.5)
    s+=line('M226 420 Q234 458 250 482 M374 420 Q366 458 350 482',5,.35)
    s+='<path d="M206 494 Q300 518 394 494 L410 640 Q360 660 312 642 L300 584 L288 642 Q240 660 190 640 Z" fill="#4d5a48" filter="url(#clay)"/><path d="M206 492 Q300 516 394 492 L396 514 Q300 538 204 514 Z" fill="#3b4637"/>'
    s+=line('M292 524 Q286 546 290 558 M306 524 Q314 542 308 554',4,1,'#efe7d9')
    s+=f'<path d="M262 236 Q272 306 300 332 Q328 306 338 236" stroke="{INK}" stroke-width="5" fill="none"/>'
    s+=f'<g filter="url(#clayM)"><circle cx="297" cy="348" r="18" fill="{O}"/><rect x="297" y="330" width="40" height="16" rx="5" fill="{O}"/></g><circle cx="297" cy="348" r="6" fill="{INK}"/>'
    for q in(-1,1):s+=blob([(300+q*65,138,13,300+q*63,154,10)],6,'clayM')+line(f'M{300+q*68} 134 Q{300+q*60} 142 {300+q*66} 152',4,.6)
    s+=blob([(300,118,60,300,150,57),(300,176,44,300,184,38)],24)
    s+=''.join(f'<ellipse cx="{300+q*24}" cy="142" rx="7" ry="8.5" fill="{INK}"/><circle cx="{302+q*24}" cy="139" r="2.4" fill="#fff"/>'+line(f'M{300+q*11} 122 Q{300+q*26} 111 {300+q*43} 122',10,1,INK) for q in(-1,1))
    s+=blob([(300,146,8,300,160,13),(291,163,8,309,163,8)],8,'clayM')
    s+=f'<path d="M300 172 C286 164 266 170 254 184 C246 193 236 192 234 180 C226 200 240 212 258 208 C276 206 292 200 300 190 C308 200 324 206 342 208 C360 212 374 200 366 180 C364 192 354 193 346 184 C334 170 314 164 300 172 Z" fill="{INK}" filter="url(#clayS)"/>'+line('M288 209 Q300 215 312 209',4,.8)
    return f'<g transform="translate({x} 20)">{s}{arms}</g>'
def flt(i,b,sc):return f'<filter id="{i}" filterUnits="userSpaceOnUse" x="-20" y="0" width="660" height="840" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="{b}" result="b"/><feDiffuseLighting in="b" surfaceScale="{sc}" diffuseConstant="1.18" lighting-color="#fff" result="l"><feDistantLight azimuth="235" elevation="56"/></feDiffuseLighting><feComposite in="SourceGraphic" in2="l" operator="arithmetic" k1=".85" k2=".2" k3="0" k4="0" result="m"/><feComposite in="m" in2="SourceAlpha" operator="in"/></filter>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="860" viewBox="0 0 1280 860"><defs>{flt("clay",12,11)}{flt("clayM",6,6)}{flt("clayS",3.2,3.4)}</defs><rect width="1280" height="860" fill="#ece2d0"/>{man(hipArm(-1)+hipArm(1),20)}{man(waveArm()+downArm(),650)}</svg>'
open('h.html','w').write('<meta charset=utf8><style>body{margin:0}</style>'+svg)
