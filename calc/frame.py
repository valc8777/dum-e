#!/usr/bin/env python3
"""DUM-E's inner metal frame: every rail and plate as a box, so one list gives the
3D parts, the cut list, the weight and an overlap check. mm; front is -Y, up is +Z.

  python3 calc/frame.py            cut list and weight
  python3 calc/frame.py --check    overlaps, joints that touch nothing, broken self-tests
  python3 calc/frame.py --write D  writes frame_rails.part.txt and frame_plates.part.txt into D
"""
import math
import sys

UP, LOW = (170, 190), (60, 80)     # the two levels of rail
RAILS, PLATES = [], []             # name, (x0, x1), (y0, y1), (z0, z1)

def rail(name, x, y, z, both=True):
    RAILS.append((name + (' R' if both else ''), x, y, z))
    if both:
        RAILS.append((name + ' L', (-x[1], -x[0]), y, z))

def plate(name, x, y, z, both=True):
    PLATES.append((name + (' R' if both else ''), x, y, z))
    if both:
        PLATES.append((name + ' L', (-x[1], -x[0]), y, z))

# Upper level
rail('long upper', (55, 75), (-330, 205), UP)
rail('side', (261, 281), (-230, 130), UP)
rail('front cross', (75, 245), (-310, -290), UP)
rail('swivel cross', (75, 261), (-210, -190), UP)
rail('middle cross', (80, 281), (130, 150), UP)
rail('wheel box top', (206, 226), (150, 310), UP)
rail('rear upper cross', (-201.25, 201.25), (205, 225), UP, False)
rail('battery hanger', (95.18, 115.18), (228.18, 310), UP)
rail('nose cross', (-55, 55), (-330, -310), UP, False)
# Lower level
rail('long lower', (55, 75), (-120, 205), LOW)
rail('front lower cross', (-281, 281), (-140, -120), LOW, False)
rail('rear lower cross', (-201.25, 201.25), (205, 225), LOW, False)
rail('low side', (206, 226), (-120, 180), LOW)
rail('wheel box end spacer', (206, 226), (290, 310), LOW)
# Uprights between the levels
rail('upright front', (55, 75), (-140, -120), (LOW[1], UP[0]))
rail('upright corner', (261, 281), (-140, -120), (LOW[1], UP[0]))
rail('upright rear', (55, 75), (205, 225), (LOW[1], UP[0]))
# Clamp round the lift post, above the long rails. The front bar is fixed to the lift and leaves
# with it: it sits on two pins and two hand levers lock it down (the lift's motor box could not pass it)
rail('clamp front', (-75, 75), (84, 104), (190, 210), False)
rail('clamp back', (-75, 75), (156, 176), (190, 210), False)

# Plates come in 3.18, 4.75 and 6.35 mm (SendCutSend, 5052 aluminum)
plate('lift side', (75, 79.75), (-119, 160), (60, 190))
plate('lift floor', (-80, 80), (-30, 165), (55.25, 60), False)
plate('rear tie', (-201.25, 201.25), (225, 228.18), (60, 190), False)
plate('swivel mount', (56, 245), (-315, -190), (165.25, 170))
plate('wheel outer', (226, 230.75), (160, 310), (50, 190))
plate('wheel inner', (201.25, 206), (160, 310), (50, 190))
plate('battery side', (92, 95.18), (232, 308), (57, 190))
plate('battery floor', (-92, 92), (232, 308), (56.82, 60), False)

KG_PER_MM = 0.50e-3                # 2020 rail, Misumi HFS5-2020: 0.50 kg a metre
ALU = 2.68e-6                      # kg per mm3
LB = 0.45359237

SPOTS = '''  frame lift_foot = place(origin: [0, 130 mm, 60 mm], z: [0, 0, -1], x: [1, 0, 0])
  frame drive_r = place(origin: [236 mm, 250 mm, 75 mm], z: [1, 0, 0], x: [0, 0, 1])
  frame drive_l = place(origin: [-236 mm, 250 mm, 75 mm], z: [-1, 0, 0], x: [0, 0, 1])
  frame swivel_r = place(origin: [165 mm, -255 mm, 165.1 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame swivel_l = place(origin: [-165 mm, -255 mm, 165.1 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame scanner_spot = place(origin: [0, -335 mm, 118 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame battery_spot = place(origin: [0, 270 mm, 60 mm], z: [0, 0, 1], x: [1, 0, 0])
'''

def length(b):
    return max(b[1][1] - b[1][0], b[2][1] - b[2][0], b[3][1] - b[3][0])

def volume(b):
    return math.prod(q[1] - q[0] for q in b[1:])

