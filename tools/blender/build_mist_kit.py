"""NLO mist village kit v1: reusable pieces that suit any canal layout.

Run:  python tools/blender/build_mist_kit.py [--render DIR] [--scene FILE] [names]
Ground level is z = 0 for every piece; canal pieces reach down to z = -10. Boats have z = 0 at the waterline.
Writes <Name>_v1.glb, <Name>_Collision_v1.glb and report.json to assets/blender/mist_kit/<Name>/.
"""
import json
import math
import os
import sys

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_landmark_buildings as B  # noqa: E402
import build_landmark_grounds as G  # noqa: E402
import build_village_kit as kit  # noqa: E402
from nlo_grand import Grand, polar  # noqa: E402
from nlo_kit import export_hulls, extend_palette, make_atlas, tree_of, z_fight  # noqa: E402

OUT = os.path.join(HERE, "..", "..", "assets", "blender", "mist_kit")
VERSION = 1
COLOURS = {"mist_wall": (184, 188, 178), "mist_shade": (150, 154, 146), "mist_tile": (70, 98, 116), "driftwood": (134, 116, 100),
           "drift_dark": (66, 60, 62), "seafoam": (112, 158, 148), "deep_teal": (34, 82, 92), "amber": (255, 190, 98)}
ASSETS = {}
WATER, BED = -4.0, -10.0


def asset(budget, **routes):
    def wrap(fn):
        ASSETS[fn.__name__] = (fn, budget, routes)
        return fn
    return wrap


class Mist(Grand):
    def hoop(self, r0, r1, z0, z1, col, n=28, **kw):
        """A full ring with a square section."""
        self.lathe([(r1, z0), (r1, z1), (r0, z1), (r0, z0), (r1, z0)], n, col, **kw)

    def drum(self, r0, r1, z0, z1, col, n=28, **kw):
        """A solid round storey, r0 at the foot and r1 at the top."""
        self.lathe([(r0, z0), (r1, z1)], n, col, jitter=0, ao=0.5, **kw)
        self.solid([(*polar(r, a)[:2], z) for a in range(0, 360, 30) for r, z in ((r0, z0), (r1, z1))])

    def cone_roof(self, z, r_out, r_in, h, ribs=28, col="mist_tile", th=0.6, rr=0.36, rafters=14):
        """Round tiled roof that sweeps up to r_in. Flat enough to run on."""
        def prof(t):
            return r_out + (r_in - r_out) * t, z + h * (0.62 * t + 0.38 * t * t)
        top = [prof(i / 4) for i in range(5)]
        loop = top + [(r, q - th) for r, q in reversed(top)] + top[:1]
        self.lathe(loop, 28, lambda p, m: "drift_dark" if m.z < -0.3 else col, tone=-0.12, jitter=0, group="Roof", ao=0.6)
        sec = [(rr, -rr * 0.4), (rr * 0.55, rr * 0.85), (-rr * 0.55, rr * 0.85), (-rr, -rr * 0.4)]
        for i in range(ribs):
            a = 360 * (i + 0.5) / ribs
            path = [polar(prof(t)[0], a, prof(t)[1] + 0.06) for t in (-0.03, 0.33, 0.66, 0.99)]
            self.sweep(path, sec, col, scale=[1.1, 1, 0.8, 0.55], light=[0.02, 0.16, 0.02, -0.1], tone=0.04, group="Roof")
        r, q = prof(0.04)
        self.hoop(r - 0.3, r + 0.32, q - th - 0.42, q - th + 0.12, "ink")
        for i in range(rafters):
            a = 360 * i / rafters
            p0, p1 = prof(0.1), prof(0.85)
            self.beam(polar(p0[0], a, p0[1] - th - 0.15), polar(p1[0], a, p1[1] - th - 0.15), 0.45, 0.55, "driftwood", ch=0)
        for i in range(16):  # flat sides cut the corner of a circle, so the outer edge is pushed out to cover the tiles
            for t0, t1 in ((-0.02, 0.5), (0.5, 1)):
                self.solid([polar(prof(t)[0] * (1.03 if t < 0 else 1), 22.5 * (i + s), prof(t)[1] + d) for s in (0, 1) for t in (t0, t1) for d in (rr * 0.4, -th)])
        return prof(1)

    def porthole(self, r, a, z, s=2.3):
        """Round amber window with a deep frame and a small rain hood."""
        self.push(polar(r, a, z), (0, 0, a))
        self.lathe([(s, 0.4), (s + 0.55, 0.4), (s + 0.55, -0.6), (s, -0.6), (s, 0.4)][::-1], 16, "drift_dark", rot=(-90, 0, 0))
        self.lathe([(s + 0.1, -0.1), (s + 0.1, 0.25)], 16, "amber", rot=(90, 0, 0), glow=True, jitter=0)
        self.box((0, -0.32, 0), (0.32, 0.3, s * 2.05), "drift_dark", ch=0)
        self.box((0, -0.3, 0), (s * 2.05, 0.3, 0.32), "drift_dark", ch=0)
        self.box((0, -0.75, s + 0.75), (s * 2 + 1.6, 2.2, 0.35), "mist_tile", rot=(16, 0, 0), ch=0.08)
        self.pop()

    def staves(self, r0, r1, z0, z1, angles, w=0.7):
        for a in angles:
            self.beam(polar(r0 + 0.02, a, z0), polar(r1 + 0.02, a, z1), w, w, "driftwood", ch=0)

    def lamp(self, x, y, z_top, s=1.0):
        """Amber storm lantern hanging from z_top."""
        self.tube([(x, y, z_top + 0.1), (x, y, z_top - 0.9 * s)], 0.1 * s, "ink", n=5)
        z = z_top - 2.4 * s
        self.lathe([(0.72 * s, -1.2 * s), (1.0 * s, -0.6 * s), (1.0 * s, 0.7 * s), (0.7 * s, 1.2 * s)], 8, "amber", c=(x, y, z), glow=True, jitter=0)
        self.lathe([(1.35 * s, 0.95 * s), (1.45 * s, 1.1 * s), (0.5 * s, 1.75 * s), (0.12 * s, 1.9 * s)], 8, "drift_dark", c=(x, y, z), hl=[1])
        self.lathe([(0.5 * s, -1.6 * s), (0.9 * s, -1.4 * s), (0.9 * s, -1.05 * s)], 8, "drift_dark", c=(x, y, z))

    def pile(self, x, y, z0, z1, r=0.7):
        """Round mooring pile with a rope lashing and a pale worn top."""
        self.lathe([(r * 1.05, z0), (r, z1 - 0.2), (r * 0.72, z1)], 8, "drift_dark", c=(x, y, 0), hl=[1])
        for i in range(2):
            self.lathe([(r * 0.95, -0.17), (r * 1.22, 0), (r * 0.95, 0.17), (r * 0.8, 0), (r * 0.95, -0.17)], 8, "rope", c=(x, y, z1 - 1.0 - 0.36 * i))
        self.solid([(x + r * math.cos(i * math.pi / 3), y + r * math.sin(i * math.pi / 3), z) for i in range(6) for z in (z0, z1)])


