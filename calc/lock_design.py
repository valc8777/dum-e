"""Real lock design: catch angle, closing time, shock, tooth stress, coil, weight. SI; prints inches for reading."""
import arm_system as A, arm_masses as AM
from math import *
G=9.81; ms=A.ALL+[AM.GLOVE[1:4]]
# joint stiffness: strength.md says 0.13 in bend at 4.7 lb full stretch -> tubes only; joints and lift add give, so real shock is lower
K=4.7*4.448/(.13*.0254)*1.307**2
# name: ring radius mm, pitch count, pawls, face width mm, tooth height mm, pawl teeth in contact
LK=dict(swing=(62,86,3,8,1.8),side=(52,108,2,12,1.5),twist=(46,108,2,6,1.4),elbow=(45,120,2,14,1.2))
SL=.15    # mm play, tooth to notch, plus travel lost before the pawl is deep enough
step=lambda n:degrees(2*pi/LK[n][1]/LK[n][2])+degrees(SL/LK[n][0])
def close(F=6.0,k=1000.,m=.022,x=2.2e-3,mu=.15):   # spring 6 N seated + 1 N/mm, 22 g moving, 2.2 mm travel; time simulated, and by energy as check 2
    t=v=y=0.; dt=1e-6
    while y<x: a=((F+k*(x-y))*(1-mu)-m*G)/m; v+=a*dt; y+=v*dt; t+=dt
    return t,v,sqrt(2*((F*x+k*x*x/2)*(1-mu)-m*G*x)/m)
t_mech,v1,v2=close(); print(f'pawl flight {1000*t_mech:.1f} ms, lands at {v1:.2f} m/s (energy check {v2:.2f})')
T=dict(sense_and_switch=.006,coil_field_decay=.006,flight=t_mech); tc=sum(T.values()); print('closing time ms',{k:round(1000*v,1) for k,v in T.items()},'total',round(1000*tc,1))
def inert(q,lb,j):
    f=A.frames(*q); P=[(m,A.mul(f[1],d) if k==0 else A.add(A.mul(f[1],.606),f[3],d)) for m,k,d in ms+A.load(lb)]
    if j==3: P=[(m,A.add(p,A.mul(f[1],.606),-1)) for (m,p),(a,k,d) in zip(P,ms+A.load(lb)) if k==1]
    ax=(1,0,0) if j==0 else A.cross(f[0],f[1]) if 0 else None
    return sum(m*(p[1]**2+p[2]**2 if j==0 else p[0]**2+p[1]**2+p[2]**2) for m,p in P)
def shock(Tg,I,th,w0,K=K):
    E=Tg*th+.5*I*w0**2; pk=Tg+sqrt(Tg*Tg+2*K*E)
    # check 2: step the motion
    x=0.; w=sqrt(2*E/I); dt=2e-6; m=0
    while w>0: a=(Tg-K*x)/I; w+=a*dt; x+=w*dt; m=K*x
    return pk,m
C=[('swing','12 lb ahead, 31 in',(32,90,-90,99),12,0),('swing','10 lb ahead, full stretch',(0,90,-90,0),10,0),('side','2.5 lb side, swing down',(90,0,0,0),2.5,1),('side','10 lb, swing at 30, side',(30,0,0,0),10,1),('twist','0.7 lb, forearm out sideways',(0,90,0,90),.7,2),('elbow','12 lb, forearm 28 off level',(28,90,-90,0),12,3),('elbow','10 lb, forearm level',(0,90,-90,0),10,3)]
print(f'arm stiffness {K:.0f} Nm/rad'); Fpk={}
for n,nm,q,lb,j in C:
    Tg=abs(A.torq(ms+A.load(lb),q)[j]); I=inert(q,lb,j); th=radians(step(n))+.5*Tg/I*tc*tc; R=dict(swing=0)
    r,N,p,b,h=LK[n]
    for w0,tag in((0,'still'),(.4,'moving 0.4 rad/s')):
        pk,m=shock(Tg,I,th,w0); F=pk*1000/r; tw=2*pi*r/N/2-.05; 
        sb=F*(h/2)*6/(b*tw*tw); Fpk[n]=max(Fpk.get(n,0),pk)
        print(f'{n:6}{nm:30}{tag:17} still load {Tg:4.0f} Nm, I {I:.1f}, free fall {degrees(th):.2f} deg, peak {pk:4.0f} (stepped {m:4.0f}) = {pk/Tg:.1f}x; bending {sb:5.0f} MPa on 1 tooth, {sb/2:4.0f} on 2; margin at 1000 MPa {2000/sb:.1f}x')
print('steps, deg:',{n:round(step(n),2) for n in LK})
for deg,mu in((5,.10),(5,.15),(20,.15)): print(f'{deg} deg flank, friction {mu}: push-out {"none, holds itself" if tan(radians(deg))<mu else f"{100*(tan(radians(deg))-mu):.0f} % of the tooth load"}')
print('drop, 12 lb unless said, inches at the hand: closing time',end=' ')
def drop(q,lb,tc):
    f=A.frames(*q); H=A.add(A.mul(f[1],.606),f[3],A.L); E=A.mul(f[1],.606); Tq=[abs(x) for x in A.torq(ms+A.load(lb),q)]
    lev=dict(swing=abs(H[1]),side=abs(A.dot(A.cross(f[0],H),(0,0,1))),twist=abs(A.dot(A.cross(f[1],A.add(H,E,-1)),(0,0,1))),elbow=abs(A.dot(A.cross(f[2],A.add(H,E,-1)),(0,0,1))))
    s=0
    for j,n in enumerate(('swing','side','twist','elbow')):
        if Tq[j]>1: s+=lev[n]*(radians(step(n))+.5*Tq[j]/inert(q,lb,j)*tc*tc)
    return s/.0254+.1
for nm,q,lb in(('ahead 31 in',(32,90,-90,99),12),('upper arm down, forearm level',(90,90,-90,90),10),('45 out, 10 lb, straight',(0,45,-90,0),10),('side, swing 30, 10 lb',(30,0,0,0),10),('ahead full stretch 10 lb',(0,90,-90,0),10)): print(f'\n  {nm:32}',[f'{t} ms: {drop(q,lb,t/1000):.2f}' for t in (0,16,25,40,50,80)],end='')
print('\nfastest the joint may move and still catch (window 0.5 mm, 1 mm deep):',round(.5e-3/sqrt(2*1e-3/((8*.85)/.022))/.062,1),'rad/s')
print('coil: must pull more than',round(8.2+.3,1),'N at 2.2 mm and hold',round(6*1.0+2.2,1),'N shut in; Adafruit 412 (39 g, 12 V, 40 ohm): 0.5 N at 5.5 mm, 5 N held')
n=dict(swing=3,side=2,twist=2,elbow=2); print('pawls per arm',sum(n.values()),'; grams each: coil 40, pawl 12, guide 15, spring and switch 5 =72 ->',{k:v*72 for k,v in n.items()},'plus lever 20 each'); print('hold power: 9 coils x 1 W =',9,'W an arm; pull-in 9 x 14 W for 50 ms')
b=8; print('hand release, most the arm moves per lift: one third or half a pitch:',{k:round(radians(step(k))*(.031*0+.8)/.0254,2) for k in LK},'in at 31 in')
