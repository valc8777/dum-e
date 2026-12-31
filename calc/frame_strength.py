#!/usr/bin/env python3
"""Rough strength check of DUM-E's metal frame (see frame.py): rails as beams, plates as stiff bars.
Calculated only. Assumes joints that don't slip and says how much each joint must hold.
N, mm. Run: python3 calc/frame_strength.py   Self-test: --check
"""
import math
import sys

E, SHEAR = 70000.0, 26000.0
G = 9.81
# section: area, I about the flat axis, I about the upright axis, torsion J, distance to the outer fibre
RAIL = (185.0, 7420.0, 7420.0, 1500.0, 10.0)      # 20 x 20 slot rail, Misumi HFS5-2020; twist is a guess
PANEL = (190.0, 25300.0, 357.0, 1300.0, 20.0)     # 40 mm strip of a 4.75 mm plate
THIN = (127.0, 17000.0, 107.0, 400.0, 20.0)       # 40 mm strip of a 3.18 mm plate
SHEET = (285.0, 536.0, 85500.0, 2000.0, 2.4)      # 60 mm strip of a 4.75 mm plate, lying flat
STIFF = (3000.0, 4e6, 4e6, 4e6, 1.0)              # lift post, wheel box, axle

class Frame:
    def __init__(self):
        self.nodes, self.members, self.loads, self.fixed = [], [], {}, set()

    def n(self, *p):
        p = tuple(float(v) for v in p)
        for i, q in enumerate(self.nodes):
            if math.dist(p, q) < 1e-6:
                return i
        self.nodes.append(p)
        return len(self.nodes) - 1

    def run(self, name, sec, *pts):
        ids = [self.n(*p) for p in pts]
        for a, b in zip(ids, ids[1:]):
            self.members.append((name, sec, a, b, (a == ids[0], b == ids[-1])))

    def load(self, p, fx=0, fy=0, fz=0, mx=0, my=0, mz=0):
        i = self.n(*p)
        old = self.loads.get(i, [0.0] * 6)
        self.loads[i] = [a + b for a, b in zip(old, (fx, fy, fz, mx, my, mz))]

    def hold(self, p, axes):
        self.fixed |= {6 * self.n(*p) + 'xyzuvw'.index(a) for a in axes}

    def solve(self):
        size = 6 * len(self.nodes)
        K = [[0.0] * size for _ in range(size)]
        parts = []
        for name, sec, a, b, joint in self.members:
            k, T, L = stiffness(self.nodes[a], self.nodes[b], sec)
            dof = [6 * a + i for i in range(6)] + [6 * b + i for i in range(6)]
            kt = [[sum(k[i][m] * T[m][j] for m in range(12)) for j in range(12)] for i in range(12)]
            kg = [[sum(T[m][i] * kt[m][j] for m in range(12)) for j in range(12)] for i in range(12)]
            for i in range(12):
                for j in range(12):
                    K[dof[i]][dof[j]] += kg[i][j]
            parts.append((name, sec, dof, kt, joint))
        f = [0.0] * size
        for i, v in self.loads.items():
            f[6 * i:6 * i + 6] = v
        free = [i for i in range(size) if i not in self.fixed]
        u = [0.0] * size
        for i, v in zip(free, cholesky([[K[i][j] for j in free] for i in free], [f[i] for i in free])):
            u[i] = v
        react = {i: sum(K[i][j] * u[j] for j in range(size)) - f[i] for i in self.fixed}
        ends = [(name, sec, [sum(kt[i][j] * u[dof[j]] for j in range(12)) for i in range(12)], joint)
                for name, sec, dof, kt, joint in parts]
        return u, react, ends