def round_room(k, r0, r1, z0, z1, gaps, lintel, n=26):
    """Round wall with openings. gaps are (from, to, sill, head) in degrees and studs."""
    at = gaps[-1][1] - 360
    for a, b, sill, head in gaps:
        k.arc(r0, r1, z0, z1, at, a, "mist_wall", n=max(2, round((a - at) / 360 * n)), collide=True, cn=max(2, round((a - at) / 26)), jitter=0, ao=0.5)
        k.arc(r0, r1, head, z1, a, b, "mist_wall", n=3, collide=True, jitter=0, ao=0.5)
        if sill > z0:
            k.arc(r0, r1, z0, sill, a, b, "driftwood", n=3, collide=True)
        k.arc(r0 - 0.25, r1 + 0.35, head - lintel, head + 0.25, a - 1.5, b + 1.5, "drift_dark", n=3)
        for q in (a, b):
            m = (r0 + r1) / 2
            k.box(polar(m, q, (z0 + head) / 2), (1.0, r1 - r0 + 0.7, head - z0), "drift_dark", rot=(0, 0, q), ch=0.12)
        at = b


def downpipe(k, r_top, r, a, z_top):
    """Rain pipe from the eave into a barrel: this village lives with the rain."""
    k.tube([polar(r_top, a, z_top), polar(r_top - 0.3, a, z_top - 1.6), polar(r + 0.75, a, z_top - 3.4), polar(r + 0.75, a, 3.6)], 0.38, "seafoam", n=6)
    k.box(polar(r + 0.3, a, 9), (1.4, 1.5, 0.5), "drift_dark", rot=(0, 0, a), ch=0)
    p = polar(r + 1.5, a)
    k.lathe([(1.35, 0), (1.65, 1.8), (1.4, 3.7), (1.15, 3.7), (1.15, 3.3), (0, 3.3)], 12, "driftwood", c=(p.x, p.y, 0), hl=[2])
    for z in (0.8, 2.7):
        k.lathe([(1.4, -0.2), (1.68, -0.2), (1.68, 0.2), (1.4, 0.2), (1.4, -0.2)], 12, "ink", c=(p.x, p.y, z))
    k.lathe([(1.2, 3.25), (1.2, 3.42)], 12, "water", c=(p.x, p.y, 0), jitter=0)
    k.solid_box((p.x, p.y, 1.85), (2.8, 2.8, 3.7))


@asset(16000, door=[(0, -26, 0), (0, -9, 0.7), (6, 4, 0.7)])
def Mist_Round_House_Tall(k):
    """Three stacked round storeys, each narrower than the last, under tiled rain skirts. Enterable ground floor."""
    k.lathe([(15.6, 0), (15.4, 0.6)], 28, "stone_dark")
    k.solid([(*polar(15.4, a)[:2], z) for a in range(0, 360, 30) for z in (0, 0.6)])
    k.lathe([(12.4, 0.5), (12.4, 0.72)], 28, "driftwood", jitter=0)
    round_room(k, 12.2, 13.4, 0.5, 18.2, [(-26, 26, 0.5, 13.4)], 0.9)
    k.arc(13.2, 13.9, 0.5, 3.8, 30, 330, "stone", n=22)
    k.lathe([(12.6, 15.6), (12.6, 16.6)], 28, "mist_shade", jitter=0)
    k.staves(13.45, 13.45, 3.6, 17.9, (58, 98, 142, 218, 262, 302))
    for a in (78, 180, 282):
        k.porthole(13.4, a, 9.4)
    k.cone_roof(16.2, 18.6, 11.2, 3.9, ribs=32)
    k.drum(11.5, 11.0, 19.0, 33.6, "mist_wall")
    k.hoop(11.0, 11.9, 20.0, 21.0, "drift_dark")
    k.staves(11.5, 11.05, 20.6, 33.3, range(20, 360, 40))
    for a in (0, 80, 160, 240, 320):
        k.porthole(11.25, a, 26.6, 2.0)
    k.cone_roof(31.8, 15.6, 8.6, 3.7, ribs=28)
    k.drum(8.9, 8.4, 34.4, 46.5, "mist_wall")
    k.hoop(8.5, 9.3, 35.4, 36.3, "drift_dark")
    k.staves(8.9, 8.45, 36.0, 46.2, range(0, 360, 60), 0.6)
    for a in (30, 150, 270):
        k.porthole(8.65, a, 41.0, 1.7)
    r, z = k.cone_roof(45.0, 12.6, 2.2, 5.6, ribs=22, rafters=12)
    k.lathe([(2.6, z - 0.7), (2.5, z + 0.5), (1.3, z + 0.9), (1.2, z + 1.8), (3.0, z + 3.2), (2.7, z + 3.3), (0, z + 2.5)], 14, "deep_teal", hl=[4])  # rain bowl
    k.lathe([(2.3, z + 2.7), (2.3, z + 3.0)], 14, "water", jitter=0)
    k.solid([(*polar(q, a)[:2], w) for a in range(0, 360, 45) for q, w in ((2.4, z - 0.6), (2.9, z + 3.2))])
    downpipe(k, 18.2, 13.4, 122, 15.8)
    k.beam(polar(12.8, 0, 14.2), polar(18.4, 0, 14.9), 0.6, 0.7, "drift_dark", ch=0.08)
    k.lamp(0, -17.4, 14.6, 0.62)
    k.rooms.append(dict(name="Ground floor", radius=11.9, floor=0.72, height=14.8))


