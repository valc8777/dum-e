#!/usr/bin/env python3
"""How far the head can turn with its wires in a flat coil inside the round can.
mm. One flat ribbon of leads, as thick as the USB lead, wound tight on the drum at one end
of the turn and against the can's wall at the other. Calculated only; real wire needs more room."""
from math import pi, sqrt

def travel(length, room=45.5, drum=26.0, thick=3.5):
    k = length / (2 * pi)
    outer = (room - sqrt(room ** 2 - 2 * thick * k)) / thick   # turns, lying against the wall
    inner = (sqrt(drum ** 2 + 2 * thick * k) - drum) / thick   # turns, wound on the drum
    return outer, inner, (inner - outer) * 360

if __name__ == '__main__':
    print('wire mm  turns out/in  head can turn (needs 240 degrees)')
    for length in (420, 480, 560, 640):
        o, i, deg = travel(length)
        print(f'{length:7}  {o:.2f} / {i:.2f}   {deg:.0f}')
    print(f'tightest bend, USB lead: {(26 + 3.5 / 2) / 3.5:.1f} x its thickness (7.5 or more wanted)')
