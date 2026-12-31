"""Hand drop after the motors die, arm in one vertical plane: swing (or second joint), elbow, wrist as a 3-link chain. Friction brakes ramp in per mayr B.8981."""
from power_brake import *
def chain(ms,ang,K,Tb,tim,t_end=.35,dt=4e-5,det=.005,lens=(.606,.496)):
    """ang: absolute angle of upper arm, forearm, hand from level-ahead, + is up. Tb: brake torque per joint; tim: (t11,t1) per joint, s"""
    b=[]                                    # each mass as coefficients on the 3 links
    for m,k,d in ms: b.append((m,(d,0,0)) if k==0 else (m,(.606,min(d,.496),max(0,d-.496))))
    M0=[[sum(m*c[i]*c[j] for m,c in b) for j in range(3)] for i in range(3)]; g1=[sum(m*c[i] for m,c in b)*G for i in range(3)]
    for i in range(3): M0[i][i]+=1e-4
    a=list(map(radians,ang)); v=[0,0,0]; h=lambda:.606*sin(a[0])+.496*sin(a[1])+.165*sin(a[2]); h0=h(); low=h0; t=0
    while t<t_end:
        j=(v[0],v[1]-v[0],v[2]-v[1]); br=[]
        for i in range(3):
            t11,t1=tim[i]; f=0 if t<det+t11 else min(1,(t-det-t11)/(t1-t11)); br.append(Tb[i]*f/max(abs(j[i]),.002))
        sp=K*cos(a[0]); Q=[sp,0,0]; c=br; C=[[c[0]+c[1],-c[1],0],[-c[1],c[1]+c[2],-c[2]],[0,-c[2],c[2]]]   # friction taken implicitly so stiff brakes stay stable
        A=[[M0[i][k]*cos(a[i]-a[k]) for k in range(3)] for i in range(3)]
        R=[Q[i]-g1[i]*cos(a[i])-sum(M0[i][k]*sin(a[i]-a[k])*v[k]**2 for k in range(3)) for i in range(3)]
        R=[R[i]-sum(C[i][k]*v[k] for k in range(3)) for i in range(3)]; A=[[A[i][k]+dt*C[i][k] for k in range(3)] for i in range(3)]
        for i in range(3):
            for r in range(i+1,3):
                q=A[r][i]/A[i][i]; A[r]=[x-q*y for x,y in zip(A[r],A[i])]; R[r]-=q*R[i]
        x=[0]*3
        for i in (2,1,0): x[i]=(R[i]-sum(A[i][k]*x[k] for k in range(i+1,3)))/A[i][i]
        for i in range(3): v[i]+=x[i]*dt; a[i]+=v[i]*dt
        low=min(low,h()); t+=dt
        if Tb[2] and t>det+max(T[1] for T in tim)+.01 and max(map(abs,v))<.02: break
    return (h0-low)*1000,t
if __name__=='__main__':
    
    dc=((.020,.030),(.014,.020),(.010,.020)); slow=((.060,.080),(.050,.065),(.050,.065)); mk=((.015,.06),)*3; ato=((.05,.10),)*3
    P={'front: 12 lb, upper arm hanging, forearm level':((-87,1,1),8.5,12),'front: 12 lb, reaching up':((-60,55,40),8.5,12),
       'side or front level straight, 1.9 lb':((0,0,0),8.5,1.9),'side, no spring, 0.3 lb, level':((0,0,0),0,0.3),'side, no spring, 12 lb, forearm level':((-88,0,0),0,12)}
    for n,(ang,K,lb) in P.items():
        ms=NEW+[HAND,(lb*LB,1,L)]
        a=list(map(radians,ang)); X=lambda m,k,d:.606*cos(a[0])+min(d,.496)*cos(a[1])+max(0,d-.496)*cos(a[2]) if k else d*cos(a[0])
        T0=sum(m*X(m,k,d) for m,k,d in ms)*G; T1=sum(m*(X(m,k,d)-.606*cos(a[0])) for m,k,d in ms if k)*G; T2=sum(m*max(0,d-.496)*cos(a[2]) for m,k,d in ms if k)*G
        print(f'{n}: load on shoulder {T0:.0f} (after spring {T0-K*cos(a[0]):.0f}), elbow {T1:.0f}, wrist {T2:.1f} Nm; hand {X(0,1,L)/IN:.0f} in out')
        sh=(91.5 if K else 72)
        for nm,tb,tm in (('as chosen',(sh,68,14),dc),('wrist motor without a brake',(sh,68,0),dc),('all brakes hot, 20 % weaker',(sh*.8,68*.8,14*.8),dc),('coils switched the slow way (plain diode)',(sh,68,14),slow),('60 ms brakes (Miki BXR-LE)',(sh,68,14),mk),('100 ms brakes (ATO)',(sh,68,14),ato)):
            d,t=chain(ms,ang,K,tb,tm); print(f'    {nm:42} {d:6.1f} mm = {d/25.4:.2f} in, stopped after {t*1000:.0f} ms')
    print('--- checks')
    ms=[(5,1,L)]; d,t=chain(ms,(0,0,0),0,(0,0,0),dc,t_end=.03); print('free fall 30 ms:',round(d,2),'mm; g t2/2 =',round(G*.03**2/2*1000,2))
    ms=[(1,1,L)]; Tb=30; td=.02; d,t=chain(ms,(0,0,0),0,(Tb,1e3,1e3),((td-1e-6,td),(0,1e-6),(0,1e-6)),det=0,dt=1e-5); R=.606+L; load=G*R; dd=G*td**2/2*(1+load/(Tb-load)); print('one hinge, 20 ms, 30 Nm brake: sim',round(d,2),'mm; formula',round(dd*1000,2))
    print('old 15 deg tooth, hand 26 / 50 in out:',[round(radians(15)*r,1) for r in (26,50)],'in')
    play=[('swing',.1/62+.1/18/10.2,1267),('second',.1/52+.08/23/8.7,1267),('twist',radians(.3),0),('elbow',.1/45+.1/31/7.5,661),('wrist',radians(.3),165)]
    for r in (1267,): print('gear and brake play at full stretch, mm:',{n:round(p*q,1) for n,p,q in play},'sum',round(sum(p*q for n,p,q in play)/25.4,2),'in; brake own play 1 deg / ratio adds',round(sum(radians(1)*q/n for q,n in ((1267,33.9),(661,48.75)))/25.4,2))