@asset(13000, door=[(-9.5, -26, 0), (-6.3, -15.5, 0.7), (0, 0, 0.7)])
def Mist_Round_House_Low(k):
    """Single-storey round shop with a sea-green awning, a counter window and a roof broad enough to fight on."""
    k.lathe([(17.6, 0), (17.4, 0.6)], 28, "stone_dark")
    k.solid([(*polar(17.4, a)[:2], z) for a in range(0, 360, 30) for z in (0, 0.6)])
    k.lathe([(14.6, 0.5), (14.6, 0.72)], 28, "driftwood", jitter=0)
    round_room(k, 14.4, 15.6, 0.5, 17.1, [(-44, -2, 0.5, 13.2), (10, 44, 4.4, 12.4)], 0.8)
    k.arc(15.4, 16.1, 0.5, 3.6, 48, 312, "stone", n=20)
    k.lathe([(14.8, 15.4), (14.8, 16.4)], 28, "mist_shade", jitter=0)
    k.staves(15.65, 15.65, 3.4, 16.8, (68, 112, 158, 202, 248, 292))
    for a in (90, 180, 270):
        k.porthole(15.6, a, 9.2, 2.5)
    k.arc(14.0, 17.4, 4.35, 4.85, 9, 45, "wood_light", n=5, collide=True)
    for s in range(6):  # awning in wide stripes
        a0, a1 = 7 + s * 6.8, 7 + (s + 1) * 6.8
        k.sheet(lambda u, v, a0=a0, a1=a1: polar(15.5 + 4.6 * v, a0 + (a1 - a0) * u, 14.2 - 2.3 * v - 0.25 * math.sin(v * 3.1)), 2, 3, 0.16,
                "seafoam" if s % 2 else "bone", along=(0, 0, 1), group="Details")
    for a in (8, 46.6):
        k.beam(polar(15.5, a, 9.6), polar(19.9, a, 11.7), 0.36, 0.42, "drift_dark", ch=0)
    k.beam(polar(19.9, 7, 11.65), polar(19.9, 27.4, 11.65), 0.34, 0.34, "drift_dark", ch=0, ext=0.2)
    k.beam(polar(19.9, 27.4, 11.65), polar(19.9, 47.8, 11.65), 0.34, 0.34, "drift_dark", ch=0, ext=0.17)
    r, z = k.cone_roof(16.0, 20.8, 6.4, 5.2, ribs=34, rafters=16)
    k.lathe([(6.9, z - 1.0), (6.9, z + 0.35), (6.3, z + 0.6)], 20, "drift_dark", hl=[1])
    k.lathe([(5.6, z + 0.5), (5.6, z + 0.75)], 20, "driftwood", jitter=0)
    k.solid([(*polar(6.6, a)[:2], w) for a in range(0, 360, 30) for w in (z - 1, z + 0.7)])
    downpipe(k, 20.4, 15.6, 136, 15.6)
    k.beam(polar(15.2, -23, 13.9), polar(20.2, -23, 14.7), 0.6, 0.7, "drift_dark", ch=0.08)
    p = polar(19.3, -23)
    k.lamp(p.x, p.y, 14.4, 0.62)
    k.rooms.append(dict(name="Shop", radius=14.1, floor=0.72, height=14.6))


def deck_z(x):
    return 5.2 * (1 - (x / 24) ** 2)


