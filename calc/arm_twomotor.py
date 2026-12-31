"""Two DM-J6248P on each shoulder joint, no springs. 96 Nm short, 60 all day at the shoulder; elbow 48 / 30. Glove on."""
from arm_system import *
import itertools
g=[AM.GLOVE[1:4]]; A0=ALL; A1=ALL+g; u=G*LB*(.606+L); ue=G*LB*L
own=torq(A1,(0,90,-90,0)); print('own, level straight, glove on: shoulder %.1f elbow %.1f; no glove %.1f %.1f'%(own[0],-own[3],torq(A0,(0,90,-90,0))[0],-torq(A0,(0,90,-90,0))[3]))
hand=G*(1.285*.085+1.431*.364+.1*.565+.8*.839+.55*1.044+.23*1.162+.105*1.157+.76*1.226+.11*1.202); print('check 2, by hand:',round(hand,1))
sh=lambda c:(c-own[0])/u; el=lambda c:(c+own[3])/ue
for n,c,e in(('short',96,48),('all day',60,30),('one shoulder motor dead',48,48)): print(f'{n:24} full stretch: shoulder allows {sh(c):.1f} lb, elbow {el(e):.1f}; so {min(sh(c),el(e)):.1f}')
for lb in (6,10,12):
    t=-torq(A1+load(lb),(0,90,-90,0))[3]; print(lb,'lb, forearm level: elbow',round(t,1),'Nm; to stay under 43 (10 % spare) tilt the forearm',round(degrees(acos(min(1,43/t)))),'deg from level')
Q=list(itertools.product(range(-110,96,15),range(-113,114,15),range(-120,121,30),range(0,163,18)))
for lb in (0,6,10):
    m=[0]*4
    for q in Q:
        t=torq(A1+(load(lb) if lb else []),q); m=[max(a,abs(b)) for a,b in zip(m,t)]
    print(lb,'lb, worst over all joint positions: swing, sideways, twist, elbow',[round(x) for x in m])
print('12 lb at 31 in: swing',[round(x) for x in torq(A1+load(12),(32,90,-90,99))],' side',[round(x) for x in torq(A1+load(12),(90,32,0,-99))])
# heat: maker 0.17 ohm between phases, 11.3 A at 30 Nm. Loss 1.5 x I^2 x 0.085 if amps are peak, 3 x if rms
for n,T in (('empty, level, per motor',own[0]/2),('6 lb full stretch, per motor',(own[0]+6*u)/2),('60 Nm shared',30)): i=11.3*T/30; print(f'heat {n}: {T:.0f} Nm {i:.1f} A {1.5*i*i*.085:.0f} to {3*i*i*.085:.0f} W')
# lock closes late: motor dies with the lock held open
I=lambda q:sum(m*(p[1]**2+p[2]**2) for m,p in [(m,mul(frames(*q)[1],d) if k==0 else add(mul(frames(*q)[1],.606),frames(*q)[3],d)) for m,k,d in A1+load(12)])
q=(32,90,-90,99); a=torq(A1+load(12),q)[0]/I(q); H=add(mul(frames(*q)[1],.606),frames(*q)[3],L); r=hypot(H[1],H[2])
for t in (.03,.05,.08): print(f'12 lb at 31 in, lock shuts after {t*1000:.0f} ms: hand falls {.5*a*t*t*r/IN:.2f} in, speed {a*t*r:.1f} m/s')
print('hand release, one lock step per squeeze: hand moves at 31 in',[round(radians(s)*r/IN,1) for s in (1.41,1.7)],'in; full stretch',[round(radians(s)*1.307/IN,1) for s in (1.41,1.7,1.33)])
print('elbow pinch at 2 in: 48 Nm =',round(48/.0508/4.448),'lb; 7 Nm over expected =',round(7/.0508/4.448),'lb')
print('energy to fall, all power gone, arm level straight to hanging, 0 lb:',round(sum(m*(d+(.606 if k else 0)) for m,k,d in A0)*G),'J')
print('strength, 10 lb full stretch (allowed most), one tooth, 3x shock, 1000 MPa:')
S=own[0]+10*u; Ee=own[3]*-1+12*ue
for n,T,rp,m,b in(('swing gear mesh/lock 9.5 mm',S,63.75,1.5,9.5),('sideways lock 15 mm',S,53,1,15),('twist lock 12 mm',Ee,53,1,12),('elbow lock 12 mm',Ee,45,1,12)): x=T*1e3/rp/(b*m*.42); print(f'  {n:32}{T:4.0f} Nm {x:4.0f} MPa; one tooth {1000/x/3:.1f}x, two sharing {2000/x/3:.1f}x')