def stiffness(p, q, sec):
    A, Iy, Iz, J, _ = sec
    L = math.dist(p, q)
    x = [(b - a) / L for a, b in zip(p, q)]
    up = (0, 0, 1) if abs(x[2]) < .9 else (0, 1, 0)
    y = [up[1] * x[2] - up[2] * x[1], up[2] * x[0] - up[0] * x[2], up[0] * x[1] - up[1] * x[0]]
    s = math.hypot(*y)
    y = [v / s for v in y]
    z = [x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0]]
    k = [[0.0] * 12 for _ in range(12)]
    def put(i, j, v):
        k[i][j] = k[j][i] = v
    for d, v in ((0, E * A / L), (3, SHEAR * J / L)):
        put(d, d, v); put(d + 6, d + 6, v); put(d, d + 6, -v)
    for w, r, I, g in ((1, 5, Iz, 1), (2, 4, Iy, -1)):
        a, b, c, e = 12 * E * I / L**3, 6 * E * I / L**2 * g, 4 * E * I / L, 2 * E * I / L
        put(w, w, a); put(w + 6, w + 6, a); put(w, w + 6, -a)
        put(w, r, b); put(w, r + 6, b); put(w + 6, r, -b); put(w + 6, r + 6, -b)
        put(r, r, c); put(r + 6, r + 6, c); put(r, r + 6, e)
    T = [[0.0] * 12 for _ in range(12)]
    for b in range(4):
        for i, row in enumerate((x, y, z)):
            for j in range(3):
                T[3 * b + i][3 * b + j] = row[j]
    return k, T, L

def cholesky(A, f):
    n = len(f)
    C = [None] * n
    first = [next(j for j in range(i + 1) if A[i][j] != 0) for i in range(n)]
    for i in range(n):
        r = A[i][:i + 1]
        for j in range(first[i], i):
            s = max(first[i], first[j])
            r[j] = (r[j] - sum(map(lambda a, b: a * b, r[s:j], C[j][s:j]))) / C[j][j]
        d = r[i] - sum(v * v for v in r[first[i]:i])
        if d <= 0:
            raise ValueError('the frame is not held firmly')
        r[i] = math.sqrt(d)
        C[i] = r
    y = []
    for i in range(n):
        y.append((f[i] - sum(C[i][j] * y[j] for j in range(first[i], i))) / C[i][i])
    for i in reversed(range(n)):
        y[i] /= C[i][i]
        for j in range(first[i], i):
            y[j] -= C[i][j] * y[i]
    return y

U, W, C = 180, 70, 200     # middle of the upper rails, lower rails, clamp