@asset(8000, across=[(-30, 0, 0), (30, 0, 0)], edge=[(-30, 5, 0), (30, 5, 0)])
def Mist_Canal_Bridge(k):
    """Arched stone bridge over a 28-stud canal, with room for a boat below and lamps to find it in the mist."""
    def under(x):
        return BED + 13.0 * math.sqrt(max(0, 1 - (x / 14) ** 2)) if abs(x) < 14 else BED
    xs = [-24 + 48 * i / 24 for i in range(25)]
    arch = [14 * math.cos(math.pi * i / 16) for i in range(17)]
    side = [(x, deck_z(x) - 0.35) for x in xs] + [(24, BED), (14, BED)] + [(x, under(x)) for x in arch[1:-1]] + [(-14, BED), (-24, BED)]
    n = len(side)
    k.add([(x, y, z) for y in (-6.6, 6.6) for x, z in side], [list(range(n)), list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)],
          "mist_shade", jitter=0, ao=0.6)
    for i in range(24):  # paving
        a, b = xs[i], xs[i + 1]
        t = math.degrees(math.atan2(deck_z(b) - deck_z(a), b - a))
        for j, w in enumerate((5.0, 4.4, 3.4) if i % 2 else (3.4, 4.4, 5.0)):
            y = -6.4 + sum(((5.0, 4.4, 3.4) if i % 2 else (3.4, 4.4, 5.0))[:j]) + w / 2
            k.box(((a + b) / 2, y, (deck_z(a) + deck_z(b)) / 2 - 0.25), (1.94, w - 0.08, 0.5), "stone", rot=(0, -t, 0), ch=0.06, jitter=0.09)
        k.solid([(x, y, z) for y in (-6.6, 6.6) for x, z in ((a, deck_z(a)), (b, deck_z(b)), (a, max(under(a), under(b)) if abs(a + b) < 28 else BED),
                                                              (b, max(under(a), under(b)) if abs(a + b) < 28 else BED))])
    for f in (-1, 1):
        for i in range(15):  # arch stones
            t = math.pi * (i + 0.5) / 15
            x, z = 14 * math.cos(t), BED + 13 * math.sin(t)
            nx, nz = math.cos(t) / 14, math.sin(t) / 13
            a = math.degrees(math.atan2(nx, nz))
            m = math.hypot(nx, nz)
            k.box((x + nx / m * 0.9, f * 6.75, z + nz / m * 0.9), (2.72, 0.7, 1.9), "stone" if i % 2 else "stone_dark", rot=(0, a, 0), ch=0.14)
        path = [(x, f * 6.35, deck_z(x) + 2.7) for x in xs[::2]]
        k.sweep(path, [(-0.55, -0.35), (0.55, -0.35), (0.4, 0.35), (-0.4, 0.35)], "stone", light=[0, 0, 0.14, 0])
        for i, x in enumerate(xs[1::2]):
            k.box((x, f * 6.35, deck_z(x) + 1.15), (1.0, 0.7, 2.9), "stone_dark", ch=0.1)
        for x in (-23.6, 23.6):
            k.box((x, f * 6.35, 1.6), (1.8, 1.8, 5.2), "stone", ch=0.2)
            k.solid_box((x, f * 6.35, 1.6), (1.8, 1.8, 5.2))
            k.lathe([(0.8, 4.1), (1.15, 4.4), (1.15, 4.8), (0.55, 5.3)], 8, "deep_teal", c=(x, f * 6.35, 0), hl=[1])
        k.box((0, f * 6.35, deck_z(0) + 5.4), (0.5, 0.5, 8.4), "drift_dark", ch=0.06)
        k.beam((0, f * 6.35, deck_z(0) + 9.2), (0, f * 8.6, deck_z(0) + 9.2), 0.4, 0.45, "drift_dark", ch=0, ext=0.2)
        k.lamp(0, f * 8.2, deck_z(0) + 9.1, 0.8)
        for a, b in zip(xs[::4], xs[4::4]):
            k.solid([(x, y, z) for x in (a, b) for y in (f * 5.9, f * 6.8) for z in (deck_z(x), deck_z(x) + 3)])


def quay(k, x0, x1, y0=0.0, y1=3.6):
    k.box(((x0 + x1) / 2, (y0 + y1) / 2 + 0.3, BED / 2 - 0.3), (x1 - x0, y1 - y0 - 0.6, -BED - 0.6), "stone_dark", ch=0)
    for row in range(4):
        n = 5 if row % 2 else 6
        for i in range(n):
            w = (x1 - x0) / n
            k.box((x0 + (i + 0.5) * w, y0 + 0.5, BED + 1.17 + row * 2.32), (w - 0.1, 1.2 + k.rng.uniform(-0.1, 0.1), 2.22), "mist_shade" if row > 1 else "moss" if row == 1 and i % 2 else "stone_dark",
                  ch=0.14, jitter=0.08)
    k.solid_box(((x0 + x1) / 2, (y0 + y1) / 2, BED / 2), (x1 - x0, y1 - y0, -BED))


def coping(k, x0, x1, y0=-0.4, y1=3.6):
    n = 4
    w = (x1 - x0) / n
    for i in range(n):
        k.box((x0 + (i + 0.5) * w, (y0 + y1) / 2, -0.3), (w - 0.06, y1 - y0, 0.8), "stone", ch=0.12, jitter=0.07)
    k.solid_box(((x0 + x1) / 2, (y0 + y1) / 2, -0.3), (x1 - x0, y1 - y0, 0.8))


@asset(2500, top=[(-11.5, 1.6, 0.1), (11.5, 1.6, 0.1)])
def Mist_Canal_Wall(k):
    """24-stud canal wall. Repeats end to end; the water side faces the front and has worn fender piles."""
    quay(k, -12, 12)
    coping(k, -12, 12)
    for x in (-8, 8):
        k.pile(x, -0.75, BED, 1.6)
    k.lathe([(1.0, 0), (0.75, 0.4), (0.6, 1.2), (0.95, 1.7), (0.8, 2.1), (0, 2.2)], 10, "ink", c=(0, 1.4, 0.05), hl=[3])  # bollard
    k.solid_box((0, 1.4, 1.1), (1.5, 1.5, 2.2))
    k.lathe([(0.75, -0.14), (1.0, 0), (0.75, 0.14), (0.6, 0), (0.75, -0.14)], 10, "ink", c=(0, -0.15, -2.4), rot=(90, 0, 0))


