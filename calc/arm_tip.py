"""Tipping with the final weights; base from fold2.py plus tools, base, battery parts by their own reports (places rough)."""
import fold2 as f, arm_masses as AM
from math import *
LB=f.LB
A=[(m,k,d) for _,m,k,d,_ in AM.LIST]
base=[b for b in f.BASE if b[0] not in('battery','rack','spare hands')]+[('battery',3.9,167,-47,131),('converters',1.52,0,-210,112),('tool boxes',3.1,0,330,190)]
def liftd(L,t=0): return f.lifted(L,t)+[('springs',AM.BEAM_EXTRA_KG,0,310,832+L+22-60)]
def arm(s,L,q,load=0,side=0):   # q=(upper angle below level, forearm angle below level) in a vertical plane, ahead or to its own side
    S=(s*212,260,867+22+L); a,b=map(radians,q); o=[('base',AM.BASE_KG,s*150,260,867+22+L)]
    for m,k,d in A+([(load,1,.701)] if load else []):
        h=(d*cos(a) if k==0 else .606*cos(a)+d*cos(b))*1000; v=(d*sin(a) if k==0 else .606*sin(a)+d*sin(b))*1000
        o.append(('m',m,S[0]+(s*h if side else 0),S[1]-(0 if side else h),S[2]-v))
    return o
M,c=f.model(base+liftd(200)+arm(1,200,(90,0))+arm(-1,200,(90,0))); print('robot',round(M/LB,1),'lb by this list, centre',[round(x) for x in c])
P={'driving, empty':lambda L:arm(1,L,(90,0))+arm(-1,L,(90,0)),'6 lb each, both full stretch ahead':lambda L:arm(1,L,(0,0),6*LB)+arm(-1,L,(0,0),6*LB),'6 lb one arm full stretch side':lambda L:arm(1,L,(0,0),6*LB,1)+arm(-1,L,(90,0)),
'12 lb ahead 31 in, one arm':lambda L:arm(1,L,(29,-67),12*LB)+arm(-1,L,(90,0)),'12 lb side 31 in, one arm':lambda L:arm(1,L,(29,-67),12*LB,1)+arm(-1,L,(90,0)),'12 lb each ahead 31 in':lambda L:arm(1,L,(29,-67),12*LB)+arm(-1,L,(29,-67),12*LB)}
FE=[(45,-320,18),(271,-190,18),(216,300,18)]
for p,g in P.items(): print(f'{p:38}',[f'{f.tips(base+liftd(L)+g(L))[0][0]:.1f} {f.tips(base+liftd(L)+g(L))[0][1]}' for L in (0,320,640)],'with feet',[round(f.tips(base+liftd(L)+g(L),FE)[0][0],1) for L in (0,320,640)])
