"""Fold hinge, lock, hinge plates, lift top, waist ring, shoulder ring for two arms with 2.6 lb hands. Statics by hand, N mm."""
from fold2 import *
HB=[m for m in BASE if m[0] in('collar','lift housing m','rack','spare hands')]
def mom(ms,y0,x0=0): return -sum(m[1]*G*(m[3]-y0) for m in ms)/1000, sum(m[1]*G*(m[2]-x0) for m in ms)/1000, sum(m[1] for m in ms)*G
K=1.2
print('case: about lift axis (y175) ahead / side Nm; about hinge pin (y245) ahead; weight N   [x1.2 jolt not included]')
P2={'both ahead 4.7':lambda L:POSES['both ahead, 4.7 lb each'](L),'20 lb shared 24in':lambda L:POSES['20 lb shared, 24 in ahead of shoulder'](L),
'one side 4.7':lambda L:POSES['one out to side 4.7, other bent'](L),'waist 90 both side 4.7':lambda L:POSES['WAIST 90, both out over side, 4.7 each'](L),
'driving':lambda L:POSES['driving, both arms bent, empty'](L),'one back 4.7':lambda L:POSES['one back 4.7, other bent'](L)}
for n,f in P2.items():
    up=[m for m in f(640) if m[0] not in('middle','inner','cable chain')]
    a,s,w=mom(up,175); ah,_,_=mom(f(640)+HB,245); wt=[m for m in up if m[0]!='waist']
    # threshold stop: 0.5 g forward deceleration for lift up
    M,c=model(f(640)+HB)
    print(f'{n:24} lift top ahead {a:5.0f} side {s:5.0f}; hinge pin ahead {ah:5.0f} Nm, weight {w:.0f} N; moved mass {M:.1f} kg at z{c[2]:.0f}; each 0.1 g of braking adds {M*G*.1*(c[2]-315)/1000:.0f} Nm at the hinge')
worst=mom(P2['both ahead 4.7'](640)+HB,245)[0]
print('--- lock block now: middle y114 z206, hinge y245 z315: lever',round(hypot(131,109)),'if pulled square, 109 if only a horizontal push')
for nm,M in (('worst x1.2 jolt',worst*1.2),('+0.2 g braking',None)):
    if M is None: M=worst+.2*G*model(P2['both ahead 4.7'](640)+HB)[0]*(model(P2['both ahead 4.7'](640)+HB)[1][2]-315)/1000
    print(f'{nm}: {M:.0f} Nm -> lock {M/.109:.0f} N = {M/.109/4.448:.0f} lb; pin 10 mm double shear {M/.109/2/(pi*25):.0f} MPa; one 0.3 mm gap at the lock leans the lift {degrees(.3/109):.2f} deg = {0.3/109*(889+640-315):.1f} mm at the shoulder')
print('--- hinge pins, 14 mm, bearings at x +-66.5')
for n in ('one side 4.7','waist 90 both side 4.7'):
    s=mom([m for m in P2[n](640)],175)[1]*1.2; print(f'{n}: side {s:.0f} Nm / 0.133 m = {s/.133:.0f} N up on one side, down on the other; plate (4.75 x 70) bolts to rail: need {s/.133:.0f} N')
print('--- hinge plate foot: as drawn 47 mm along a 62 mm rail, room for 2 M5 slot nuts')
F5=7000; mu=.15; slotnut=2500
for n in ('waist 90 both side 4.7','one side 4.7','both ahead 4.7'):
    f=P2[n](640); s=mom(f,175)[1]*1.2; h=worst*1.2/.109 if n=='both ahead 4.7' else 0
    per=s/.133+ (0)
    ecc=(315-180)
    print(f'{n}: vertical per plate {per:.0f} N, fore-aft per plate {h/2:.0f} N at {ecc} mm above the rail = {h/2*ecc/1000:.0f} Nm; two bolts 30 mm apart: {h/2*ecc/30:.0f} N each sideways; slip limit per M5 slot nut (clamp {slotnut} guessed) {mu*slotnut:.0f} N')
print('--- same with one-piece hinge plates bolted through the lift side plate: 6 M6 through-bolts, 279 x 130 plate')
for n in ('waist 90 both side 4.7','both ahead 4.7'):
    s=mom(P2[n](640),175)[1]*1.2; h=worst*1.2/.109 if n=='both ahead 4.7' else 0
    # bolt group 2 rows (z 95,165) x 3 (y 215,245,275), centre z130 y245
    pts=[(y,z) for y in(215,245,275) for z in (75,175)]; J=sum((y-245)**2+(z-125)**2 for y,z in pts); Fy=h/2; Fz=s/.133; T=Fy*(315-125)
    r=max(hypot(Fy/6+T*(z-125)/J,Fz/6+T*(y-245)/J) for y,z in pts); print(f'{n}: worst bolt {r:.0f} N; M6 8.8 friction slip .15 x 10200 = {1530} N; bearing on 4.75 plate {r/6/4.75:.0f} MPa')
print('--- bending of a 4.75 plate out of plane by a sideways 0.2 g jerk')
M,c=model(P2['driving'](640)+HB); Fs=M*G*.2; print(f'side force {Fs:.0f} N at pin height, 143 mm free, two plates 70 wide: {Fs/2*125/(70*4.75**2/6):.0f} MPa of 240; with 6.35 plate {Fs/2*125/(70*6.35**2/6):.0f}')
print('--- waist ring (110 mm outside, about 96 mm bolt circle) and lift top 4 M6 at 50.5 x 26.7 mm')
for n in P2:
    a,s,w=mom([m for m in P2[n](640) if m[0] not in('middle','inner','cable chain')],175); M=hypot(a,s)*1.2
    wa=a if 'waist' not in n else s
    Mx=a*1.2; My=s*1.2; dx,dy,bx,by=50.5,26.7,70.4,40.4
    Fa=abs(Mx)*1000*(by/2+dy/2)/(2*((by/2+dy/2)**2+(by/2-dy/2)**2)); Fsd=abs(My)*1000*(bx/2+dx/2)/(2*((bx/2+dx/2)**2+(bx/2-dx/2)**2))
    print(f'{n:24} {M:.0f} Nm: ring bolt (8 on 96 mm) {4*M*1000/(8*96):.0f} N; lift-top bolt {Fa+Fsd:.0f} N')
print('--- shoulder ring now: one arm level with 4.7 lb')
own=sum(m*r for m,r in SEG); a1=(own+B*LOADR)*G; off=.140*(sum(m for m,_ in SEG)+B)*G+BASEJ*G*.078
print(f'own weight {own*G:.1f} Nm; with 4.7 lb {a1:.1f}; overhang from beam face {off:.0f}')
Mt=off*1.2; print(f'bolt circle 90 mm, 8 M5: tilt {4*Mt*1000/(8*90):.0f} N each, 97 Nm motor peak {97/.045/8:.0f} N shear each -> clamp needed at .15 friction {97/(.045*8*.15):.0f} N of 7000')
print('--- lock tooth 8 mm at 62 mm radius, arm level with 4.7 lb:',round(a1*1.2/.062),'N; edge distance: notch bottom 62-61.5: open notch in 18 mm aluminium disc, bearing',round(a1*1.2/.062/(8*11)),'MPa')
print('--- M8 elbow/shoulder fork pins etc: twist fork to cheeks')