@asset(3000, down=[(-10.5, 1.4, 0.1), (-10.5, -3.0, 0.1), (9, -3.0, -4.3)])
def Mist_Canal_Steps(k):
    """24-stud canal wall with steps down to a boat landing just above the water. Swaps with the plain wall."""
    quay(k, -12, 12)
    coping(k, -12, 12)
    n, y, d = 7, -3.2, 5.4
    k.box((-10.2, y, (BED - 0.1) / 2), (3.6, d, -BED - 0.1), "stone_dark", ch=0.12)
    k.solid_box((-10.2, y, (BED + 0.1) / 2), (3.6, d, -BED + 0.1))
    for i in range(n):
        z = -0.62 * (i + 1)
        k.box((-7.6 + i * 1.6, y, (BED + z) / 2), (1.6, d - 0.06 * (i % 2 + 1), z - BED), "stone", ch=0.1, jitter=0.06)
    k.box((8.0, y, (BED - 4.3) / 2), (8.0, d, -BED - 4.3), "stone_dark", ch=0.12)
    k.solid_box((8.0, y, (BED - 4.3) / 2), (8.0, d, -BED - 4.3))
    k.solid([(x, q, z) for q in (y - d / 2, y + d / 2) for x, z in ((-8.4, 0.05), (4.0, -4.3), (-8.4, BED), (4.0, BED))])
    for x in (4.8, 11.2):
        k.pile(x, y - d / 2 - 0.5, BED, -1.2)
    for x, z in ((-11.5, 0), (-8.8, 0)):
        k.box((x, y - d / 2 + 0.4, 1.6), (0.6, 0.6, 3.6), "drift_dark", ch=0.06)
    k.beam((-11.5, y - d / 2 + 0.4, 3.1), (-8.8, y - d / 2 + 0.4, 3.1), 0.4, 0.4, "drift_dark", ch=0, ext=0.4)


@asset(4500, out=[(0, 11.5, 0.1), (0, -11.5, 0.1)])
def Mist_Jetty(k):
    """12 by 24 timber jetty section on piles. Repeats front to back, level with the canal edge."""
    for i in range(16):
        y = -12 + (i + 0.5) * 1.5
        k.box((k.rng.uniform(-0.12, 0.12), y, -0.18), (12.0 + k.rng.uniform(-0.3, 0.3), 1.4, 0.44), "driftwood", ch=0.06, jitter=0.12)
    for x in (-4.6, 0, 4.6):
        k.box((x, 0, -0.8), (0.8, 23.9, 0.9), "drift_dark", ch=0)
    for y in (-8, 8):
        k.box((0, y, -1.55), (12.4, 0.9, 0.8), "drift_dark", ch=0.08)
        for s in (-1, 1):
            k.pile(s * 6.0, y, BED, 2.8, 0.75)
            k.beam((s * 5.6, y - 0.1, -6.4), (-s * 5.0, y + s * 0.42, -1.9), 0.36, 0.5, "drift_dark", ch=0)
    for s in (-1, 1):
        k.sweep([(s * 6.0, -8 + 16 * i / 8, 1.9 - 0.9 * math.sin(math.pi * i / 8)) for i in range(9)], [(-0.13, -0.13), (0.13, -0.13), (0.13, 0.13), (-0.13, 0.13)], "rope")
    k.solid_box((0, 0, -0.3), (12, 24, 0.7))


