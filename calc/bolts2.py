"""New one-piece hinge plates: bolt group and lock pins; second battery and feet; rolling into a threshold."""
from fold2 import *
P2=POSES; HB=[m for m in BASE if m[0] in('collar','lift housing m','rack','spare hands')]
ys=(100,130,160,190,240,265); yb=sum(ys)/6; J=sum((y-yb)**2 for y in ys)
for nm,Mp,s in (('both ahead 4.7, jolt 1.2',138,0),('same +0.2 g braking',173,0),('waist 90 both side, jolt',23,115),('getting up',126,0)):
    M=Mp/2*1000; N=s/.133; worst=max(abs(M*(y-yb)/J)+N/6 for y in ys); lock=Mp/.1084
    print(f'{nm}: lock pins {lock/2:.0f} N each ({lock/2/4.448:.0f} lb), shear {lock/2/(pi*25):.0f} MPa, bending over 8 mm gap {lock/2*8/(pi*1000/32):.0f} MPa; worst rail bolt {worst:.0f} N; plate net bending at z190 {M/(4.75*140**2/6):.0f} MPa')
print('slip per M5 through-bolt at 4 kN clamp (guessed limit so the rail is not crushed), friction .15:',.15*4000)
b2=[('battery L',2.5,-169,-52,122)]
FE=[(45,-320,18),(271,-190,18),(216,300,12)]
print('tip: now | feet | 2nd battery+feet | 2nd battery+feet+20 lb steel at (0,-222,98)')
for p in ('driving, both arms bent, empty','both ahead, 4.7 lb each','one out to side 4.7, other bent','one back 4.7, other bent','WAIST 90, both out over side, 4.7 each'):
    for L in (0,640):
        m=BASE+P2[p](L); r=[tips(m)[0],tips(m,FE)[0],tips(m+b2)[0],tips(m+b2,FE)[0],tips(m+bal(20,-222,98))[0],tips(m+bal(20,-222,98),FE)[0]]
        print(f'{p:42} L{L:4}',[f'{a:.0f}{n[0]}' for a,n,_ in r])
for w in [f for f in FE]:
    d=max(-((w[0]-p[0])*-(q[1]-p[1])+(w[1]-p[1])*(q[0]-p[0]))/hypot(q[0]-p[0],q[1]-p[1]) for p,q in hull(WH)); print('foot',w,'touches at',round(degrees(atan(w[2]/d)),1))
print('stopping dead at speed v: needs balance-point rise v^2/2g; rise to tip ahead')
for p in ('driving, both arms bent, empty','both ahead, 4.7 lb each'):
    for L in (0,640):
        M,c=model(BASE+P2[p](L)); s=c[1]+220; print(p,L,'rise',round(hypot(s,c[2])-c[2]),'mm; 1 mph needs',round(.447**2/2/9.81*1000),'mm; tips from a dead stop at',round(sqrt(2*9.81*(hypot(s,c[2])-c[2])/1000)*2.237,1),'mph')
print('lock-up check: 20 lb steel box',round(104*155*72*7.85e-6/LB,1),'lb')
print('4.7 lb reach at 48 Nm:',round((48/G)/(sum(m*r for m,r in SEG)/1.267+B)*39.37),'in; 30 Nm:',round((30/G)/(sum(m*r for m,r in SEG)/1.267+B)*39.37))
print('counterbalance 20 Nm: all-day empty hold',round(30.5-20,1))
base=sum(m[1] for m in BASE if m[0] not in('collar','lift housing m','rack','spare hands','battery','clamps'))/LB; arm1=(BASEJ+sum(m for m,_ in SEG))/LB
lift=(sum(m[1] for m in HB)+2+.24+1.1+2.82+.34+.6)/LB; print('pieces: base without battery and clamps',round(base,1),'; one arm',round(arm1,1),'; lift, shoulders, head, rack',round(lift,1),'; battery 5.5; clamps 2.2')
