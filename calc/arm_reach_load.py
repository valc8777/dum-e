"""Payload by direction. Straight arm, glove on, load at the pads. Limits: swing 96 (two motors), sideways 48, upper-arm twist 13.5, elbow 48; all day 60 / 30 / 9 / 30.
az = degrees out from straight ahead; h = degrees above level. Roll chosen best."""
import arm_system as A, arm_masses as AM
from math import *
ms=A.ALL+[AM.GLOVE[1:4]]; one=[(1.0,1,A.L)]
def pay(q,c):
    a=A.torq(ms,q); b=A.torq(one,q); r=99
    for i in range(4):
        if abs(a[i])>c[i]: return -1
        if abs(b[i])>1e-6: r=min(r,((c[i]*(1 if b[i]>0 else -1))-a[i])/b[i]/.45359)
    return r
short=(96,48,13.5,48); day=(60,30,9,30)
if __name__=='__main__':
    for nm,c1 in(('one sideways motor',48),('two',96)):
        print(nm,'(short/all day lb)')
        for az in (0,30,45,60,75,90):
            o=[]
            for h in (-60,-30,-15,0,15,30):
                x=sin(radians(az))*cos(radians(h)); y=cos(radians(az))*cos(radians(h)); z=sin(radians(h)); s=degrees(acos(x)); w=degrees(atan2(-z,y))
                b=[max(pay((w,s,r,.001),(c[0],c1*c[1]/48,c[2],c[3])) for r in range(-120,121,5)) for c in (short,day)]
                o.append(f'{h:+d}: {b[0]:.1f}/{b[1]:.1f} (w{w:.0f} s{s:.0f})')
            print(' ',az,' | '.join(o))
    for w in (0,20,30,45,60,90): print('level, straight out to the side, 6 lb, swing joint at',w,[round(x,1) for x in A.torq(ms+[(2.72,1,A.L)],(w,0,0,0))],'payload',round(max(pay((w,0,r,.001),short) for r in range(-120,121,5)),1))