@asset(6000)
def Mist_Sampan(k):
    """Flat river boat with a woven canopy and a stern lantern. Its waterline is at zero, bow to the front."""
    N, L = 14, 12.0

    def rib(i):
        t = -1 + 2 * i / N
        w = 2.9 * (1 - abs(t) ** 2.6) ** 0.8 + 0.55
        return L * t, w, 1.35 + 1.9 * abs(t) ** 2.4, -0.95 + 2.1 * abs(t) ** 3
    V = []
    for i in range(N + 1):
        y, w, g, b = rib(i)
        q = 0.62
        V += [(-w, y, g), (-w * q, y, b), (w * q, y, b), (w, y, g), (w - 0.28, y, g), (w * q - 0.2, y, b + 0.4), (-w * q + 0.2, y, b + 0.4), (-w + 0.28, y, g)]
    F = [list(range(8)), list(range(8 * N, 8 * N + 8))]
    for i in range(N):
        F += [[8 * i + u, 8 * i + (u + 1) % 8, 8 * i + 8 + (u + 1) % 8, 8 * i + 8 + u] for u in range(8)]
    k.add(V, F, "drift_dark", jitter=0)
    for s in (-1, 1):
        k.sweep([(s * (rib(i)[1] - 0.12), rib(i)[0], rib(i)[2] + 0.12) for i in range(N + 1)], [(-0.26, -0.18), (0.26, -0.18), (0.26, 0.18), (-0.26, 0.18)], "seafoam",
                light=[0, 0, 0.14, 0])
    for i, s in ((0, -1), (N, 1)):
        y, w, g, b = rib(i)
        k.box((0, y - s * 0.1, (g + b) / 2 + 0.25), (w * 2 + 0.1, 0.5, g - b + 0.6), "driftwood", ch=0.08)
    k.box((0, 0, -0.3), (3.7, 15, 0.3), "driftwood", ch=0)
    for y in (-7.0, 7.4):
        w = rib(round((y / L + 1) * N / 2))[1]
        k.box((0, y, 1.05), (2 * w - 0.4, 1.5, 0.3), "driftwood", ch=0.06)
    for y in (-3.6, 0, 3.6):  # canopy hoops, then the mat
        k.sweep([(3.05 * math.cos(math.pi * i / 10), y, 1.2 + 4.6 * math.sin(math.pi * i / 10)) for i in range(11)], [(-0.16, -0.16), (0.16, -0.16), (0.16, 0.16), (-0.16, 0.16)],
                "drift_dark", up=(0, 1, 0))
    k.sheet(lambda u, v: (3.2 * math.cos(math.pi * (0.12 + 0.76 * u)), -4.4 + 8.8 * v, 1.25 + 4.75 * math.sin(math.pi * (0.12 + 0.76 * u))), 10, 4, 0.22, "straw", along=(0, 0, 1), group="Details")
    for y in (-4.4, 4.4):
        k.sweep([(3.2 * math.cos(math.pi * (0.12 + 0.076 * i)), y, 1.27 + 4.75 * math.sin(math.pi * (0.12 + 0.076 * i))) for i in range(11)],
                [(-0.2, -0.2), (0.2, -0.2), (0.2, 0.2), (-0.2, 0.2)], "deep_teal", up=(0, 1, 0))
    k.box((0, 10.6, 4.0), (0.34, 0.34, 6.4), "drift_dark", ch=0)
    k.beam((0, 10.6, 7.0), (0, 8.7, 7.0), 0.26, 0.3, "drift_dark", ch=0, ext=0.1)
    k.lamp(0, 8.8, 6.95, 0.6)
    k.tube([(2.7, 9.5, 2.9), (2.2, -4, 1.9), (2.1, -8.6, 1.75)], 0.14, "wood_light", n=6)  # oar resting on the seats
    k.box((2.08, -9.4, 1.72), (0.8, 2.6, 0.16), "wood_light", ch=0)
    for i in range(4):  # collision: floor and sides in four lengths
        a, b = rib(1 + 3 * i), rib(4 + 3 * i)
        w = min(a[1], b[1])
        k.solid_box((0, (a[0] + b[0]) / 2, -0.4), (w * 1.5, b[0] - a[0], 0.7))
        for s in (-1, 1):
            k.solid([(s * (r[1] - q), r[0], z) for r in (a, b) for q in (0, 0.5) for z in (-0.4, r[2])])


@asset(2200)
def Mist_Harbour_Lamp(k):
    """Leaning driftwood lamp with a hooked arm. Its amber light marks the path through the haze."""
    k.lathe([(1.9, 0), (1.7, 0.9), (1.2, 1.2)], 8, "stone_dark", spin=22.5, hl=[1])
    k.sweep([(0, 0, 1.0), (0.12, 0, 5), (0.05, 0, 9.5), (-0.35, 0, 13), (0.3, 0, 15.6), (2.0, 0, 16.6), (3.9, 0, 16.0)], [(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)], "drift_dark",
            scale=[1.1, 1, 0.92, 0.85, 0.75, 0.62, 0.42], up=(0, 1, 0), light=[0, 0.06, 0.12, 0])
    k.beam((-0.2, 0, 11.6), (1.7, 0, 16.1), 0.34, 0.4, "driftwood", ch=0)
    k.lamp(3.5, 0, 15.95, 1.15)
    for z in (4.6, 5.0, 5.4):
        k.lathe([(0.62, -0.19), (0.86, 0), (0.62, 0.19), (0.5, 0), (0.62, -0.19)], 8, "rope", c=(0.1, 0, z))
    k.box((0.05, -0.52, 8.4), (1.7, 0.2, 3.4), "deep_teal", ch=0.05)  # blank name board
    k.box((0.05, -0.56, 9.9), (2.0, 0.24, 0.34), "gold", ch=0)
    k.solid_box((0, 0, 0.6), (3.2, 3.2, 1.2))
    k.solid_box((0, 0, 8), (1.1, 1.1, 14))


@asset(4500)
def Mist_Net_Rack(k):
    """Drying frame with a slack fishing net, floats and a fish basket. Fills quaysides and back yards."""
    for x in (-6, 6):
        for s in (-1, 1):
            k.beam((x + 0.22 * s, s * 2.6, 0), (x + 0.22 * s, -s * 0.5, 10), 0.6, 0.6, "drift_dark", ch=0.06)
        k.box((x, 0, 3.2), (0.4, 4.4, 0.42), "driftwood", ch=0)
        k.solid_box((x, 0, 4.5), (1.0, 4.4, 9))
    k.beam((-7.4, 0, 8.75), (7.4, 0, 8.75), 0.55, 0.55, "driftwood", ch=0.06)

    def net(u, v):
        return Vector((-5.4 + 10.8 * u, 1.0 * math.sin(v * 2.6) * (0.5 + 0.5 * math.sin(u * 9)) - 0.34, 8.7 - (6.0 + 0.9 * math.sin(u * math.pi * 3)) * v))
    q = 0.075
    for i in range(12):
        k.sweep([net(i / 11, j / 5) for j in range(6)], [(-q, -q), (q, -q), (q, q), (-q, q)], "rope", up=(0, 1, 0), group="Details")
    for j in range(1, 6):
        k.sweep([net(i / 14, j / 5) + Vector((0, -0.05, 0)) for i in range(15)], [(-q, -q), (q, -q), (q, q), (-q, q)], "rope", group="Details")
    for i in range(6):
        p = net((i + 0.5) / 6, 1.0)
        k.lathe([(0, -0.42), (0.36, -0.2), (0.36, 0.2), (0, 0.42)], 7, "seafoam" if i % 2 else "bone", c=(p.x, p.y - 0.05, p.z - 0.2), group="Details")
    k.lathe([(1.2, 0), (1.6, 1.5), (1.72, 1.6), (1.45, 1.7), (1.25, 1.1), (0, 1.1)], 12, "straw", c=(3.0, -3.6, 0), hl=[1])
    for i, (x, y, a) in enumerate(((2.6, -3.9, 20), (3.4, -3.3, 70), (3.0, -3.5, 140))):
        k.push((x, y, 1.25 + 0.16 * i), (0, 0, a))
        k.lathe([(0, -1.0), (0.34, -0.3), (0.3, 0.4), (0.08, 0.9), (0.34, 1.35)], 6, "mist_tile" if i % 2 else "seafoam", rot=(0, 90, 0), group="Details")
        k.pop()
    k.solid_box((3.0, -3.6, 0.8), (3.0, 3.0, 1.6))


