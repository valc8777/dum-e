"""Catching a tip with the arms, and getting up after a fall. Peak motor torques (seller): J6248P 97/30, project limit 48; J4310 7/3."""
from fold2 import *
from math import *
import itertools
ms=BASE+POSES['driving, both arms bent, empty'](0); M,c=model(ms); W=M*G
print('--- slow: moving empty/unloaded arms to the other side')
Iarm=sum(m*r*r for m,r in SEG); Marm=sum(m*r for m,r in SEG)
print(f'arm inertia about shoulder {Iarm:.2f} kg m2, first moment {Marm:.2f} kg m; each arm swung from straight ahead to straight back moves balance {2*Marm/M*1000:.0f} mm; hold torque empty {Marm*G:.0f} Nm')
print('--- fast (flywheel capture-point model)')
h=c[2]/1000; w0=sqrt(G/h); s=tips(ms)[0][2]/1000
for tau,n in ((48,1),(48,2),(97,2)):
    for spin in (4.19,6.28):
        a=tau/Iarm; T1=min(spin/a,sqrt(1.92/a)); cap=n*tau/W*(1-exp(-w0*T1))**2
        delay=.10
        print(f'{n} arm(s) {tau} Nm, top {spin*9.549:.0f} rpm: push {T1:.2f} s, swings {degrees(a*T1**2):.0f} deg, catches overshoot {cap*1000:.0f} mm = shove speed {cap*w0:.2f} m/s; after {delay} s delay {cap*exp(-w0*delay)*w0:.2f} m/s; hand {a*T1*1.27:.1f} m/s = {a*T1*1.27*2.237:.0f} mph')
print(f'shove speed that tips it at all: nearest edge {s:.2f} m x w0 {w0:.2f} = {s*w0:.2f} m/s; fall time constant {1/w0:.2f} s; time from 1 deg past balance to 45 deg about {log(45/1)/w0:.1f} s')
# independent check: integrate the linear pendulum with bang-bang torque
def sim(v0,tau,T1,x0=0):
    x,v,t,dt=x0,v0,0,1e-4
    while t<3:
        u=tau if t<T1 else (-tau if t<2*T1 else 0); v+=(w0**2*x-u/(M*h))*dt; x+=v*dt; t+=dt
        if abs(x)>.5: return x
    return x
a=48/Iarm; T1=min(6.28/a,sqrt(1.92/a)); lo,hi=0,2
for _ in range(40):
    mid=(lo+hi)/2; lo,hi=(mid,hi) if sim(mid,96,T1)<0 else (lo,mid)
print('integration check, 2 arms 48 Nm 60 rpm: ',round(lo,2),'m/s (formula above)')
print('--- brace: hand already on the floor or a counter')
for d in (.6,.9,1.2): print(f'hand {d} m out: 48 Nm motor pushes {48/d:.0f} N = {48/d/4.448:.0f} lb; adds {48/d*(d+.05):.0f} Nm against tipping; at 30 Nm all day {30/d/4.448:.0f} lb')
print('tipping moment to resist at 5 deg past balance:',round(W*hypot(s,h)*sin(radians(5))),'Nm; 10 deg',round(W*hypot(s,h)*sin(radians(10))))
print('--- getting up')
L1,L2=.606,.496   # hand treated as a fist: push point at the wrist, best case
def getup(name,edge,zc,off,zs,arms,L2=L2):
    """edge: floor line to the centre plane (m, horizontal when standing); zc centre height; off: shoulder height above the floor when lying (edge minus shoulder offset); zs shoulder along floor from edge"""
    worst=(0,)
    for deg in range(0,90,3):
        f=radians(deg)   # 0 lying, 90 upright
        need=W*(zc*cos(f)-edge*sin(f))/arms
        if need<=0: break
        sx=zs*cos(f)-off*sin(f); sz=zs*sin(f)+off*cos(f)
        best=(1e9,)
        for i in range(-60,161,4):
            hx=sx+i/100
            if hx<.15: continue
            D=hypot(hx-sx,sz)
            if D>L1+L2 or D<abs(L1-L2)+.05: continue
            for mu in (-.4,-.2,0,.2,.4):
                Fz=need/hx; Fx=mu*Fz           # hand on floor (z 0) so Fx has no moment about the edge
                ts=abs((hx-sx)*Fz-(0-sz)*Fx)
                A=atan2(-sz,hx-sx); B=acos((L1**2+D*D-L2**2)/(2*L1*D))
                for sg in (1,-1):
                    ex,ez=sx+L1*cos(A+sg*B),sz+L1*sin(A+sg*B)
                    if ez<.04: continue
                    te=abs((hx-ex)*Fz-(0-ez)*Fx)
                    v=max(ts,te)
                    if v<best[0]: best=(v,ts,te,Fz,deg,hx-sx)
        if best[0]>worst[0]: worst=best
    if worst[0]>1e8: print(name,'no reachable pose at',deg); return
    v,ts,te,F,d,o=worst; print(f'{name}: turning moment at start {W*zc:.0f} Nm; worst at {d} deg: {F:.0f} N ({F/4.448:.0f} lb) per hand, shoulder {ts:.0f}, elbow {te:.0f} Nm; per wrist if hand flat {F*.165:.0f} Nm')
zc=c[2]/1000
for lift in (0,.64):
    mm=BASE+POSES['driving, both arms bent, empty'](lift*1000); _,cc=model(mm); zc=cc[2]/1000; zs=.889+lift
    print('lift',lift,'centre height',round(zc,3))
    getup(' on its side, lower arm only',.30,zc,.30-.212,zs,1)
    getup(' on its front, two arms',.386+cc[1]/1000,zc,.386+.260,zs,2)
    getup(' on its front, one arm',.386+cc[1]/1000,zc,.386+.260,zs,1)
    getup(' on its back, two arms',.333-cc[1]/1000,zc,.333-.260,zs,2)
    print('  lift bending while pushing up from the front, at the fold hinge:',round(W*zc*(zs-.315)/zs),'Nm')
print('fall: head at 1.7 m reaches the floor at about',round(sqrt(3*G*1.7),1),'m/s =',round(sqrt(3*G*1.7)*2.237),'mph (rod falling)')
