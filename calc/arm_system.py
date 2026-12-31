"""Arm as one system: gas springs, motors, locks. kg, m, N, Nm; angles as in power_brake.py (w swing, s second joint, r twist, e elbow)."""
from power_brake import frames,add,mul,dot,cross,G,LB,IN
import arm_masses as AM, itertools
from math import *
ALL=[(m,k,d) for _,m,k,d,_ in AM.LIST]; NOHAND=[x for x,n in zip(ALL,AM.LIST) if n[0]!='hand']; L=AM.LOAD_M
def torq(ms,q):          # method 1: cross products. Returns gravity torque on swing, second, twist, elbow
    f=frames(*q); xb,zt,xu,zf=f; E=mul(zt,.606); P=[(m,mul(zt,d) if k==0 else add(E,zf,d),k) for m,k,d in ms]; g=(0,0,-G)
    t=lambda ax,o,ks:sum(m*dot(ax,cross(add(p,o,-1),g)) for m,p,k in P if k in ks)
    return t((1,0,0),(0,0,0),(0,1)),t(xb,(0,0,0),(0,1)),t(zt,E,(1,)),t(xu,E,(1,))
def height(ms,q):
    f=frames(*q); return sum(m*G*(mul(f[1],d) if k==0 else add(mul(f[1],.606),f[3],d))[2] for m,k,d in ms)
# gas springs: constant-ish force on a crank. (force at full length N, rise ratio over its stroke, crank m, far pin m, phase)
SW=dict(F=570,stroke=.080,r=.040,D=.225); SE=dict(F=770,stroke=.050,r=.030,D=.186)   # ACE GS-22: +35 % force over the stroke, eye to eye = 2 x stroke + 104 mm
def strut(S,a,fr=0):     # torque that lifts, as a function of joint angle a (deg); 90 = hanging, shortest
    r,D=S['r'],S['D']; l=sqrt(r*r+D*D-2*r*D*sin(radians(a))); hi=2*S['stroke']+.104
    F=S['F']*(1+.35*(hi-l)/S['stroke']); return F*r*D*cos(radians(a))/l*(1+fr)
def net(ms,q,fr=0,on=1):
    t=torq(ms,q); return t[0]-on*strut(SW,q[0],fr), t[1]-on*sgn(q)*strut(SE,q[1],fr), t[2],t[3]
