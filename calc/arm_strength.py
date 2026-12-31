"""Rough stress checks for the gas-spring parts and the locks. Simple beam and gear-tooth formulas; no fatigue, no shock factor."""
from math import *
F1=570*1.35; F2=770*1.35       # N, fully compressed springs
def tooth(T,rp,m,b,Y=.42): return T/rp/(b*m*Y)      # Nm, mm -> use N, mm
P=lambda n,s,y: print(f'{n:62} {s:5.0f} MPa, material yield {y}: {y/s:.1f}x')
P('swing gears, spring only 27 Nm, module 1.5, 8 mm wide',27e3/63.75/(8*1.5*.42),650)
P('swing gears, 12 lb level straight and lock shut, minus minus spring',(32.4+5.44*9.81*1.307-26)*1e3/63.75/(8*1.5*.42),650)
P('swing gears, 3x shock on that',3*(32.4+5.44*9.81*1.307-26)*1e3/63.75/(8*1.5*.42),650)
b=lambda M,d:32*M/(pi*d**3)
P('sideways pin 10 mm, spring 21 mm out',b(F2*21,10),900); P('same pin 12 mm',b(F2*21,12),900)
P('sideways lug plate 4.5 x 26, spring 14.7 mm to one side',F2*14.7/(26*4.5**2/6)+F2/(26*4.5)+F2*30/186*105/(4.5*26**2/6),435)
P('same plate, 8 mm where it can be',F2*16.5/(26*8**2/6)+F2/(26*8)+F2*30/186*105/(8*26**2/6),435)
P('swing crank pin 10 mm, spring 14 mm off the gear',b(F1*14,10),900)
print('level straight arm + 12 lb at the shoulder:',round(32.4+5.44*9.81*1.307),'Nm; lock holds one tooth block')
print('locks and gears, one tooth carrying everything; hardened alloy steel, yield 1000 MPa assumed')
W12=5.443*9.81
for n,T,rp,m,b_ in (('swing gear mesh, 9.5 mm wide, 12 lb full stretch',32.4+W12*1.307-26,63.75,1.5,9.5),('sideways lock ring, module 1, 106 teeth, 15 mm wide, 12 lb full stretch',32.4+W12*1.307-25,53,1,15),('upper-arm twist lock, 12 lb with forearm out sideways, 12 mm wide',10.6+W12*.701,53,1,12),('elbow lock, module 1, 90 teeth, 12 mm wide, 12 lb',10.6+W12*.701,45,1,12)):
    x=tooth(T*1e3,rp,m,b_); print(f'  {n:80}{T:4.0f} Nm {x:5.0f} MPa still {1000/x:.1f}x, 3x shock {1000/x/3:.1f}x')