def build(swivel=(0, 35)):
    """swivel: where the front wheels touch the floor, sideways and forward of their pivot"""
    f = Frame()
    for s in (1, -1):
        f.run('long upper', RAIL, *[(s * 65, y, U) for y in (-320, -300, -200, -130, -115, -10, 94, 140, 166, 215)])
        f.run('side', RAIL, *[(s * 271, y, U) for y in (-200, -130, 0, 140)])
        f.run('front cross', RAIL, (s * 65, -300, U), (s * 165, -300, U))
        f.run('swivel cross', RAIL, *[(s * x, -200, U) for x in (65, 165, 271)])
        f.run('middle cross', RAIL, *[(s * x, 140, U) for x in (65, 216, 271)])
        f.run('wheel box top', RAIL, *[(s * 216, y, U) for y in (140, 215, 300)])
        f.run('long lower', RAIL, *[(s * 65, y, W) for y in (-130, -115, -10, 60, 140, 215)])
        for x, y in ((65, -130), (271, -130), (65, 215)):
            f.run('upright', RAIL, (s * x, y, W), (s * x, y, U))
        # flat plates that lock the two levels together beside the lift
        f.run('lift side', PANEL, (s * 65, -10, W), (s * 65, -10, U), (s * 65, 140, W), (s * 65, 140, U), (s * 65, -10, W))
        # lift floor: the motor box is stiff, the 17 mm of plate between it and the rail is not
        f.run('lift side', PANEL, (s * 65, -115, W), (s * 65, -115, U), (s * 65, -10, W), (s * 65, -115, W))
        f.run('lift side', PANEL, (s * 65, -115, U), (s * 65, -10, U))
        for y in (-10, 60, 140):
            f.run('box', STIFF, (0, 130, 60), (s * 48, y, 60))
            f.run('lift floor', (332.0, 625.0, 135600.0, 2300.0, 2.4), (s * 48, y, 60), (s * 65, y, W))
        f.run('low side', RAIL, (s * 216, -130, W), (s * 216, 0, W), (s * 216, 170, W))
        f.run('wheel plates', STIFF, (s * 216, 170, W), (s * 216, 250, 75))
        # wheel box: two plates, the rails between them and the axle
        for a in ((215, U), (300, U), (215, W), (300, W)):
            f.run('wheel plates', STIFF, (s * 216, 250, 75), (s * 216, *a))
        f.run('axle', STIFF, (s * 216, 250, 75), (s * 256, 250, 75), (s * 256, 250, 0))
        # swivel wheel under its plate
        f.run('swivel plate', (520.0, 978.0, 524000.0, 3600.0, 2.4), (s * 165, -300, U), (s * 165, -255, U), (s * 165, -200, U))
        for y in (-300, -200):
            f.run('swivel plate', SHEET, (s * 65, y, U), (s * 165, y, U))
        f.run('fork', STIFF, (s * 165, -255, U), (s * 165 + swivel[0], -255 - swivel[1], 0))
        f.run('clamp', RAIL, (0, 94, C), (s * 65, 94, C))
        f.run('clamp bolt', STIFF, (s * 65, 94, C), (s * 65, 94, U))
    for y, z in ((215, U), (215, W)):
        f.run('rear cross', RAIL, *[(x, y, z) for x in (-216, -65, 65, 216)])
    for a, b in ((-216, -65), (-65, 65), (65, 216)):
        f.run('rear tie', THIN, (a, 215, W), (b, 215, U))
        f.run('rear tie', THIN, (a, 215, U), (b, 215, W))
    f.run('front lower cross', RAIL, *[(x, -130, W) for x in (-271, -216, -65, 65, 216, 271)])
    f.run('nose cross', RAIL, (-65, -320, U), (65, -320, U))
    f.run('post', STIFF, (0, 130, 60), (0, 130, C), (0, 130, 807))
    f.run('clamp face', (400.0, 100.0, 100.0, 100.0, 1.0), (0, 130, C), (0, 94, C))
    return f

def wheels(f, swivel=(0, 35), lifted=None):
    for s in (1, -1):
        f.hold((s * 256, 250, 0), 'zy' if s < 0 else 'xzy')
        if lifted != s:
            f.hold((s * 165 + swivel[0], -255 - swivel[1], 0), 'z')

def weight(f, arm_kg, tray_kg, k):
    """arm_kg: everything the lift carries plus the lift itself"""
    f.load((0, 130, 60), fz=-arm_kg * G * k)
    for s in (1, -1):
        f.load((s * 65, 215, U), fz=-1.5 * G * k)         # battery
        f.load((s * 65, -10, W), fz=-.65 * G * k)         # electronics
        f.load((s * 65, -200, U), fz=-(tray_kg / 2 + 1.0) * G * k)
        f.load((s * 271, 0, U), fz=-2.0 * G * k)          # covers, bumper, frame

ONE, TWO = 14.5, 21.0       # kg on the lift with one or two arms, lift included, bottle in hand

