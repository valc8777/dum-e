"""ONE shared weight list for each arm (both arms are the same, mirrored). Every DUM-E script should import this.
(name, kg, link, metres along link, where the number comes from). link 0 = upper arm from the shoulder joint, 1 = forearm from the elbow, 0.606 m further on."""
LIST=[
('twist housing, present twist motor, lock',1.11,0,.085,'arm_twist.part 0.90 + lock with coils, lever 0.21 (lock_design.py); add 0.285 for the bigger twist motor'),
('upper arm, elbow motor',1.431,0,.364,'t_upper.part, place from fold2.py'),
('elbow lock with coils, lever and soft boot, over the old one',.25,0,.565,'arm_system, guess'),
('forearm with twist motor and worm',.80,1,.233,'arms.md, light arm'),
('forearm end with nod motor and worm',.55,1,.438,'arms.md'),
('wrist changer',.23,1,.556,'arms.md'),
('wrist camera',.105,1,.551,'arms.md'),
('hand',.76,1,.620,'arms.md'),
]
BASE_KG=2.05       # t_base.part 1.80 plus sideways lock with coils and lever 0.25; add 0.80 for the second sideways motor (--full)
BEAM_EXTRA_KG=3.10 # both arms: second swing motor 2 x 0.628 (maker), 4 gears 0.80, brackets 0.45, locks with coils and levers 0.60: t_beam.part
ELBOW=.606; LOAD_M=.701
GLOVE=('glove, wet jobs only',.11,1,.596,'arms.md')   # not in LIST
if __name__=='__main__':
    LB=.45359237
    for n,m,k,d,s in LIST: print(f'{n:42}{m/LB:5.1f} lb  {(d+(ELBOW if k else 0))/.0254:5.1f} in from shoulder  ({s})')
    t=sum(m for _,m,*_ in LIST); print(f'moving arm {t/LB:.1f} lb, base {BASE_KG/LB:.1f} lb, one arm {(t+BASE_KG)/LB:.1f} lb; level and straight {sum(m*(d+(ELBOW if k else 0)) for _,m,k,d,_ in LIST)*9.81:.1f} Nm')