SG=1
def sgn(q): return SG
def load(lb): return [(lb*LB,1,L)]
if __name__=='__main__':
    print('check 2, torque from height change:'); 
    for q in ((0,90,-90,0),(90,0,0,0),(35,60,-40,70),(-20,20,30,100)):
        t=torq(ALL,q); h=1e-3; num=[-(height(ALL,tuple(v+(h if i==j else 0) for j,v in enumerate(q)))-height(ALL,tuple(v-(h if i==j else 0) for j,v in enumerate(q))))/(2*radians(h)) for i in range(4)]
        print('  ',q,[round(x,2) for x in t],[round(x,2) for x in num])
    print('spring torque by angle, swing:',{a:round(strut(SW,a),1) for a in (-55,-30,0,30,60,90,105)},' second:',{a:round(strut(SE,a),1) for a in (-55,-20,0,30,60,90,113)})
    def num(S,a,h=1e-4):   # check 2: work done by the spring, force times change of length
        ln=lambda x:sqrt(S['r']**2+S['D']**2-2*S['r']*S['D']*sin(radians(x))); l=ln(a); F=S['F']*(1+.35*(2*S['stroke']+.104-l)/S['stroke']); return -F*(ln(a+h)-ln(a-h))/radians(2*h)
    print('spring check 2:',[(a,round(strut(S,a),2),round(num(S,a),2)) for S in (SW,SE) for a in (-45,0,40,80)])
    W=range(-50,96,16); S=range(-20,111,10); R=range(-120,121,30); E=range(0,163,27)
    def worst(ms,on,lim=None):
        b=[0]*4; 
        for q in itertools.product(W,S,R,E):
            n=net(ms,q,on=on)
            for i in range(4):
                if abs(n[i])>abs(b[i]): b[i]=n[i]
        return [round(x) for x in b]
    print('worst motor torque over all allowed poses [swing, second, twist, elbow]')
    for on in (0,1): print('  springs',on,'empty',worst(ALL,on),'no hand',worst(NOHAND,on),'6 lb',worst(ALL+load(6),on))
    print('full stretch, motor torque with springs (friction +-10 % of spring) and payload at 48 Nm:')
    for n,q,i in (('ahead',(0,90,-90,0),0),('ahead 30 up',(-30,90,-90,0),0),('ahead 30 down',(30,90,-90,0),0),('side',(90,0,-90,0),1),('side 30 down',(90,30,-90,0),1),('diagonal, swing level',(0,45,-90,0),0),('diagonal, second',(45,45,0,0),1)):
        t0=torq(ALL,q); t1=torq(ALL+load(1),q); a=net(ALL,q); k=t1[i]-t0[i]
        print(f'  {n:24} empty {a[i]:6.1f}  6 lb {a[i]+6*k:6.1f}  weak spring -10% {a[i]+6*k+.1*strut((SW,SE)[i],q[i]):6.1f}  all four 6 lb {[round(x) for x in net(ALL+load(6),q)]}  payload at 48: {(48-a[i])/k:4.1f}, at 30 all day: {(30-a[i])/k:4.1f}, no spring {(48-t0[i])/k:4.1f}')
    print('12 lb: smallest worst-joint torque by reach (in, level from shoulder joint to load), load at any height within 20 in of shoulder')
    def best12(side,lb,lo):
        b=None
        for a in range(-55,111,3):
            for e in range(-162 if side else 0,163,3):
                q=(90,a,0,e) if side else (a,90,-90,e)
                f=frames(*q); h=add(mul(f[1],.606),f[3],L); x=h[0] if side else -h[1]
                if x<lo*IN or abs(h[2])>.5: continue
                n=net(ALL+load(lb),q); m=max(abs(n[0]),abs(n[1]),abs(n[3]))
                if b is None or m<b[0]: b=(m,q,[round(v) for v in n],round(x/IN,1),round(h[2]/IN))
        return b
    for side in (0,1):
        for r in (24,28,31,35): print('  ','side' if side else 'ahead',r,'in: worst joint',best12(side,12,r))
    print('share of allowed poses where a shoulder motor needs more than 30 / 48 Nm (parked poses sit on the locks)')
    qs=list(itertools.product(range(-50,96,16),range(-20,108,13),range(-120,121,40),range(0,163,27)))
    good=lambda q:not(q[0]<-15 and q[1]<50)      # rule: arm raised in front is not also swung out sideways
    for nm,ms in (('empty',ALL),('6 lb',ALL+load(6))):
        for tag,sel in (('all',qs),('with the rule',[q for q in qs if good(q)])):
            m=[max(abs(net(ms,q)[0]),abs(net(ms,q)[1])) for q in sel]; print('  ',nm,tag,[round(100*sum(x>k for x in m)/len(m)) for k in (30,48)],'% ; worst',round(max(m)))
    print('spring length range mm swing',[round(1000*sqrt(.04**2+.225**2-2*.04*.225*sin(radians(a)))) for a in (-50,0,90)],'allowed 184..264; second',[round(1000*sqrt(.03**2+.186**2-2*.03*.186*sin(radians(a)))) for a in (-20,0,90)],'allowed 154..204')
    print('drop with 12 lb when everything dies: half a tooth is typical, a full tooth is the worst')
    STEP=dict(swing=1.4,second=1.7,twist=1.7,elbow=1.33,wrist=.33)
    for n,q in (('ahead, upper arm hanging, forearm level',(90,90,-90,90)),('ahead, 31 in',(29,90,-90,96)),('side, 31 in',(90,29,0,-96)),('side, 35 in',(90,20,0,-81)),('forearm out sideways, upper arm level ahead',(0,90,0,90)),('ahead, full stretch (6 lb)',(0,90,-90,0))):
        f=frames(*q); E=mul(f[1],.606); H=add(E,f[3],L); WR=add(E,f[3],.496)
        lev=dict(swing=abs(H[1]),second=abs(dot(cross(f[0],H),(0,0,1))),twist=abs(dot(cross(f[1],add(H,E,-1)),(0,0,1))),elbow=abs(dot(cross(f[2],add(H,E,-1)),(0,0,1))),wrist=abs(dot(cross(f[2],add(H,WR,-1)),(0,0,1))))
        tot=lambda sc:sum(radians(STEP[k])*v for k,v in lev.items())/IN
        t=torq(ALL+load(12),q); fall=.5*G*1.2*.03**2/IN
        print(f'  {n:42} reach {hypot(H[0],H[1])/IN:.0f} in; worst {tot(1)+fall:.2f}, typical {tot(1)/2+fall:.2f}; ', {k:round(degrees(1)*0+radians(STEP[k])*v/IN,2) for k,v in lev.items()})
    print('options, one at a time: 48 Nm swing, 6 lb needs; payload straight ahead')
    M=lambda ms:torq(ms,(0,90,-90,0))[0]; unit=G*LB*1.307; base=[(1.0,0,.083),(1.431,0,.364)]+[x for x in ALL if x[1]==1]
    mv=[(1.0+.66+.0,0,.05),(1.431-.66+.45,0,.30)]+[x for x in ALL if x[1]==1]
    for n,ms,cap,K in (('as arms.md',base,48,0),('elbow motor at shoulder, belt +0.45 kg',mv,48,0),('DM-J8520P swing, half of peak',base,88,0),('1.6:1 extra stage on present motor',base,48*1.6*.95,0),('gas springs (this design)',ALL,48,strut(SW,0))): print(f'  {n:42} own {M(ms):.1f} payload {(cap+K-M(ms))/unit:.1f} lb; all day {((cap*30/48 if cap!=88 else 50)+K-M(ms))/unit:.1f}')
    print('energy to lower one arm with 12 lb by 12 in:',round((5.44*G*.3)),'J; to hold 0.3 s at ~100 W per arm:',.3*200,'J')
    # double fault: locks open AND motor dead, empty arm. Fastest hand
    b=(0,);u=(0,)
    for q in itertools.product(range(-50,96,16),range(50,108,19),(-90,0,90),range(0,163,27)):
        f=frames(*q); P=[(m,mul(f[1],d) if k==0 else add(mul(f[1],.606),f[3],d)) for m,k,d in ALL]; H=add(mul(f[1],.606),f[3],L); I=sum(m*(p[1]**2+p[2]**2) for m,p in P); rh=hypot(H[1],H[2]); E0=height(ALL,q); W0=0; a=q[0]; n0=net(ALL,q)[0]; d=1 if n0>0 else -1
        if abs(n0)/max(rh,.25)>u[0]: u=(abs(n0)/max(rh,.25),q)
        while -50<=a<=95:
            W0+=strut(SW,a)*-d*radians(4); a+=4*d; k=E0-height(ALL,(a,)+q[1:])+W0
            if k<=0: break
            v=sqrt(2*k/I)*rh
            if v>b[0]: b=(v,q,'rises' if d<0 else 'falls')
    print('double fault, empty: fastest hand',round(b[0]*2.237),'mph',b[1:],'; hand push to hold a released empty arm: up to',round(u[0]/4.448),'lb',u[1])
