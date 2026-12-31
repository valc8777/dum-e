"""Anti-tip feet: tip angle with six feet that hang GAP mm off the floor, against ballast. Quasi-static."""
from tipping import *
from math import *
GAP=18
FEET=[(45,-320),(271,-190),(216,300)]
def edges(pts):   # convex hull, anticlockwise
    pts=sorted(set(pts)); 
    def half(p):
        h=[]
        for q in p:
            while len(h)>1 and (h[-1][0]-h[-2][0])*(q[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(q[0]-h[-2][0])<=0: h.pop()
            h.append(q)
        return h[:-1]
    h=half(pts)+half(pts[::-1]); return list(zip(h,h[1:]+h[:1]))
WH=[(130,-220),(-130,-220),(256,250),(-256,250)]
ALL=WH+[(s*x,y) for x,y in FEET for s in (1,-1)]
def low(c,pts):
    r=[]
    for p,q in edges(pts):
        ex,ey=q[0]-p[0],q[1]-p[1]; l=hypot(ex,ey); s=((c[0]-p[0])*-ey+(c[1]-p[1])*ex)/l
        z=sum(0 if v in WH else GAP for v in (p,q))/2; r.append(degrees(atan2(s,c[2]-z)))
    return min(r)
def lean():      # tilt needed before a foot touches, about each wheel edge
    for f in FEET:
        d=max(-((f[0]-p[0])*-(q[1]-p[1])+(f[1]-p[1])*(q[0]-p[0]))/hypot(q[0]-p[0],q[1]-p[1]) for p,q in edges(WH)); print('foot',f,'touches after',round(degrees(atan(GAP/d)),1),'deg')
if __name__=='__main__':
    lean()
    for p in POSES:
        for L in (0,640):
            r=[]
            for lb in (0,15):
                M,c=tot(robot(L,p,bal(lb,'middle, ahead of lift'))); r+=[low(c,WH),low(c,ALL)]
            print(f'{p:38} lift {L:3}: wheels {r[0]:.0f}, +feet {r[1]:.0f}, +15 lb {r[2]:.0f}, both {r[3]:.0f}')
    M,c=tot(robot(0,'both ahead, 4.7 lb each')); assert abs(low(c,WH)-worst(robot(0,'both ahead, 4.7 lb each'))[0])<1e-6
    # reach caps with feet: tip angle >= 15 deg with feet AND >= 8 on wheels alone
