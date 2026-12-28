from ученик_2D import *
import sys
def pj(x,z,d):return 300+990*x/d,327+990*(1.1-z)/d,990/d/350   # экран x,y и масштаб радиусов
def front(t,m):
    """отжимание лицом к зрителю: t=0 вверху, 1 внизу"""
    c,dk,ink,shc=ST['grey'];far='#8f9193';L=lambda a,b:lp(a,b,m)
    z=lp(.565,.205,t);S3=(z,lp(3.05,2.97,t));A3=(.10,4.3)
    at=lambda k,x,dz=0:pj(x,lp(S3[0],A3[0],k)+dz,lp(S3[1],A3[1],k))
    def chain(P_,R,col,k=10,f='clayM'):return blob([(P_[i][0],P_[i][1],R[i]*P_[i][2],P_[i+1][0],P_[i+1][1],R[i+1]*P_[i+1][2]) for i in range(len(P_)-1)],k,f,col)
    s='<ellipse cx="300" cy="%d" rx="%d" ry="%d" fill="#000" opacity="%.2f"/>'%(lp(655,668,t),L(140,170),lp(26,30,t),lp(.09,.15,t))
    for q in(-1,1):
        h=q*L(.055,.10)
        a=pj(q*L(.06,.10),.05,4.28);s+=chain([(a[0],a[1]-12*a[2],a[2]),(a[0],a[1]+10*a[2],a[2])],[L(14,18),L(15,19)],far)
        s+=chain([at(.5,h),at(.72,h),at(.80,h),at(.93,h)],[L(17,33),L(12,24),L(13,27),L(9,14)],far)
    w=L(.05,.09);s=s.replace('/>','/><ellipse cx="300" cy="583" rx="%d" ry="8" fill="#000" opacity=".16"/>'%L(38,56),1);s+=chain([at(.40,-w),at(.40,w)],[L(33,44)]*2,shc)+''.join(chain([at(.43,q*w),at(.60,q*w*1.1)],[L(31,44),L(25,37)],shc) for q in(-1,1))
    a=L(.04,.15);s+=(lambda A_,B_,C_:blob([(A_[0],A_[1],L(37,50)*A_[2],B_[0],B_[1],L(37,50)*B_[2]),(300,A_[1],L(44,62)*A_[2],300,C_[1]+7*t,L(31,47)*C_[2])],34,'clay',c))(at(.05,-a),at(.05,a),at(.33,0))
    sw=L(46,96)/350
    for q in(-1,1):
        sh=np.array([sw,S3[0]]);wr=np.array([sw+.09,.065]);v=wr-sh;l=np.hypot(*v);u=v/l;n=np.array([-u[1],u[0]]);o=math.sqrt(max(.262**2-(l/2)**2,.0004));e=(sh+wr)/2+n*np.array([.62,.35])*o
        X=lambda p,d:pj(q*p[0],p[1],d);dE=S3[1]+.17*t;mid=(sh+e)/2;f1=e+(wr-e)*.28
        s+=chain([at(.05,q*L(.05,.10),.02),X(sh,S3[1])],[L(24,40),L(16,34)],c)
        s+=chain([X(sh,S3[1]),X(mid,(S3[1]+dE)/2),X(e,dE),X(f1,dE-.03),X(wr,3.0)],[L(13,38),L(13,34),L(10,24),L(11.5,28),L(8.5,16)],c,8)
        if m>.3:p=X(mid,(S3[1]+dE)/2);s+=soft(blob([(p[0]-q*3,p[1]-9,L(8,19),p[0]+q*2,p[1]+10,L(7,16))],8,'clayM',c),min(.55,m))
        hx,hy,k=X(wr,3.0);s+=chain([(hx,hy+4,k),(hx,hy+13,k)],[L(11,18),L(13,21)],c)
        g=L(7.4,11.5);r=L(5,7.4)
        for i in range(4):s+=blob(seg(hx+(i-1.5)*g,hy+18,hx+(i-1.5)*g*1.45,hy+[33,37,37,32][i],r,0),1,'clayS',c)
        s+=blob(seg(hx-q*L(9,15),hy+12,hx-q*L(20,30),hy+24,r*1.05,0),1,'clayS',c)
    hx,hy,k=pj(0,z+lp(.075,.035,t),2.78);r=51*k*.93;s+=f'<ellipse cx="{hx}" cy="{hy+r*.9}" rx="{r*.75}" ry="{r*.35}" fill="#000" opacity=".10"/>'+blob([(hx,hy,r,hx,hy+3,r)],0,'clay',c)
    b=lp(.45,1.0,t);yb=hy+2
    for q in(-1,1):
        s+=f'<ellipse cx="{hx+q*18}" cy="{yb-2}" rx="5.7" ry="{lp(7.6,5.2,t)}" fill="{ink}"/>';dy=lp(1,-7,t)*q
        s+=line(f'M{hx+q*18-10} {yb-20+lp(0,4,t)-dy*.6} L{hx+q*18+10} {yb-20+lp(0,4,t)+dy*.6}',5,1,ink)
    return s+line(f'M{hx-13} {yb+23} Q{hx} {yb+lp(25,19,t)} {hx+13} {yb+23}',5,1,ink)
ST3=(('Недели 1–4','худой',.22),('Недели 5–8','окреп',.42),('Недели 9–12','подтянутый',.64))
if __name__=='__main__':
    if sys.argv[1]=='s':
        e=g('translate(-70 -40) scale(.98)',man(hipArm(-1)+hipArm(1),0))+T(224,830,'Тренер')
        for x,(a,b,m) in zip((290,630,980),ST3):e+=g(f'translate({x} -23)',student(m,'grey'))+T(x+300,830,a)+M(x+300,864,b)
        open('f1.html','w').write(page(1500,900,e))
        e=''
        for i,(a,b,m) in enumerate(ST3):
            y=i*330;e+=f'<text x="60" y="{y+190}" font-family="U" font-size="28" fill="{INK}">{a}</text><text x="60" y="{y+224}" font-family="Mn" font-size="21" fill="#6d665b">{b}</text>'
            for x,t in((300,0),(760,1)):e+=g(f'translate({x} {y-415})',front(t,m))
        e+=T(600,1035,'Вверху')+T(1060,1035,'Внизу');open('f2.html','w').write(page(1360,1070,e))
    else:
        tr=man(hipArm(-1)+hipArm(1),0)
        for i in range(20):
            t=.5-.5*math.cos(math.pi*i/19);b=g('translate(40 120) scale(.66)',tr)+g('translate(500 -88) scale(1.08)',front(t,.22))
            open(f'v{i:02d}.html','w').write(page(1280,720,b+f'<text x="1220" y="90" text-anchor="end" font-family="U" font-size="40" fill="{INK}">Отжимания</text><text x="1220" y="130" text-anchor="end" font-family="U" font-size="22" fill="{O}">Недели 1–4</text>'))