def cases():
    def case(name, arm, tray, k, mx=0, my=0, swivel=(0, 35), lifted=None, bump=0, grips=False):
        f = build(swivel)
        if grips:
            for s in (1, -1):
                f.hold((s * 271, 0, U), 'xyz')
            f.hold((0, 130, 807), 'y')
            f.load((256, 250, 0), fz=-.9 * G * k); f.load((-256, 250, 0), fz=-.9 * G * k)
        else:
            wheels(f, swivel, lifted)
        weight(f, arm, tray, k)
        f.load((0, 130, 807), mx=mx * 1000, my=my * 1000)
        if bump:
            f.load((165 + swivel[0], -255 - swivel[1], 0), fy=bump)
        return name, f
    yield case('one arm stretched ahead with a full bottle, jolt', ONE, 5, 1.2, mx=53)
    yield case('two arms, the 110 Nm asked of the lift, ahead', TWO, 5, 1.2, mx=110)
    yield case('two arms, 110 Nm to the side', TWO, 5, 1.2, my=110, swivel=(35, 0))
    yield case('one swivel wheel hanging over a dip', ONE, 9, 1.5, lifted=1)
    yield case('swivel wheel hits a threshold with 67 lb', ONE, 9, 1.0, bump=300, swivel=(0, -35))
    yield case('lifted by the two hand grips, jerked', ONE, 0, 2.0, grips=True)

def report(f):
    u, react, ends = f.solve()
    rows = {}
    for name, sec, q, joint in ends:
        if sec is not RAIL:
            continue
        for e in (0, 6):
            N, Vy, Vz, T, My, Mz = q[e:e + 6]
            stress = abs(N) / sec[0] + (abs(My) + abs(Mz)) * sec[4] / sec[1]
            m = math.hypot(T, My, Mz) / 1000 * joint[e // 6]     # only a rail's own ends are bolted joints
            old = rows.get(name, (0, 0, 0, 0))
            rows[name] = (max(old[0], stress), max(old[1], m), max(old[2], math.hypot(N, Vy, Vz)), max(old[3], abs(T) / 1000))
    top = f.n(0, 130, 807)
    tilt = math.degrees(math.hypot(u[6 * top + 3], u[6 * top + 4]))
    lift = {f.nodes[i // 6][:2]: v for i, v in react.items() if i % 6 == 2}
    return rows, tilt, lift, math.hypot(*u[6 * top:6 * top + 3])

def check():
    # a 1000 mm cantilever with 10 N on its end, along each axis: F L^3 / 3 E I
    for d in ((1000, 0, 0), (0, 1000, 0)):
        f = Frame(); f.run('b', RAIL, (0, 0, 0), tuple(v / 3 for v in d), d)
        f.hold((0, 0, 0), 'xyzuvw'); f.load(d, fz=-10)
        u, r, ends = f.solve()
        want = -10 * 1000**3 / (3 * E * RAIL[1])
        assert abs(u[6 * f.n(*d) + 2] / want - 1) < 1e-6, u
        assert abs(max(abs(v) for v in ends[0][2][4:6]) - 10000) < 1e-3
        assert abs(r[2] - 10) < 1e-6
    # every case: the floor carries exactly the load
    for name, f in cases():
        down = -sum(v[2] for v in f.loads.values())
        held = sum(v for i, v in f.solve()[1].items() if i % 6 == 2)
        assert abs(down - held) < 1e-3 * down, (name, down, held)
    print('frame_strength.py: all checks passed')

if __name__ == '__main__':
    if '--check' in sys.argv[1:]:
        check()
        sys.exit()
    for name, f in cases():
        rows, tilt, lift, move = report(f)
        worst = max(rows.items(), key=lambda r: r[1][0])
        joint = max(rows.items(), key=lambda r: r[1][1])
        pull = max(rows.items(), key=lambda r: r[1][2])
        print(f'{name}\n  worst rail: {worst[0]} {worst[1][0]:.0f} MPa; most bending at a joint: {joint[0]} {joint[1][1]:.1f} Nm; '
              f'most force: {pull[0]} {pull[1][2]:.0f} N\n  arm shoulder moves {move:.1f} mm, tilts {tilt:.2f} deg; floor carries, N: '
              + ', '.join(f'({x:.0f},{y:.0f}) {v:.0f}' for (x, y), v in lift.items()))
        if '-v' in sys.argv:
            for n, r in sorted(rows.items(), key=lambda r: -r[1][0]):
                print(f'    {n:18} {r[0]:4.0f} MPa {r[1]:5.1f} Nm {r[2]:5.0f} N twist {r[3]:.1f} Nm')
