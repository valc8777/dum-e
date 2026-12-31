"""Folding two-arm DUM-E with waist and 2.6 lb hands: weight, tip angles, ballast, feet, reach caps. mm, kg, N, Nm.
Masses and places: CAD log ../cad-d412/duo.log (lift at 200) and t_/s_ part frames, snapshot 2026-12-28 05:09."""
from math import *
LB=.45359237; G=9.81; IN=25.4
# fixed to the base: kg,x,y,z. y,z are bounding-box middles from the log, or 'com' from the part file; m = moved off the box middle by judgement
BASE=[('cover',1.854,0,-10,160),('rails',4.058,0,17,141),('plates',3.258,11,13,135),('drives',2.8,0,215,105),('boxes',1.3,-52,5,115),
('wheels',.9,0,250,75),('swivels',2.2,0,-240,85),('battery',2.5,169,-52,122),('nose box+scanner',.2,0,-335,138),('speaker',.06,-205,187,214),
('belly',.25,0,-20,50),('bumper',.6,0,-150,87),('tray rails',.44,0,-170,262),('hinge bearings+lock m',.7,0,200,290),('collar',.9,-10,215,300),
('lift housing m',4.8,0,185,400),('tilt motor',1.3,-110,20,171),('tilt rod',.2,-110,134,225),('low stop',.06,185,339,150),
('rack',.9,0,230,590),('spare hands',1.0,0,305,440),('plug+holster',.27,102,80,250),('charger+cord',1.2,0,86,145),('clamps',1.0,0,-110,225)]
def rot(p,t,c=(0,175)):
    a=radians(t);x,y=p[0]-c[0],p[1]-c[1]; return (c[0]+x*cos(a)-y*sin(a),c[1]+x*sin(a)+y*cos(a),p[2])
WZ=22   # waist turntable adds this to every height above it
def lifted(L,turn=0):
    p=832+L; o=[('middle',1,0,175,562+L/2),('inner',1,0,175,p-270),('cable chain',.24,0,209,560+.65*L),('waist',1.1,8,184,p-14)]
    q=p+WZ
    for n,m,x,y,z in (('beam+2 swing motors',1.5+1.32,0,255,q+40),('mast',.34,0,328,q+165),('neck+head+stop',.6,0,326,q+330)):
        o.append((n,m,*rot((x,y,z),turn)))
    return o
SEG=[(.9,.083),(1.431,.166+.45*.44),(.925,.606+.42*.496),(.255,1.102+.04),(1.2,1.102+.125)]   # hand 2.65 lb, middle of its box 125 past the wrist
LOADR=1.267; BASEJ=1.8
def arm(side,L,d,load=0,reach=None,turn=0):
    """straight arm along d (robot axes, after the waist turn); reach = hand distance from the shoulder joint, by folding (masses scaled in line)"""
    S=rot((side*212,260,867+WZ+L),turn); B=rot((side*150,260,867+WZ+L),turn); k=1 if reach is None else reach/1267
    o=[('base',BASEJ,*B)]+[('arm',m,*[S[i]+d[i]*r*1000*k for i in range(3)]) for m,r in SEG]
    if load:o.append(('load',load,*[S[i]+d[i]*1267*k for i in range(3)]))
    return o
AH=(0,-1,0);R=(1,0,0);LL=(-1,0,0);BK=(0,1,0);DN=(0,0,-1);UP=(0,0,1);B=4.7*LB
def bent(side,L,turn=0):  # upper arm hanging, forearm ahead: driving pose
    S=rot((side*212,260,867+WZ+L),turn); f=rot((0,-1,0),turn,(0,0)); o=[('base',BASEJ,*rot((side*150,260,867+WZ+L),turn))]
    for m,dz,dy in ((.9,83,0),(1.431,364,0),(.925,606,208),(.255,606,536),(1.2,606,621)): o.append(('arm',m,S[0]+f[0]*dy,S[1]+f[1]*dy,S[2]-dz))
    return o
