from тренер_2D import *
import math
ST=dict(grey=('#a3a5a6','#6b6e70',INK,'#3f4a55'),blue=('#8fa3b5','#5c7184',INK,'#efe6d6'),green=('#93a884','#5d7051',INK,'#e9dfcd'),dark=('#55585b','#26282a','#f4eee2','#c9b79a'),cream=('#f6f1e8','#a89b84',INK,'#5b6a74'))
def lp(a,b,m):return a+(b-a)*m
def face(x,y,m,ink,side=0,k=1,eff=0):
    s='';w=0 if side else 1
    for q in((1,) if side else(-1,1)):
        ex=x+(q*18 if w else 20)*k
        s+=f'<ellipse cx="{ex}" cy="{y-2}" rx="{5.5*k}" ry="{7.5*k}" fill="{ink}"/>'
        dy=lp(7,-6,m)*q if w else lp(5,-3,m)  # день 1: брови домиком, потом уверенные
        s+=line(f'M{ex-10*k} {y-20*k+dy*-.6} L{ex+10*k} {y-20*k+dy*.6}' if w else f'M{ex-9*k} {y-19*k-dy*.5} L{ex+10*k} {y-19*k+dy*.5}',5*k,1,ink)
    if side:s+=line(f'M{x+17*k} {y+21*k} H{x+31*k}',5*k,1,ink)
    else:s+=line(f'M{x-13} {y+24-lp(0,5,m)} Q{x} {y+lp(17,31,m)} {x+13} {y+24-lp(0,5,m)}',5,1,ink)
    return s
def student(m,style='green',fc=True):
    c,dk,ink,shc=ST[style];L=lambda a,b:lp(a,b,m);B=lambda cc,k=12,f='clayM':blob(cc,k,f,c)
    x=lambda q,v:300+q*v;sw=L(46,96);sy=L(312,300);s='<ellipse cx="300" cy="786" rx="%d" ry="11" fill="#000" opacity=".10"/>'%L(85,140)
    for q in(-1,1):
        h,k,a=L(18,36),L(24,45),L(26,48)
        s+=B([(x(q,h),520,L(15,32),x(q,k),622,L(11,25)),(x(q,k),622,L(11,25),x(q,k),645,L(10,21)),(x(q,k),645,L(10,21),x(q,a+2),682,L(11,27)),(x(q,a+2),682,L(11,27),x(q,a),748,L(8,14)),(x(q,a),752,L(10,15),x(q,a),768,L(11,15)),(x(q,a),768,L(11,15),x(q,a+L(26,32)),773,L(8,11))])
        s+=line(f'M{x(q,k-L(7,15))} 634 Q{x(q,k)} {L(639,645)} {x(q,k+L(7,15))} 634',4,L(.45,.55),dk)
    a=L(14,52);s+=B([(300,250,L(10,24),300,300,L(11,28)),(300,L(302,286),L(9,18),x(-1,sw-6),sy,L(10,24)),(300,L(302,286),L(9,18),x(1,sw-6),sy,L(10,24)),(300-a,332,L(30,52),300+a,332,L(30,52)),(300,345,L(28,58),300,475,L(25,50)),(300-L(8,20),488,L(24,34),300+L(8,20),488,L(24,34))],20,'clay')
    if m>.25:
        o=min(1,(m-.2)*1.3)
        for q in(-1,1):
            s+=soft(blob([(300+q*L(16,30),328,L(14,26),300+q*L(30,58),326,L(14,31))],12,'clayM',c),.65*o)
            for i in range(3):s+=soft(blob([(300+q*L(9,15),398+i*28,L(7,13),300+q*L(16,27),397+i*28,L(7,12))],4,'clayS',c),.6*o)
    elif m<.1:s+=''.join(line(f'M{300+q*9} {352+i*15} Q{300+q*22} {351+i*15} {300+q*31} {360+i*15}',4,.45,dk) for q in(-1,1) for i in range(3))
    wh,hh=L(37,64),L(60,96)
    s+=f'<path d="M{300-wh} 480 Q300 {L(492,498)} {300+wh} 480 L{300+hh} 596 Q{300+hh*.55} 610 308 598 L300 556 L292 598 Q{300-hh*.55} 610 {300-hh} 596 Z" fill="{shc}" filter="url(#clayM)"/>'
    for q in(-1,1):
        ex,wx=sw+L(18,34),sw+L(20,38);X=lambda v:x(q,v)
        s+=B([(X(sw),sy+4,L(12,38),X(sw+L(9,20)),352,L(11,33)),(X(sw+L(9,20)),352,L(11,33),X(ex),402,L(8.5,23)),(X(ex),402,L(8.5,23),X(ex+4),428,L(10,27)),(X(ex+4),428,L(10,27),X(wx),492,L(7.5,16)),(X(wx),492,L(7.5,16),X(wx),516,L(12,21))],8)
        if m>.25:s+=soft(blob([(X(sw+L(8,12)),346,L(7,20),X(sw+L(12,24)),370,L(6,16))],8,'clayM',c),.55*min(1,(m-.2)*1.4))
        s+=line(f'M{X(ex-L(5,13))} 405 Q{X(ex)} 411 {X(ex+L(5,11))} 407',4,.5,dk)
        r=L(4.4,7.6);g=L(5.6,10.5)
        for i,l in((3,25),(0,24),(1,31),(2,32)):s+=blob(seg(X(wx-1.5*g+i*g),520,X(wx-1.5*g+i*g-1),526+l+L(0,8),r,q*2),1,'clayS',c)
        s+=blob(seg(X(wx-L(9,17)),508,X(wx-L(15,27)),L(534,544),r*1.1,-q*3),1,'clayS',c)
    s+=blob([(300,202,51,300,206,51)],0,'clay',c)
    if fc:s+=face(300,204,min(1,max(0,(m-.2)*2.2)),ink)
    return s
