"""Two-arm DUM-E: weight, tip angles, ballast, catching a tip, getting up. mm, kg, N, Nm."""
from math import *
LB=.45359237; G=9.81; IN=25.4
# (name, kg, x, y, z). 'g' = my guess, no mass in the part file. Rest: masses in the part files (most of those are planned, not weighed)
BASE=[('rails+clamp bar',4.02,0,7,141),('plates',3.06,0,28,121),('drive units',2.8,0,215,105),('electronics',1.3,0,-25,121),
('drive wheels',.9,0,250,75),('swivels',2.2,0,-245,85),('battery',2.5,0,270,146),('nose+scanner g',.2,0,-335,135),
('cover g',1.87,0,0,160),('speaker',.06,-205,112,214),('belly',.25,0,0,52),('bumper',.6,0,-150,87),('tray rails',.44,0,-170,265),
('hatch',.2,0,270,235),('deck plate g',.1,0,130,232),('levers',.24,0,130,232),
('hand rack R',.7,150,275,400),('hand rack L',.7,-150,275,400),('spare hands',1.0,0,320,470),
('charger+cord',1.2,-20,92,145),('plug+holster',.27,215,120,255),('tray clamps',1.0,0,-110,220),
('lift housing',4.8,0,85,250)]
def lifted(L):
    p=657+L     # top of lift, underside of plate
    return [('mid tube',1,0,130,638+L/2-251),('inner tube',1,0,130,p-270),('lift plate g',.47,0,130,p+5),('cable chain',.24,0,175,560+.7*L),
            ('block',1.3,0,130,p+110),('two swing motors',1.32,0,130,p+118),
            ('mast+head+neck+stop',.94,0,245,p+400)]
SEG=[(.9,.083,0),(1.431,.166+.45*.44,0),(.925,.606+.42*.496,0),(.255,1.102+.04,0),(.44,1.102+.13,0)]  # kg, m from shoulder joint when straight
ARM=sum(s[0] for s in SEG); BASEJ=2.09
def arm(side,L,d,load=0,reach=None,bent=None):
    """Arm straight along unit vector d from the shoulder joint; or horizontal hand reach (mm from shoulder joint) by folding: masses scaled in line."""
    S=(side*212,130,775+L); o=[('base',BASEJ,side*142,130,775+L)]
    k=1 if reach is None else reach/1267
    for m,r,_ in SEG: o.append(('arm',m,*[S[i]+d[i]*r*1000*k for i in range(3)]))
    if load: o.append(('load',load,*[S[i]+d[i]*1267*k for i in range(3)]))
    return o
AH=(0,-1,0); DN=(0,0,-1); BK=(0,1,0)
def folded(side,L):   # upper arm hanging, forearm forward, elbow at 80-ish: about the drawn pose
    S=(side*212,130,775+L); E=(S[0],S[1]+0,S[2]-606)
    return [('base',BASEJ,side*142,130,775+L),('twist',.9,S[0],130,S[2]-83),('upper',1.431,S[0],130,S[2]-364),('fore',.925,S[0],130-208,E[2]),('hand',.695,S[0],130-590,E[2])]
SUP=[(130,-220),(256,250),(-256,250),(-130,-220)]
def tot(ms):
    M=sum(m[1] for m in ms); return M,[sum(m[1]*m[i] for m in ms)/M for i in (2,3,4)]
def tips(ms):
    M,c=tot(ms); o={}
    for n,p,q in (('ahead',SUP[3],SUP[0]),('right',SUP[0],SUP[1]),('back',SUP[1],SUP[2]),('left',SUP[2],SUP[3])):
        ex,ey=q[0]-p[0],q[1]-p[1]; l=hypot(ex,ey); s=((c[0]-p[0])*-ey+(c[1]-p[1])*ex)/l; o[n]=(degrees(atan2(s,c[2])),s)
    return o,M,c
