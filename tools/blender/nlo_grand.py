"""Large-scale and curved parts for NLO landmarks: ring walls, ring roofs, bell gables, great doors.

Curved parts sit on a circle round the origin. Angle 0 is the front (-Y) and angles grow counter-clockwise seen from above.
"""
import math

from mathutils import Vector

from nlo_arch import Arch


def polar(r, deg, z=0.0):
    a = math.radians(deg)
    return Vector((r * math.sin(a), -r * math.cos(a), z))


class Grand(Arch):
    def arc(self, r0, r1, z0, z1, a0, a1, col, n=4, collide=False, top=None, cn=2, **kw):
        """A curved block. a0 and a1 may be (inner, outer) pairs, to end against a straight wall. top=(r0, r1) insets the top."""
        a0, a1 = (q if isinstance(q, tuple) else (q, q) for q in (a0, a1))
        t0, t1 = top or (r0, r1)

        def ring(m):
            out = []
            for i in range(m + 1):
                ai, ao = (a0[s] + (a1[s] - a0[s]) * i / m for s in (0, 1))
                out.append([polar(r0, ai, z0), polar(r1, ao, z0), polar(t1, ao, z1), polar(t0, ai, z1)])
            return out
        R = ring(n)
        faces = [[0, 1, 2, 3], [4 * n + i for i in (3, 2, 1, 0)]]
        for i in range(n):
            for u in range(4):
                v = (u + 1) % 4
                faces.append([4 * i + u, 4 * i + v, 4 * i + 4 + v, 4 * i + 4 + u])
        self.add([p for q in R for p in q], faces, col, **kw)
        if collide:
            C = ring(cn)
            for p, q in zip(C, C[1:]):
                self.solid(p + q)

    def ring_roof(self, r_in, r_ridge, r_out, z, h, a0, a1, col, rib=3.2, rr=0.5, th=0.8, orn=1.6, soffit="wood_dark", n=4, rafters=5):
        """Tiled gable roof that follows the circle."""
        def curve(t):
            return 0.55 * t + 0.45 * t * t

        def surf(side, a, t, dz=0.0):
            e = r_in if side < 0 else r_out
            return polar(e + (r_ridge - e) * t, a, z + h * curve(t) + dz)
        for side in (-1, 1):
            nt, verts, faces = 3, [], []
            for off in (0, -th):
                for j in range(nt + 1):
                    for i in range(n + 1):
                        verts.append(surf(side, a0 + (a1 - a0) * i / n, j / nt, off))
            w, half = n + 1, (n + 1) * (nt + 1)
            for j in range(nt):
                for i in range(n):
                    a = j * w + i
                    faces += [[a, a + 1, a + w + 1, a + w], [half + a, half + a + w, half + a + w + 1, half + a + 1]]
            rim = list(range(w)) + [j * w + n for j in range(1, nt + 1)] + [nt * w + i for i in range(n - 1, -1, -1)] + [j * w for j in range(nt - 1, 0, -1)]
            for a, b in zip(rim, rim[1:] + rim[:1]):
                faces.append([a, half + a, half + b, b])
            self.add(verts, faces, lambda p, m: soffit if m.z < -0.4 else col, tone=-0.12, jitter=0, group="Roof", ao=0.6)
            e = r_in if side < 0 else r_out
            m = max(2, round(math.radians(a1 - a0) * e / rib))
            sec = [(rr, -rr * 0.4), (rr * 0.55, rr * 0.85), (-rr * 0.55, rr * 0.85), (-rr, -rr * 0.4)]
            for i in range(m):
                a = a0 + (a1 - a0) * (i + 0.5) / m
                path = [surf(side, a, t, 0.1) for t in (-0.03, 0.33, 0.66, 0.97)]
                self.sweep(path, sec, col, light=[0.02, 0.16, 0.02, -0.1], tone=0.04, group="Roof")
            f = 0.3
            path = [surf(side, a0 + (a1 - a0) * i / n, 0.045, -th - 0.2) for i in range(n + 1)]
            self.sweep(path, [(-f, -f), (f, -f), (f, f), (-f, f)], "ink", light=[0, 0, 0, 0.1])
            for i in range(rafters):
                a = a0 + (a1 - a0) * (i + 0.5) / rafters
                self.beam(surf(side, a, 0.06, -th - 0.3), surf(side, a, 0.55, -th - 0.3), 0.6, 0.7, "wood_dark", ch=0)
            for i in range(2):  # collision, one convex slab per half bay and half slope
                p, q = (a0 + (a1 - a0) * (i + s) / 2 for s in (0, 1))
                for t0, t1 in ((-0.03, 0.5), (0.5, 1.0)):
                    self.solid([surf(side, a, t, d) for a in (p, q) for t in (t0, t1) for d in (rr * 0.5, -th)])
        ridge = [polar(r_ridge, a0 + (a1 - a0) * i / n, z + h + 0.2) for i in range(n + 1)]
        w = 0.5 * orn
        self.sweep(ridge, [(-w, -w * 0.7), (w, -w * 0.7), (w, w * 0.7), (-w, w * 0.7)], "ink", light=[0, 0, 0.16, 0])
        self.sweep([p + Vector((0, 0, w * 1.05)) for p in ridge], [(-w * 0.6, -w * 0.45), (w * 0.6, -w * 0.45), (w * 0.6, w * 0.45), (-w * 0.6, w * 0.45)],
                   "ink", light=[0.1, 0.1, 0.24, 0.1])

    def bell_gable(self, cx, y0, y1, z, hw, h, col, th=0.8, rib=2.8, rr=0.42, face=True, wall="plaster", edge=1.0, sink=1.0):
        """A roof with a soft bell-shaped front edge, running from the front y0 back to y1 (y1 > y0)."""
        def top(u):
            return z + h * (0.5 + 0.5 * math.cos(math.pi * u)) ** 0.8 + 0.16 * h * abs(u) ** 6
        n = 20
        us = [-1 + 2 * i / n for i in range(n + 1)]
        line = [(cx + hw * u, top(u)) for u in us]
        verts, faces = [], []
        for y in (y0, y1):
            verts += [(x, y, q) for x, q in line] + [(x, y, q - th) for x, q in line]
        m = n + 1
        for i in range(n):
            a, b = i, i + 1
            faces += [[a, b, 2 * m + b, 2 * m + a], [m + a, 3 * m + a, 3 * m + b, m + b], [a, m + a, m + b, b],
                      [2 * m + a, 2 * m + b, 3 * m + b, 3 * m + a]]
        faces += [[0, 2 * m, 3 * m, m], [n, m + n, 3 * m + n, 2 * m + n]]
        self.add(verts, faces, lambda p, q: "wood_dark" if q.z < -0.2 else col, tone=-0.1, jitter=0, group="Roof", ao=0.7)
        count = max(2, round((y1 - y0 - 1) / rib))
        sec = [(rr, -rr * 0.4), (rr * 0.55, rr * 0.85), (-rr * 0.55, rr * 0.85), (-rr, -rr * 0.4)]
        for i in range(count):
            y = y0 + 1 + (i + 0.5) * (y1 - y0 - 1) / count
            self.sweep([(x, y, q + 0.08) for x, q in line[::2]], sec, col, light=[0.02, 0.16, 0.02, -0.1], tone=0.04, group="Roof")
        e = edge
        path = [(x, y0 - 0.05, q - th * 0.4) for x, q in line]
        self.sweep(path, [(-e * 0.6, -e * 0.8), (e * 0.6, -e * 0.8), (e * 0.6, e * 0.8), (-e * 0.6, e * 0.8)], "ink", light=[0.05, 0.05, 0.2, 0.05])
        self.box((cx, (y0 + y1) / 2, top(0) + 0.45 * e), (1.5 * e, y1 - y0 + 0.6, 1.1 * e), "ink", ch=0.15)
        self.curl((cx, y0 - 0.3, top(0) + 0.6 * e), 1.5 * e, 1)
        self.box((cx + 0.15 * e, y0 - 0.3, top(0) + 1.65 * e), (0.3 * e, 0.4 * e, 0.9 * e), "ink", ch=0)  # stem of the gold bead
        self.lathe([(0, -0.95 * e), (0.4 * e, -0.55 * e), (0.55 * e, 0), (0.35 * e, 0.5 * e), (0, 0.6 * e)], 10, "gold", c=(cx, y0 - 0.1, top(0) - th - 0.45 * e), hl=[2])
        if face:  # closed front under the curve
            keep = [(x, q) for x, q in line if q - th > z + 0.1 and abs(x - cx) < hw * 0.86]
            pts = [(keep[0][0], z - sink), (keep[-1][0], z - sink)] + [(x, q - th + 0.25) for x, q in reversed(keep)]
            k = len(pts)
            self.add([(x, y, q) for y in (y0 + 1.6, y0 + 2.6) for x, q in pts],
                     [list(range(k)), [k + i for i in range(k)][::-1]] + [[i, (i + 1) % k, k + (i + 1) % k, k + i] for i in range(k)], wall, jitter=0, ao=0.5)
        for a, b in zip(us[::4], us[4::4]):
            self.solid([(cx + hw * u, y, top(u) + d) for u in (a, b) for y in (y0, y1) for d in (rr * 0.5, -th)])
        return top(0)

    def pillar(self, x, y, h, r, z=0.0, col="red", n=14, collide=True):
        """Round timber column on a stone foot, with an iron shoe and a gold band."""
        self.box((x, y, z + r * 0.45), (r * 3.1, r * 3.1, r * 0.9), "stone_dark", ch=0.25)
        self.lathe([(r * 1.35, r * 0.9), (r * 1.4, r * 1.15), (r * 1.15, r * 1.5)], n, "stone", c=(x, y, z), hl=[1])
        self.lathe([(r * 0.98, r * 1.3), (r, h * 0.4), (r * 0.94, h)], n, col, c=(x, y, z))
        self.lathe([(r * 1.07, r * 1.45), (r * 1.09, r * 2.4), (r * 1.04, r * 2.55)], n, "ink", c=(x, y, z), hl=[1])
        self.lathe([(r * 1.05, r * 2.5), (r * 1.09, r * 2.65), (r * 1.09, r * 2.85), (r * 1.02, r * 2.95)], n, "gold", c=(x, y, z), hl=[1])
        if collide:
            self.solid([(x + r * math.cos(i * math.pi / 4), y + r * math.sin(i * math.pi / 4), q) for i in range(8) for q in (z, z + h)])
            self.solid_box((x, y, z + r * 0.45), (r * 3.1, r * 3.1, r * 0.9))

    def great_door(self, hinge, deg, w, h, t=1.6, z=0.5, planks=6, both=True):
        """One iron-banded leaf. deg turns it round its hinge; at 0 it runs along +X."""
        self.push((hinge[0], hinge[1], z), (0, 0, deg))
        for i in range(planks):
            self.box(((i + 0.5) * w / planks, 0, h / 2), (w / planks - 0.12, t * 0.72, h - 0.3), "wood", ch=0.1, jitter=0.08)
        self.box((w / 2, 0, h / 2), (w - 0.6, t * 0.5, h - 0.8), "wood_dark", ch=0)
        for x in (0.6, w - 0.6):
            self.box((x, 0, h / 2), (1.3, t, h), "wood_dark", ch=0.14)
        for q in (0.02, 0.5, 0.98):
            self.box((w / 2, 0, 0.7 + q * (h - 1.4)), (w - 2.4, t * 0.94, 1.4), "wood_dark", ch=0.14)
        for q in (0.24, 0.76):
            self.box((w / 2, 0, h * q), (w * 0.94, t * 1.08, h * 0.035), "ink", ch=0.06)
            for i in range(planks):
                for s in ((-1, 1) if both else (-1,)):
                    self.lathe([(0.42, 0), (0.36, 0.22), (0, 0.36)], 6, "gold", c=((i + 0.5) * w / planks, s * t * 0.53, h * q), rot=(-90 * s, 0, 0), group="Details")
        for s in ((-1, 1) if both else (-1,)):  # ring pull
            self.lathe([(1.0, -0.16), (1.35, 0), (1.0, 0.16), (0.8, 0), (1.0, -0.16)], 14, "gold", c=(w - 3.0, s * (t * 0.36 + 0.13), h * 0.36), rot=(90, 0, 0))
        self.solid_box((w / 2, 0, h / 2), (w, t, h))
        self.pop()

    def big_lantern(self, x, y, z_top, r, h, drop=2.0, col="red"):
        """A great paper lantern with ribs, caps and a tassel."""
        z = z_top - drop - h / 2
        self.tube([(x, y, z_top), (x, y, z + h / 2)], 0.2, "ink", n=5)
        prof = [(r * 0.58, -h / 2)] + [(r * (0.62 + 0.38 * math.sin(math.pi * i / 8)), -h / 2 + h * i / 8) for i in range(1, 8)] + [(r * 0.58, h / 2)]
        self.lathe(prof, 14, col, c=(x, y, z), glow=True, jitter=0)
        for q in (-0.26, 0.0, 0.26):
            R = r * (0.62 + 0.38 * math.sin(math.pi * (q + 0.5)))
            self.lathe([(R - 0.05, -0.12), (R + 0.12, 0), (R - 0.05, 0.12)], 14, "gold", c=(x, y, z + q * h), group="Details")
        for q in (-1, 1):
            self.lathe([(r * 0.62, -0.35), (r * 0.74, -0.2), (r * 0.74, 0.2), (r * 0.62, 0.35)], 14, "ink", c=(x, y, z + q * h / 2), hl=[1])
        self.lathe([(0.12, 0), (0.32, -0.5), (0.2, -0.9), (0.45, -2.8)][::-1], 8, "gold", c=(x, y, z - h / 2 - 0.2), group="Details")

    def bracket(self, x, y, z, s=1.0, d=-1):
        """Stepped timber bracket under an eave, reaching out along d (-1 is the front)."""
        self.box((x, y, z + 0.5 * s), (1.5 * s, 1.5 * s, 1.0 * s), "red", ch=0.1)
        self.box((x, y + d * 0.9 * s, z + 1.35 * s), (0.9 * s, 3.8 * s, 0.75 * s), "wood_light", ch=0.08)
        self.box((x, y + d * 0.3 * s, z + 2.0 * s), (4.4 * s, 0.9 * s, 0.75 * s), "wood_light", ch=0.08)
        self.box((x, y + d * 2.1 * s, z + 2.1 * s), (1.2 * s, 1.1 * s, 0.9 * s), "red", ch=0.08)