def overlap(a, b):
    """Least overlap of two boxes: above 0 they cut into each other, 0 they touch."""
    return min(min(p[1], q[1]) - max(p[0], q[0]) for p, q in zip(a[1:], b[1:]))

def touches(a, b):
    o = sorted(min(p[1], q[1]) - max(p[0], q[0]) for p, q in zip(a[1:], b[1:]))
    return abs(o[0]) < 1e-9 and o[1] > 2

def check(boxes):
    bad = [f'{a[0]} cuts {overlap(a, b):.1f} mm into {b[0]}'
           for i, a in enumerate(boxes) for b in boxes[:i] if overlap(a, b) > 1e-9]
    # everything must hang together as one piece
    seen, todo = {0}, [0]
    while todo:
        i = todo.pop()
        for j, b in enumerate(boxes):
            if j not in seen and touches(boxes[i], b):
                seen.add(j)
                todo.append(j)
    bad += [f'{b[0]} is loose' for j, b in enumerate(boxes) if j not in seen]
    return bad

def text(kind, boxes, mass, com, color, made, spots=''):
    out = ['partdown 3', f'part "{kind}" {{', '  material "6061-T6"', f'  color "{color}"',
           '  // Written by calc/frame.py: change the sizes there, not here',
           f'  mass {mass * 1000:.0f} g', f'  com [{com[0]:.0f} mm, {com[1]:.0f} mm, {com[2]:.0f} mm]', *made]
    for i, (name, x, y, z) in enumerate(boxes):
        out += [f'  // {name}',
                f'  sketch s{i} on xy({z[0]} mm) {{ r = rect({x[1] - x[0]} mm, {y[1] - y[0]} mm, center: [{(x[0] + x[1]) / 2} mm, {(y[0] + y[1]) / 2} mm]) }}',
                f'  b{i} = extrude(s{i}, {z[1] - z[0]} mm)']
    out += ['  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])', *spots.splitlines(), '}', '']
    return '\n'.join(out)

def weigh(boxes, kg):
    m = [kg(b) for b in boxes]
    t = sum(m)
    return t, [sum(w * (b[i][0] + b[i][1]) / 2 for w, b in zip(m, boxes)) / t for i in (1, 2, 3)]

HARDWARE = 1.15     # corner brackets, screws and nuts: a guess, 15 % on top of the metal

def plate_kg(b):
    return volume(b) * ALU * HARDWARE

def totals():
    r = weigh(RAILS, lambda b: length(b) * KG_PER_MM * HARDWARE)
    p = weigh(PLATES, plate_kg)
    return r, p

if __name__ == '__main__':
    arg = sys.argv[1:]
    bad = check(RAILS + PLATES)
    if '--check' in arg:
        assert overlap(('a', (0, 10), (0, 10), (0, 10)), ('b', (8, 20), (0, 10), (0, 10))) == 2
        assert touches(('a', (0, 10), (0, 10), (0, 10)), ('b', (10, 20), (0, 10), (0, 10)))
        assert check([('a', (0, 10), (0, 10), (0, 10)), ('b', (11, 20), (0, 10), (0, 10))]) == ['b is loose']
        print('\n'.join(bad) or 'no overlaps, all one piece')
        sys.exit(bool(bad))
    (rm, rc), (pm, pc) = totals()
    if '--write' in arg:
        d = arg[arg.index('--write') + 1]
        rail_kg = lambda b: length(b) * KG_PER_MM * HARDWARE
        fixed = [b for b in RAILS if b[0] != 'clamp front']
        bar = [b for b in RAILS if b[0] == 'clamp front']
        open(d + '/frame_rails.part.txt', 'w').write(text('Frame rails', fixed, *weigh(fixed, rail_kg), '#c3c8cc', ['  made by saw'], SPOTS))
        open(d + '/lift_bar.part.txt', 'w').write(text('Lift clamp bar', bar, *weigh(bar, rail_kg), '#e08a1e', ['  made by saw']))
        flat = [b for b in PLATES if not b[0].startswith('wheel')]   # those four are in drive_unit.part
        open(d + '/frame_plates.part.txt', 'w').write(text('Frame plates', flat, *weigh(flat, plate_kg), '#6f8fa8', ['  made by cut']))
        sys.exit()
    cut = {}
    for b in RAILS:
        cut.setdefault(length(b), []).append(b[0].removesuffix(' R').removesuffix(' L'))
    for n in sorted(cut, reverse=True):
        print(f'{len(cut[n])} x {n} mm ({n / 25.4:.1f} in): ' + ', '.join(sorted(set(cut[n]))))
    print(f'{len(RAILS)} rails, {sum(map(length, RAILS)) / 1000:.2f} m, {rm / LB:.1f} lb; {len(PLATES)} plates, {pm / LB:.1f} lb; together {(rm + pm) / LB:.1f} lb')
