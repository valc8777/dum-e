"""Tipping, battery hours, spring energy and gear stress with the new battery, brakes and springs. kg, mm, N."""
import fold2 as f
from math import *
LB=f.LB
old=[('b',2.5,169,-52,122)]
import arm_masses as AM
NEW=[(m,d+(.606 if k else 0)) for _,m,k,d,_ in AM.LIST]
def variant(new):   # old hand rack and spare hands left as they were; the tools worker's boxes add about 3 lb more
    base=list(f.BASE); seg=list(f.SEG); bj=f.BASEJ; extra=[]
    if new:
        base=[b for b in base if b[0]!='battery']+[('battery',3.9,167,-47,131),('converters',1.52,0,256,147)]
        seg=NEW; bj=AM.BASE_KG; extra=[('swing brakes+springs',AM.BEAM_EXTRA_KG,0,240)]
    return base,seg,bj,extra
for new in (0,1):
    base,f.SEG,f.BASEJ,extra=variant(new)
    def lifted(L,turn=0,_o=f.__dict__.setdefault('_lift',f.lifted)):
        return _o(L,turn)+[(n,m,*f.rot((x,y,832+L+f.WZ+80),turn)) for n,m,x,y in extra]
    f.lifted=lifted; _b=f.__dict__.setdefault('_bent',f.bent)
    def bent(side,L,turn=0): 
        if not new: return _b(side,L,turn)
        S=f.rot((side*212,260,867+f.WZ+L),turn); g=f.rot((0,-1,0),turn,(0,0)); o=[('base',f.BASEJ,*f.rot((side*150,260,867+f.WZ+L),turn))]
        for _,m,k,d,_s in AM.LIST: dy=d*1000 if k else 0; o.append(('arm',m,S[0]+g[0]*dy,S[1]+g[1]*dy,S[2]-(606 if k else d*1000)))
        return o
    f.bent=bent
    M,c=f.model(base+f.POSES['driving, both arms bent, empty'](200)); print('NEW' if new else 'OLD','weight',round(M/LB,1),'lb, centre',[round(v) for v in c])
    for p in f.POSES: print('  ',p,[f'{f.tips(base+f.POSES[p](L))[0][0]:.1f} {f.tips(base+f.POSES[p](L))[0][1]}' for L in (0,200,640)])
print('hours: 594 Wh x 0.90 usable;',{n:round(594*.9/w,2) for n,w in dict(counter=184-12+59+15,mixed=.5*246+.2*(91+59+15)+.1*(304+47)+.2*61,ten_amp=256).items()})
print('per-module amps at 36 V for 720 W and 1,080 W:',720/36/6,1080/36/6,'; at 33.6 V one module missing',round(1080/33.6/5,1))
k=55*175.127; e1,e2=.025,.065; print('spring LHL 1000A 12: k',round(k),'N/m, stored change',round(.5*k*(e2*e2-e1*e1),1),'J; needed 2K for 8.5 Nm = 17; peak force',round(k*e2),'N =',round(55*e2/.0254),'lb; solid at',round((139.7-64.1)),'mm; cam radius at level',round(8.5/(k*sqrt(e1**2+8.5*2/k))*1000,1),'mm')
for n,T,r1,z1,g2,m2,b2 in (('swing',91.5,61,13,24.4,1.25,10),('second',72,52,13,27,1,10),('elbow',68,45,13,29.5,1,10)):
    T*=1.75; F=T/r1*1000; T2=T*z1/r1; F2=T2/g2*1000
    print(n,'worst slip',round(T),'Nm; stage 1 module 2 x 10 mm:',round(F),'N,',round(F/(2*10*.26)),'MPa; stage 2:',round(F2),'N,',round(F2/(m2*b2*.245)),'MPa; module 1 x 8 single row would be',round(F/(1*8*.245)))