@asset(5500, across=[(-14.4, 0, 0.6), (14.4, 0, 0.6)])
def Mist_Rope_Walk(k):
    """24-stud slack plank walk to string between rooftops. Its feet stand on the roofs at each end."""
    def sag(x):
        return 0.55 - 2.2 * (1 - (x / 12) ** 2) if abs(x) < 12 else 0.55
    for s in (-1, 1):
        k.box((s * 13.6, 0, 0.3), (3.6, 7.4, 0.6), "driftwood", ch=0.1)
        k.solid_box((s * 13.6, 0, 0.3), (3.6, 7.4, 0.6))
        for y in (-3.1, 3.1):
            k.box((s * 12.6, y, 2.4), (0.8, 0.8, 4.6), "drift_dark", ch=0.1)
            k.solid_box((s * 12.6, y, 2.4), (0.8, 0.8, 4.6))
            k.lathe([(0.52, -0.2), (0.76, 0), (0.52, 0.2), (0.45, 0), (0.52, -0.2)], 8, "rope", c=(s * 12.6, y, 4.0), spin=22.5)
    for i in range(17):
        x = -11.6 + i * 1.45
        a = math.degrees(math.atan2(sag(x + 0.5) - sag(x - 0.5), 1))
        k.box((x, 0, sag(x) - 0.18), (1.2, 5.6 + k.rng.uniform(-0.25, 0.25), 0.3), "driftwood", rot=(0, -a, 0), ch=0, jitter=0.12)
    P = [-12.7 + 25.4 * i / 14 for i in range(15)]
    w = 0.14
    for y in (-2.3, 2.3):
        k.sweep([(x, y, sag(x) - 0.42) for x in P], [(-w, -w), (w, -w), (w, w), (-w, w)], "rope")
        s = 1 if y > 0 else -1
        k.sweep([(x, s * 3.1, sag(x) + 3.1 + 0.3 * abs(x) / 12.7) for x in P], [(-w, -w), (w, -w), (w, w), (-w, w)], "rope")
        for x in P[2:-1:2]:
            k.beam((x, s * 3.1, sag(x) + 3.2), (x, y, sag(x) - 0.45), 0.13, 0.13, "rope", ch=0)
    for a, b in zip(range(-12, 12, 4), range(-8, 16, 4)):
        k.solid([(x, y, sag(x) - d) for x in (a, b) for y in (-2.9, 2.9) for d in (0.03, 0.5)])


def test(k, name, objs, routes):
    see, hit = tree_of(objs), B.hull_tree(k)
    if name == "Mist_Canal_Steps":  # G.walk treats z = 0 as ground, so lift the whole piece clear of it
        hit = B.hull_tree(G.Hulls([[p + Vector((0, 0, 20)) for p in h] for h in k.hulls]))
        routes = {n: [(x, y, z + 20) for x, y, z in p] for n, p in routes.items()}
    out = {"routes": {n: G.walk(hit, p) for n, p in routes.items()}}
    if "House" in name:
        c = -23 if name.endswith("Low") else 0
        a, b = polar(24, c), polar(8, c)
        d = (b - a)
        side = Vector((-d.y, d.x, 0)).normalized()
        out["door_blocked"] = [[lab, round(s, 1), z] for lab, t in (("mesh", see), ("collision", hit)) for s in (-4.4, -2.2, 0, 2.2, 4.4)
                               for z in (1.0, 4, 7, 9.5) if t.ray_cast(a + side * s + Vector((0, 0, z)), d.normalized(), d.length)[0] is not None]
        roof = B.roof_match(k, see, hit, 14.5)
        roof.pop("off_at", None)
        out["roof"] = roof
    if name == "Mist_Canal_Bridge":
        out["boat_blocked"] = G.blocked((("mesh", see), ("collision", hit)), [("canal", "y", (-6, 6), (-12, 12), (WATER, WATER + 5))], 1.0)
    return out


SCENE = [("Mist_Canal_Wall", x, 14.4, 0, 0) for x in (-60, -36, 36, 60)] + [("Mist_Canal_Steps", 84, 14.4, 0, 0)] \
    + [("Mist_Canal_Wall", x, -14.4, 0, 180) for x in (-60, -36, 36, 60, 84)] \
    + [("Mist_Canal_Bridge", 0, 0, 0, 90), ("Mist_Round_House_Tall", -40, 44, 0, 8), ("Mist_Round_House_Low", 32, 42, 0, -12), ("Mist_Round_House_Tall", 80, 52, 0, -25),
       ("Mist_Round_House_Low", -84, 50, 0, 20), ("Mist_Sampan", 34, 0, WATER, 78), ("Mist_Sampan", -42, 5, WATER, -96), ("Mist_Harbour_Lamp", -20, 20, 0, 0),
       ("Mist_Harbour_Lamp", 58, 20.5, 0, 180), ("Mist_Net_Rack", -64, 24, 0, 10), ("Mist_Harbour_Lamp", -48, -20, 0, 0), ("Mist_Net_Rack", 52, -23, 0, 190)]