def worst(ms): o,M,c=tips(ms); n=min(o,key=lambda k:o[k][0]); return o[n][0],n
R=(1,0,0); Lf=(-1,0,0); B=2.13
POSES={
 'both arms hanging bent (driving)':lambda L:folded(1,L)+folded(-1,L),
 'both ahead, 4.7 lb shared':lambda L:arm(1,L,AH,B/2)+arm(-1,L,AH,B/2),
 'both ahead, 4.7 lb each':lambda L:arm(1,L,AH,B)+arm(-1,L,AH,B),
 '20 lb shared, 14 in ahead':lambda L:arm(1,L,AH,9.07/2,reach=356)+arm(-1,L,AH,9.07/2,reach=356),
 'right ahead 4.7, left bent':lambda L:arm(1,L,AH,B)+folded(-1,L),
 'right out to side 4.7, left bent':lambda L:arm(1,L,R,B)+folded(-1,L),
 'right side 4.7, left out other side':lambda L:arm(1,L,R,B)+arm(-1,L,Lf),
 'right ahead 4.7, left back':lambda L:arm(1,L,AH,B)+arm(-1,L,BK),
 'right back 4.7, left bent':lambda L:arm(1,L,BK,B)+folded(-1,L)}
def robot(L,pose,ball=()): return BASE+lifted(L)+POSES[pose](L)+list(ball)
SPOTS={'behind, beside battery':(270,112),'middle, ahead of lift':(-75,110),'front, by swivels':(-255,110),'under electronics':(-30,70)}
def bal(lb,spot): y,z=SPOTS[spot]; return [('ballast',lb*LB,0,y,z)]
def moment(ms_l,pt):  # bending on the lift top (at plate) from carried items
    return [sum(m[1]*G*(m[i]-pt[i-2]) for m in ms_l)/1000 for i in (2,3)]
if __name__=='__main__':
    M,c=tot(robot(0,'both arms hanging bent (driving)')); print(f'weight {M/LB:.0f} lb centre x{c[0]:.0f} y{c[1]:.0f} z{c[2]:.0f}; base part (no lift/arms) {sum(m[1] for m in BASE[:-1])/LB:.0f} lb; arm {(ARM+BASEJ)/LB:.1f} lb')
    for p in POSES:
        print(p); 
        for L in (0,640):
            row=[]
            for lb,s in ((0,'behind, beside battery'),(10,'behind, beside battery'),(20,'behind, beside battery'),(10,'middle, ahead of lift'),(15,'middle, ahead of lift'),(30,'middle, ahead of lift'),(20,'front, by swivels'),(15,'under electronics')):
                a,n=worst(robot(L,p,bal(lb,s))); row.append(f'{a:.1f}{n[0]}')
            car=lifted(L)+POSES[p](L); mx,my=moment(car,(0,130))
            print('  lift','down' if L==0 else 'up  ',' '.join(row),f'| lift bending ahead {-my:.0f} side {mx:.0f} Nm, carried {sum(m[1] for m in car)/LB:.0f} lb')
    print('cols: 0 | rear10 rear20 | mid10 mid15 mid30 | front20 | underelec15')
    # safe reach: hand distance from lift post at which tip angle falls to a chosen value
    for lim in (10,15):
        for nm,d in (('ahead',AH),('side',R),('back',BK)):
            for L in (0,640):
                out=[]
                for lb,s in ((0,'middle, ahead of lift'),(15,'middle, ahead of lift'),(10,'behind, beside battery'),(20,'behind, beside battery'),(30,'behind, beside battery')):
                    r=0
                    while r<1267 and worst(BASE+lifted(L)+bal(lb,s)+arm(1,L,d,B,reach=r+5)+folded(-1,L))[0]>=lim: r+=5
                    out.append(f'{(r+(212 if d==R else 0))/IN:.0f}')
                print(f'safe reach at {lim} deg, {nm}, lift {L}: none/mid15/rear10/rear20/rear30 in:',out)
    # check: rigid scaling. Ballast at height h0 directly under: s unchanged only if y same
    # pull at 36 in, sideways push
    for lb in (0,15,30):
        ms=robot(0,'both arms hanging bent (driving)',bal(lb,'middle, ahead of lift')); o,M,c=tips(ms)
        print('ballast',lb,{k:round(M*G*o[k][1]/914/4.448) for k in o},'lb push at 36 in tips it')