def model(ms): M=sum(m[1] for m in ms); return M,[sum(m[1]*m[i] for m in ms)/M for i in (2,3,4)]
WH=[(130,-220),(256,250),(-256,250),(-130,-220)]
def hull(pts):
    pts=sorted(set(pts))
    def half(p):
        h=[]
        for q in p:
            while len(h)>1 and (h[-1][0]-h[-2][0])*(q[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(q[0]-h[-2][0])<=0: h.pop()
            h.append(q)
        return h[:-1]
    h=half(pts)+half(pts[::-1]); return list(zip(h,h[1:]+h[:1]))
def tips(ms,feet=()):   # feet: (x,y,gap)
    M,c=model(ms); g={(s*x,y):h for x,y,h in feet for s in (1,-1)}; o=[]
    for p,q in hull(WH+list(g)):
        ex,ey=q[0]-p[0],q[1]-p[1];l=hypot(ex,ey);s=((c[0]-p[0])*-ey+(c[1]-p[1])*ex)/l; z=(g.get(p,0)+g.get(q,0))/2
        n='right' if ey>abs(ex) else 'left' if -ey>abs(ex) else 'back' if ex<0 else 'ahead'
        o.append((degrees(atan2(s,c[2]-z)),n,s))
    return min(o),M,c
SPOTS={'back':(305,115),'back pair':(300,85),'mid':(-160,75),'front pair':(-250,70)}
def bal(lb,y,z): return [('ballast',lb*LB,0,y,z)]
POSES={
'driving, both arms bent, empty':lambda L:lifted(L)+bent(1,L)+bent(-1,L),
'driving, waist 90':lambda L:lifted(L,90)+bent(1,L,90)+bent(-1,L,90),
'both ahead, 4.7 lb shared':lambda L:lifted(L)+arm(1,L,AH,B/2)+arm(-1,L,AH,B/2),
'both ahead, 4.7 lb each':lambda L:lifted(L)+arm(1,L,AH,B)+arm(-1,L,AH,B),
'20 lb shared, 24 in ahead of shoulder':lambda L:lifted(L)+arm(1,L,AH,10*LB,610)+arm(-1,L,AH,10*LB,610),
'one ahead 4.7, other bent':lambda L:lifted(L)+arm(1,L,AH,B)+bent(-1,L),
'one out to side 4.7, other bent':lambda L:lifted(L)+arm(1,L,R,B)+bent(-1,L),
'one side 4.7, other out opposite':lambda L:lifted(L)+arm(1,L,R,B)+arm(-1,L,LL),
'WAIST 90, both out over side, 4.7 each':lambda L:lifted(L,90)+arm(1,L,R,B,None,90)+arm(-1,L,R,B,None,90),
'WAIST 90, both over side, empty':lambda L:lifted(L,90)+arm(1,L,R,0,None,90)+arm(-1,L,R,0,None,90),
'one back 4.7, other bent':lambda L:lifted(L)+arm(1,L,BK,B)+bent(-1,L)}
if __name__=='__main__':
    M,c=model(BASE+POSES['driving, both arms bent, empty'](200)); print('weight',round(M/LB,1),'lb; CAD log 114 lb (51.551 kg); centre',[round(v) for v in c])
    print('base+lift housing piece',round(sum(m[1] for m in BASE)/LB,1))
    # second method: same model with one arm out should sit near selffold_calc's 81.8/86.5 lb one-arm robot
    FE=[(55,-320,18),(271,-190,18),(216,312,10)]
    for p,f in POSES.items():
        print(p)
        for L in (0,200,640):
            r=[]
            for b in ((),bal(10,305,115),bal(20,305,115),bal(10,-160,75),bal(20,-160,75),bal(20,-250,70),bal(30,-160,75)):
                a=tips(BASE+f(L)+list(b))[0]; r.append(f'{a[0]:.1f}{a[1][0]}')
            a=tips(BASE+f(L),FE)[0]; a2=tips(BASE+f(L)+bal(20,-160,75),FE)[0]
            print(f'  L{L:4}',' '.join(r),f'| feet {a[0]:.0f}{a[1][0]} feet+20mid {a2[0]:.0f}{a2[1][0]}')
    print('cols none, back10, back20, mid10, mid20, front20, mid30')