def scene(path):
    """The pieces together, to judge them as one family. This is not a layout."""
    kit.clear()
    kit.render([], "s", (0, 0, 5), "", setup_only=True)
    for o in [o for o in bpy.data.objects if o.name.startswith(("Cube", "Plane"))]:
        if o.name.startswith("Plane"):
            bpy.data.objects.remove(o)
        else:
            o.location += Vector((19, 24, 0))

    def slab(c, s, col):
        bpy.ops.mesh.primitive_cube_add(size=1, location=c)
        bpy.context.object.scale = s
        m = bpy.data.materials.new("m")
        m.use_nodes = True
        p = m.node_tree.nodes["Principled BSDF"]
        p.inputs["Base Color"].default_value, p.inputs["Roughness"].default_value = (*col, 1), 0.35 if col[2] > 0.15 else 0.95
        bpy.context.object.data.materials.append(m)
    for s in (-1, 1):
        slab((0, s * 218, -5.1), (900, 400, 10), (0.2, 0.22, 0.2))
        slab((0, s * 16.2, -5.2), (48, 5, 9.9), (0.2, 0.22, 0.2))
    slab((0, 0, WATER - 1), (900, 37, 2), (0.05, 0.17, 0.2))
    for name, x, y, z, rot in SCENE:
        before = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=os.path.join(OUT, name, f"{name}_v{VERSION}.glb"))
        for o in set(bpy.data.objects) - before:
            if o.parent is None:
                o.rotation_mode, o.location, o.rotation_euler = "XYZ", (x, y, z), (0, 0, math.radians(rot))
    sc = bpy.context.scene
    for m in bpy.data.materials:
        if "Glow" in m.name and m.use_nodes:
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.3
    sun = bpy.data.objects["Sun"].data
    sun.energy, sun.color, sun.angle = 1.5, (0.86, 0.93, 1), 0.5
    bg = next(n for n in sc.world.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value, bg.inputs[1].default_value = (0.6, 0.72, 0.78, 1), 0.85
    sc.view_layers[0].use_pass_mist = False
    res = int(os.environ.get("KIT_RES", 960))
    sc.render.resolution_x, sc.render.resolution_y = res, res * 9 // 16
    cam = sc.camera
    cam.data.lens, cam.data.clip_end = 30, 3000
    cam.location = (30, -88, 34)
    cam.rotation_euler = (Vector((2, 22, 11)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


def main():
    argv, opt = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:], {}
    for flag in ("--render", "--scene"):
        if flag in argv:
            i = argv.index(flag)
            opt[flag] = argv[i + 1]
            del argv[i:i + 2]
    os.makedirs(OUT, exist_ok=True)
    kit.clear()
    extend_palette(COLOURS, 7, 4)
    atlas = make_atlas(os.path.join(OUT, "NLO_Mist_Palette.png"))
    if "--scene" in opt:
        return scene(opt["--scene"])
    for name in argv or list(ASSETS):
        kit.clear()
        fn, budget, routes = ASSETS[name]
        k = Mist(name, seed=31 + list(ASSETS).index(name))
        k.rooms, k.doors = [], []
        fn(k)
        objs, rep = k.finish(atlas, ao_dist=4.0)
        path = os.path.join(OUT, name)
        os.makedirs(path, exist_ok=True)
        for o in bpy.data.objects:
            o.select_set(o in objs)
        bpy.ops.export_scene.gltf(filepath=os.path.join(path, f"{name}_v{VERSION}.glb"), export_format="GLB", use_selection=True, export_yup=True)
        rep["collision_solids"] = export_hulls(k, os.path.join(path, f"{name}_Collision_v{VERSION}.glb"))
        pts = [p for h in k.hulls for p in h]
        lo, hi = ([f(p[i] for p in pts) for i in range(3)] for f in (min, max))
        rep["z_fight"], rep["z_fight_at"] = z_fight(objs, max(rep["size"]) / 130)
        rep.update(name=name, budget=budget, about=fn.__doc__, total=sum(rep["tris"].values()), rooms=k.rooms, test=test(k, name, objs, routes),
                   centre=[*rep["centre_xy"], round(rep["base_z"] + rep["size"][2] / 2, 2)], collision_centre=[round((a + b) / 2, 2) for a, b in zip(lo, hi)])
        with open(os.path.join(path, "report.json"), "w") as f:
            json.dump(rep, f, indent=1)
        t = rep["test"]
        bad = rep["open_edges"] or rep["degenerate"] or rep["floating"] or rep["z_fight"] or rep["total"] > budget or max(rep["tris"].values()) >= 20000 \
            or t.get("door_blocked") or t.get("boat_blocked") or any("ok" not in r[0] for r in t["routes"].values())
        print("MIST", "FIX" if bad else "OK ", name, json.dumps({q: rep[q] for q in ("total", "size", "base_z", "open_edges", "degenerate", "floating", "floating_at", "z_fight",
                                                                                     "z_fight_at", "collision_solids", "test")}), flush=True)
        if "--render" in opt:
            os.makedirs(opt["--render"], exist_ok=True)
            for o in objs:  # stand canal pieces on the preview floor
                o.location.z = -min(0, rep["base_z"])
            kit.render(objs, name, rep["size"], opt["--render"])


if __name__ == "__main__":
    main()
