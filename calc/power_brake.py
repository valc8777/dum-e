"""Springs + brakes: gravity load per joint over all poses, fling test, hand drop when power goes. m, kg, N. Masses from fold2.py (117 lb list)."""
from math import *
import itertools
G=9.81;LB=.45359237;IN=.0254
dot=lambda a,b:sum(x*y for x,y in zip(a,b)); add=lambda a,b,k=1:tuple(x+k*y for x,y in zip(a,b)); mul=lambda a,k:tuple(x*k for x in a)
cross=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def frames(w,s,r,e):
    w,s,r,e=map(radians,(w,s,r,e)); xb=(0,sin(w),-cos(w)); yb=(0,cos(w),sin(w)); zb=(1,0,0)
    zt=add(mul(zb,cos(s)),yb,-sin(s)); yt=add(mul(yb,cos(s)),zb,sin(s))
    xu=add(mul(xb,cos(r)),yt,sin(r)); yu=add(mul(yt,cos(r)),xb,-sin(r)); zf=add(mul(zt,cos(e)),yu,-sin(e))
    return xb,zt,xu,zf
# (kg, link, m along link) link 0 upper from shoulder joint, 1 forearm from elbow (0.606)
OLD=[(.9,0,.083),(1.431,0,.364),(.925,1,.208),(.255,1,.536)]
import arm_masses as AM
NEW=[(m,k,d) for n,m,k,d,_ in AM.LIST if n!='hand']   # shared list, with the arms worker's new forearm
HAND=(1.2,1,.621); L=.661
def pts(ms,f): return [(m,mul(f[1],d) if k==0 else add(mul(f[1],.606),f[3],d)) for m,k,d in ms]
def torques(ms,q,gv=(0,0,-G)):
    f=frames(*q); xb,zt,xu,zf=f; P=pts(ms,f); E=mul(zt,.606); W=add(E,zf,.496); Wx=xu
    t=lambda ax,o,sel:sum(m*dot(ax,cross(add(p,o,-1),gv)) for (m,p),(mm,k,d) in zip(P,ms) if sel(k,d))
    return dict(swing=t((1,0,0),(0,0,0),lambda k,d:1),second=t(xb,(0,0,0),lambda k,d:1),twist=t(zt,E,lambda k,d:k==1),elbow=t(xu,E,lambda k,d:k==1),wrist=t(Wx,W,lambda k,d:k==1 and d>.5))
if __name__=='__main__':
    full=lambda ms:torques(ms,(0,90,-90,0))['swing']
    for n,ms in (('old',OLD),('new',NEW)): print(n,'arm level and straight, empty:',round(full(ms+[HAND]),1),'Nm; hand off',round(full(ms),1),'; payload at 48 Nm with spring K:',{K:round((48+K-full(ms+[HAND]))/G/1.267/LB,1) for K in (0,8.5,10,12,15,20)})
    # 12 lb pose: upper arm down/forward so 12 lb is as far out as the 48 Nm limit allows
    for K in (0,8.5,12,20):
        best=0
        for w in range(0,91,3):
            for e in range(0,161,4):
                q=(w,90,-90,e); t=torques(NEW+[HAND,(12*LB,1,L)],q)
                f=frames(*q); h=add(mul(f[1],.606),f[3],L)
                if abs(t['swing']-K*cos(radians(w)))<=48 and abs(t['elbow'])<=48 and -h[1]>best: best=-h[1]; bq=q; bt=t
        print('K',K,'12 lb: farthest ahead',round(best/IN),'in from the shoulder at',bq,{k:round(v,1) for k,v in bt.items()})
    rng=dict(w=range(-105,106,15),s=range(-105,106,30),r=range(-120,121,60),e=range(0,163,40)); KS=(0,8.5,10,12,15,20)
    print('--- fling test: only the swing brake opens, motor dead, arm at rest, other joints locked')
    for nm,ms in (('empty hand on',NEW+[HAND]),('hand off at the rack',NEW)):
      hl=L if nm[0]=='e' else .496; res={}
      for q in itertools.product(rng['w'],rng['s'],rng['r'],rng['e']):
        f=frames(*q); P=pts(ms,f); h=add(mul(f[1],.606),f[3],hl); I=sum(m*(p[1]**2+p[2]**2) for m,p in P); My=sum(m*p[1] for m,p in P); Mz=sum(m*p[2] for m,p in P)
        r2=hypot(h[1],h[2]); hz=lambda d:h[1]*sin(d)+h[2]*cos(d)     # height after swinging d further
        for region in (0,1):
          if region and not 60<=abs(q[1])<=105: continue
          for K in KS:
            R=res.setdefault((region,K),[0,0,0,0,None]); R[0]+=1
            net=-G*My-K*cos(radians(q[0])); d=1 if net>0 else -1
            g0=-G*My
            if abs(net)<1 or net*g0>=0 and abs(g0)>.5: continue      # counted only when the spring beats the arm's own weight
            zc=lambda a:My*sin(a)+Mz*cos(a)
            R[1]+=1; vm=top=0; w=q[0]
            while -110<=w<=110:
                w+=3*d; a=radians(w-q[0]); de=-(G*(My*sin(a)+Mz*cos(a)-Mz)+K*(sin(radians(w))-sin(radians(q[0]))))
                if de<=0 or zc(a)<zc(a-radians(3*d)): break     # stop when the arm's weight starts to help it along
                vm=max(vm,sqrt(2*de/I)*r2); top=max(top,hz(a)-hz(0))
            if vm>R[2]: R[2:]=[vm,top,q]
      for (region,K),R in sorted(res.items()): print(f'{nm:22} {"arm in its fore-aft plane" if region else "all poses":26} K {K:2}: spring lifts the arm in {100*R[1]/R[0]:.0f} % of poses; fastest {R[2]:.1f} m/s = {R[2]*2.237:.0f} mph, {R[3]/IN:.0f} in up, at {R[4]}')
