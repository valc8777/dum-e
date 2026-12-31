"""Sudden shove (mph of the whole robot) that carries it over, by energy, no impact loss. The honest test of the feet."""
from fold2 import *
def feet(g): return [(45,-320,g),(271,-190,g),(216,308,g)]
def v(ms,F=()):
    M,c=model(ms); g={(s*x,y):h for x,y,h in F for s in (1,-1)}; o={}
    def edge(G):
        r={}
        for a,q in hull(WH+list(G)):
            ex,ey=q[0]-a[0],q[1]-a[1];l=hypot(ex,ey);s=((c[0]-a[0])*-ey+(c[1]-a[1])*ex)/l; z=(G.get(a,0)+G.get(q,0))/2
            n='side' if abs(ey)>abs(ex) else 'back' if ex<0 else 'ahead'
            r[n]=min(r.get(n,9e9),0 if s<0 else sqrt(max(0,2*9.81*(hypot(s,c[2]-z)-c[2])/1000))*2.237)
        return r
    w=edge({}); f=edge(g) if g else w
    return {k:round(max(w[k],f.get(k,0)),1) for k in w}     # going over needs the higher of the two humps
b=bal(20,-222,98)
for p in ('driving, both arms bent, empty','one out to side 4.7, other bent','both ahead, 4.7 lb each','one back EMPTY','WAIST 90, both out over side, 4.7 each'):
    f=POSES.get(p) or (lambda L:lifted(L)+arm(1,L,BK)+bent(-1,L))
    for L in (0,640):
        m=BASE+f(L); print(f'{p:40} L{L:4}'); 
        for n,ms,F in (('now',m,()),('20 lb',m+b,()),('feet 18',m,feet(18)),('feet 10',m,feet(10)),('feet 10 + 20 lb',m+b,feet(10))): print('     ',n,v(ms,F))