def limb(p,rs,c,k=8,f='clayM'):return blob([(*p[i],rs[i],*p[i+1],rs[i+1]) for i in range(len(p)-1)],k,f,c)
def pushup(t,m=.24,style='grey'):
    """вид сбоку, голова справа; t=0 верх, 1 низ. Пол y=700"""
    c,dk,ink,shc=ST[style];L=lambda a,b:lp(a,b,m);far='#85888a'
    A=np.array([96.,656.]);sy=lp(508,634,t);S_=np.array([A[0]+math.sqrt(370**2-(sy-A[1])**2),sy]);u=(S_-A)/370;n=np.array([-u[1],u[0]]);at=lambda d,o=0:tuple(A+u*d+n*o)
    W=np.array([436.,682.]);E=np.array([lp(430,394,t),lp(597,610,t)]);s='<rect x="20" y="700" width="600" height="5" rx="2.5" fill="#23211e" opacity=".22"/><ellipse cx="300" cy="706" rx="245" ry="9" fill="#000" opacity=".10"/>'
    def arm(d,col):
        d=np.array(d);w,e,h=W+d,E+d,S_+d*.4;r=''
        a=limb([tuple(h),tuple((h+e)/2),tuple(e),tuple(e+(w-e)*.3),tuple(w)],[L(12,36),L(11,33),L(9,23),L(10,27),L(8,16)],col)
        for i in(2,1,0):r+=blob(seg(w[0]+12,691-i*2.2,w[0]+38-i*2,695-i*2.6,L(4.2,6.5),0),1,'clayS',col)
        return a+r+blob([(w[0]-2,w[1]+6,L(9,14),w[0]+14,690,L(7,11))],4,'clayM',col)+blob(seg(w[0]+3,690,w[0]+22,696,L(4.3,6.5),0),1,'clayS',col)
    s+=arm((20,-5),far)
    def leg(o,col):return limb([at(205),at(150),at(104,0),at(82),at(62),at(2)],[L(20,38),L(16,34),L(11.5,24),L(11,22),L(12.5,27),L(9,14)],col)+blob([(96+o,656,10,92+o,684,11),(92+o,684,11,104+o,692,8)],8,'clayM',col)
    s+=f'<g transform="translate(9 -4)">{leg(0,far)}</g>'+leg(0,c)
    s+=limb([at(200),at(262),at(330,3),at(366)],[L(27,42),L(25,42),L(30,54),L(20,40)],c,18,'clay')+limb([at(366),at(408)],[L(13,28),L(12,25)],c)
    s+=limb([at(236),at(205),at(140)],[L(30,45),L(33,48),L(24,41)],shc,10)
    hx,hy=at(438,-3);s+=blob([(hx,hy,45,hx+1,hy,45)],0,'clay',c)
    s+=f'<g transform="rotate({lp(38,30,t)} {hx} {hy})">{face(hx+2,hy,.0,ink,1,.92)}</g>'
    return s+arm((0,0),c)+line(f'M{E[0]-7} {E[1]-6} Q{E[0]-9} {E[1]+2} {E[0]-3} {E[1]+8}',4,.5,dk)
T=lambda x,y,t,z=26,c=INK,f='U':f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{f}" font-size="{z}" fill="{c}">{t}</text>'
M=lambda x,y,t:T(x,y,t,21,'#6d665b','Mn')
def page(w,h,b):return W(w,h,b).replace('<style>','<style>@font-face{font-family:Mn;src:url(/home/user/Giolo-/assets/fonts/Manrope_600SemiBold.ttf)}')
if __name__=='__main__':
    D1=.22
    v=''.join(g(f'translate({x} -110)',student(D1,k))+T(x+300,740,a) for x,k,a in((-105,'grey','1. Серый'),(215,'dark','2. Тёмный'),(535,'cream','3. Светлый'),(855,'blue','4. Серо-синий')))
    open('p1.html','w').write(page(1350,790,v))
    e=g('translate(-70 -40) scale(.98)',man(hipArm(-1)+hipArm(1),0))
    for x,m,a,b in((255,D1,'День 1','обычный худой'),(530,.36,'День 28','окреп'),(815,.5,'День 56','видны мышцы'),(1110,.66,'День 84','в форме')):e+=g(f'translate({x} -23)',student(m,'grey'))+T(x+300,830,a)+M(x+300,864,b)
    e+=T(224,830,'Тренер');open('p2.html','w').write(page(1620,900,e))
    open('p3.html','w').write(page(1280,470,''.join(g(f'translate({x} -340)',pushup(t))+T(x+300,420,a) for x,t,a in((10,0,'Вверху'),(650,1,'Внизу')))))
