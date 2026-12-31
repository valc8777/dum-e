"""Loads and balance of the self-folding version. mm, kg, N, Nm."""
from math import *
class V:
    def __init__(s,*a): s.a=tuple(float(x) for x in a)
    def __add__(s,o): return V(*[x+y for x,y in zip(s.a,o.a)]) if isinstance(o,V) else s
    __radd__=lambda s,o:s
    def __sub__(s,o): return V(*[x-y for x,y in zip(s.a,o.a)])
    def __mul__(s,k): return V(*[x*k for x in s.a])
    __rmul__=__mul__
    def __truediv__(s,k): return s*(1/k)
    def __getitem__(s,i): return V(*s.a[i]) if isinstance(i,slice) else s.a[i]
    def dot(s,o): return sum(x*y for x,y in zip(s.a,o.a))
    def norm(s): return sqrt(s.dot(s))
class Mat:
    def __init__(s,r): s.r=r
    def __matmul__(s,v): return V(*[sum(p*q for p,q in zip(row,v.a)) for row in s.r])
G=9.81; LB=.45359
R=lambda ax,a:Mat({'z':[[cos(a),-sin(a),0],[sin(a),cos(a),0],[0,0,1]],'y':[[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]]}[ax])
def lifted(lift,turn,sh,el,wr,mast,load=0,zb=235,y0=175,off=140,shz=60,old=False):
    p=597+lift; m=[]
    # housing: motor box about half its weight (guess)
    fw=-1 if old else 1
    m+=[(2.4,V(0,fw*63,23)),(2.4,V(0,0,300)),(1.0,V(0,0,578+lift/2-251)),(1.0,V(0,0,p-270))]
    if not old: m+=[(.9,V(0,50,80)),(.75,V(-40,10,p+5))]
    else: m+=[(.515,V(0,0,p+5)),(.47,V(0,0,290))]
    top=V(0,0,p+10); Z=R('z',radians(turn))
    m.append((2.3 if not old else 2.09,top+Z@V(off*.3,0,45 if not old else 80)))
    S=top+Z@V(off,0,shz); d=lambda a:Z@V(0,-sin(a),cos(a))
    a=radians(sh); E=S+606*d(a); a2=a+radians(el); W=E+496*d(a2); a3=a2+radians(wr)
    m+=[(1.671,S+.45*606*d(a)),(.925,E+.42*496*d(a2)),(.485,W+90*d(a3))]
    if load: m.append((load,W+165*d(a3)))
    mh=V(-132,45,p+5) if not old else V(85,125,p+10); Y=R('y',radians(mast))
    m+=[(.26,mh+Y@V(0,0,170)),(.41,mh+Y@V(0,-15,360))]
    return [(w,q+V(0,y0,zb)) for w,q in m]
def tilt(ms,t,yh=245,zh=315):
    a=radians(t); o=[]
    for w,q in ms:
        y,z=q[1]-yh,q[2]-zh; o.append((w,V(q[0],yh+y*cos(a)-z*sin(a),zh+z*cos(a)+y*sin(a))))
    return o
BASE=[(4.058,V(0,17,141)),(3.23,V(11,12,135)),(2.8,V(0,215,105)),(1.3,V(-60,0,115)),(.9,V(0,250,75)),(2.2,V(0,-245,85)),(2.5,V(169,-52,122)),(.2,V(0,-335,135)),(1.88,V(0,0,160)),(.06,V(-205,112,214)),(.25,V(0,0,50)),(.6,V(0,-150,85)),(.44,V(0,-170,265)),(.7,V(0,220,300)),(1.5,V(-110,50,165))]
OLD=[(4.02,V(0,7,141)),(3.06,V(0,0,135)),(2.8,V(0,215,105)),(1.3,V(0,-25,121)),(.9,V(0,250,75)),(2.2,V(0,-245,85)),(2.5,V(0,270,146)),(.2,V(0,-335,135)),(1.87,V(0,0,160)),(.06,V(-205,112,214)),(.25,V(0,0,50)),(.6,V(0,-150,85)),(.44,V(0,-170,265)),(.2,V(0,270,235)),(.24,V(0,140,232))]
SUP=[V(130,-220),V(256,250),V(-256,250),V(-130,-220)]
def bal(ms):
    M=sum(w for w,_ in ms); c=sum(w*q for w,q in ms)/M
    out=[]
    for (n,p,q) in (('ahead',SUP[3],SUP[0]),('right',SUP[0],SUP[1]),('back',SUP[1],SUP[2]),('left',SUP[2],SUP[3])):
        e=(q-p)/(q-p).norm(); nrm=V(-e[1],e[0]); s=(c[:2]-p).dot(nrm); out.append(f'{n} {degrees(atan(s/c[2])):.0f}')
    return f'{M/LB:.1f} lb, center {[round(x) for x in c.a]}, tips '+', '.join(out)
if __name__=='__main__':
    for nm,lift in (('down',0),('up',640)):
        for pose,(tu,s,e,w) in {'arm tucked':(0,97,123,-40),'stretched ahead 4.7 lb':(0,90,0,0),'stretched right 4.7 lb':(90,90,0,0),'stretched left 4.7 lb':(-90,90,0,0)}.items():
            L=2.13 if 'lb' in pose else 0
            print('lift',nm,pose); print('   new',bal(BASE+lifted(lift,tu,s,e,w,0,L))); print('   old',bal(OLD+lifted(lift,tu,s,e,w,0,L,60,130,0,140,True)))
    print('folding')
    for t in (0,15,30,45,60,75,87):
        ms=tilt(lifted(0,90,163,155,60,-180),t); mom=-sum(w*G*(q[1]-245) for w,q in ms)/1000
        a=radians(t); P=(245-42*cos(a)+58*sin(a),315-58*cos(a)-42*sin(a)); d=V(P[0]+70,P[1]-129); u=d/d.norm(); r=V(P[0]-245,P[1]-315); arm=(r[1]*u[0]-r[0]*u[1])
        print(f'  tilt {t}: {mom:.0f} Nm forward, tilt motor pin length {d.norm():.0f} mm, lever {abs(arm):.0f} mm, force {abs(mom)/abs(arm)*1000:.0f} N;',bal(BASE+ms))
    lift=lifted(0,90,163,155,60,-180); print('lift+arm piece',sum(w for w,_ in lift)/LB,'base',sum(w for w,_ in BASE)/LB)
    # lock pull with the arm stretched ahead and a load, about the hinge
    for l in (0,640):
        ms=lifted(l,0,90,0,0,0,2.13); mom=-sum(w*G*(q[1]-245) for w,q in ms)/1000; print('lock: moment',round(mom),'Nm; at 108 mm below..ahead',round(mom/.095),'N; with 110 Nm',round(110/.095+sum(w for w,_ in ms)*G*70/95))
    # shoulder twist from folding: upper arm raised horizontal, forearm folded
    print('reach: shoulder',902,'to',902+640,'mm =',round(902/25.4,1),round(1542/25.4,1))
