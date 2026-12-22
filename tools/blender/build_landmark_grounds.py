"""NLO main gate v4 and exam arena v3.

Run:  python tools/blender/build_landmark_grounds.py [--render DIR] [--views a,b] [Main_Gate | Exam_Arena]
  or: blender -b -P tools/blender/build_landmark_grounds.py -- ...

Main_Gate is one model. Exam_Arena is three modules, each modelled in place at the front (-Y) of a circle round the origin:
clone them and turn the clones about the arena centre. layout.json holds every angle. Writes to assets/blender/<Name>/.
"""
import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_landmark_buildings as B  # noqa: E402
import build_village_kit as kit  # noqa: E402
from nlo_grand import Grand, polar  # noqa: E402
from nlo_kit import export_hulls, extend_palette, make_atlas, tree_of, z_fight  # noqa: E402

OUT = os.path.join(HERE, "..", "..", "assets", "blender", "landmarks")
VERSION = 1
R = math.radians


def edge(x, r):
    """The angle at which radius r reaches a straight wall at x."""
    return math.degrees(math.asin(x / r))


# ------------------------------------------------------------------ Main gate
def Main_Gate(k):
    """Two-storey village gate: round red columns, a bell gable with the village emblem, a lookout gallery and two guard rooms."""
    for s in (-1, 1):
        cx = s * 49.25
        # guard room in each pier, door on the passage side
        k.box((cx, 0, 0.2), (21.3, 23.8, 0.8), "stone_dark", ch=0)
        k.solid_box((cx, 0, 0.3), (21.5, 24, 0.6))
        for c, d in (((cx, -10.1), (21.5, 3.8)), ((cx, 10.1), (21.5, 3.8)), ((s * 58.2, 0), (3.52, 16.6))):
            k.box((*c, 7), (*d, 14), "stone_dark", ch=0)
            k.solid_box((*c, 7), (*d, 14))
        for y in (-7.3, 7.3):
            k.box((s * 40.4, y, 7), (3.7, 2.4, 13.9), "stone_dark", ch=0)
            k.solid_box((s * 40.4, y, 7), (3.7, 2.4, 14))
        for f in (-1, 1):  # coursed facing stones, front and back
            for row in range(4):
                n = 4 if row % 2 else 5
                for i in range(n):
                    w = 21.5 / n
                    k.box((cx - 10.75 + (i + 0.5) * w, f * 12.1, 1.75 + row * 3.5), (w - 0.16, 0.9 + k.rng.uniform(-0.12, 0.12), 3.34), "stone", ch=0.2, jitter=0.1)
            for row in range(4):
                k.box((s * 38.45, f * 9.3, 1.75 + row * 3.5), (0.7, 6.4 - (row % 2) * 0.8, 3.34), "stone", ch=0.18, jitter=0.1)
        k.slab(cx - 10.6, -11.8, cx + 10.6, 11.8, 14.9, 0.9, "wood_dark", ch=0)
        k.box((s * 38.6, 0, 13.2), (1.1, 13.2, 1.5), "red", ch=0.12)
        k.doors.append(dict(name=f"{'East' if s > 0 else 'West'} guard room", x=s * 40.4, y=0, axis="x", w=12))
        k.rooms.append(dict(name=f"{'East' if s > 0 else 'West'} guard room", x=[-56.2, -42.5] if s < 0 else [42.5, 56.2], y=[-8, 8], floor=0.6, height=13.2))
        # plaster above, slatted lookouts at the top
        x0, x1 = sorted((s * 38.5, s * 60))
        for z, h, f, e in ((14.6, 15, ["W", "W", "W"], ["W", "W", "W"]), (29.6, 17.4, ["L", "L", "L"], ["L", "W", "L"])):
            k.rect(x0, -12, x1, 12, z, h, front=f, back=f, right=e, left=e, dado=0 if z < 20 else 5.5, head=3.4, post_w=1.7)
        for f in (-1, 1):
            k.push((0, 0, 0), (0, 0, 0 if f < 0 else 180))
            k.banner(cx, -13.3, 40.0, 6.4, 21.5, "red", arm=1.3)
            k.emblem((cx, -13.5, 33.6), 2.0)
            k.pop()
        # the leaves stand open inward, clear of the 75-stud way
        k.great_door((s * 38.8, 13.2), 90, 36.5, 38, 1.5)
        k.box((s * 38.5, 13.0, 20.3), (1.6, 2.4, 40.6), "red", ch=0.15)
    for f in (-1, 1):
        k.push((0, 0, 0), (0, 0, 0 if f < 0 else 180))
        for x in (-57, -43.6, 43.6, 57):
            k.pillar(x, -16, 46.4, 2.9)
            k.beam((x, -16, 43.6), (x, -11, 43.6), 1.8, 2.6, "wood_dark", ch=0.15)
        k.beam((-64, -16, 43), (64, -16, 43), 2.6, 4.2, "red", ch=0.3)
        k.solid_box((0, -16, 43), (128, 2.6, 4.2))
        for x in (-64.6, 64.6):
            k.box((x, -16, 43), (1.3, 3.2, 4.8), "gold", ch=0.2)
        k.beam((-62, -16, 46.9), (62, -16, 46.9), 3.4, 1.4, "ink", ch=0.2)
        k.facade((-38.5, -11.95), (38.5, -11.95), 40, 9.6, ["W"] * 8, dado=0, post_w=1.5)
        for i in range(15):
            x = -59.5 + i * 8.5
            k.bracket(x, -15.2, 47.5, 1.7)
        k.beam((-66, -19, 51.7), (66, -19, 51.7), 1.4, 1.3, "wood_dark", ch=0.12)
        for x in (-24, 24):
            k.big_lantern(x, -16, 41, 4.1, 9.5, 1.6)
        # bell gable over the opening
        k.bell_gable(0, -31, -9, 51.4, 22, 12.5, "terracotta", th=1.0, rib=3.8, rr=0.62, edge=1.5, sink=2.2)
        k.emblem((0, -29.6, 56.2), 4.3)
        for x in (-15.5, 15.5):
            k.box((x, -26.5, 49.2), (1.4, 9, 1.6), "wood_dark", ch=0.12)
            k.box((x, -30.6, 49.2), (1.7, 0.9, 1.9), "gold", ch=0.12)
        k.beam((-19, -29.2, 50.1), (19, -29.2, 50.1), 1.6, 1.5, "red", ch=0.15)
        k.pop()
    # underside of the upper storey, coffered
    k.slab(-38.4, -11.7, 38.4, 11.7, 41.6, 1.0, "wood_dark", ch=0)
    for i in range(9):
        k.box((-34 + i * 8.5, 0, 40.4), (1.2, 23, 1.5), "red", ch=0.1)
    k.box((0, 0, 40.45), (77, 1.3, 1.2), "wood_light", ch=0.1)
    k.roof(50, 69, 26, 48, 8.6, 3.2, col="terracotta", th=1.0, rib=4.2, rr=0.68, nt=2, ns=12, ornament=3.4, ridge=False, ty=12, rafters=6.5, rafter=(0.8, 0.9), collide=True)
    k.plate(60, 12, 47, 50, 69, 26, 48, 12, 8.6, 1.0)
    # gallery
    k.box((0, 0, 56.6), (97, 27.4, 4.4), "wood_dark", ch=0.2)
    k.slab(-51, -16.4, 51, 16.4, 59.6, 0.9, "wood", ch=0.12)
    for f in (-1, 1):
        k.railing((-50.2, f * 15.6), (50.2, f * 15.6), 59.58, 3.6)
        k.railing((f * 50.15, -15.5), (f * 50.15, 15.5), 59.54, 3.6, first=1)
        for x in range(-45, 46, 10):
            k.box((x, f * 15.1, 58.2), (1.1, 2.4, 1.1), "red", ch=0.1)
    k.rect(-44, -10, 44, 10, 59.6, 15.4, front=["W", "P", "P", "P", ("W", 13), "P", "P", "P", "W"], back=["W", "P", "P", "P", ("W", 13), "P", "P", "P", "W"],
           right=["P", ("D", 11)], left=[("D", 11), "P"], dado=3.4, head=2.8, post_w=1.5)
    k.slab(-43, -9, 43, 9, 59.9, 0.4, "wood_pale", ch=0)
    k.slab(-43, -9, 43, 9, 75.2, 0.5, "plaster_shade", ch=0)
    top = k.irimoya(73.9, 58, 23.5, 40, 11.1, 7.6, 13.6, 3.2, "terracotta", rib=4.2, rr=0.68, orn=3.6, rafters=6.5, th=1.0, rafter=(0.8, 0.9), beef=2.0)
    k.plate(44, 10, 75, 73.9, 58, 23.5, 40, 11.1, 7.6, 1.0)
    for x in (-13, 0, 13):  # gold ridge seals
        k.lathe([(1.5, -1.15), (1.7, 0), (1.5, 1.15)], 12, "gold", c=(x, 0, top + 1.0), rot=(90, 0, 0), hl=[0])


# ------------------------------------------------------------------ Exam arena
ROWS = ((104, 115.5, 6.0), (115.5, 127, 12.65), (127, 138.5, 19.3), (138.5, 151.2, 26.0))


def outer_base(k, a0, a1, blocks):
    k.arc(152, 157.4, 0, 14, a0, a1, "stone_dark", top=(152, 156), collide=True, n=4)
    span = a1 - a0
    for row in range(3):
        n = blocks - row % 2
        for i in range(n):
            g = 0.045
            r = 157.75 - row * 0.48 + k.rng.uniform(-0.1, 0.1)
            k.arc(156, r, row * 4.6 + 0.08, row * 4.6 + 4.55, a0 + span * i / n + g, a0 + span * (i + 1) / n - g, "stone", n=1, jitter=0.1)
    k.arc(154, 157.1, 13.9, 15.1, a0, a1, "stone_dark", n=4)


def ring_wall(k, a0, a1, col="plaster"):
    k.arc(151.2, 155, 14, 43, a0, a1, col, collide=True, jitter=0, ao=0.4)
    for z, w in ((27.6, 1.1), (39.2, 1.3)):
        k.arc(154.8, 155.75, z, z + w, a0, a1, "wood_dark")
    k.arc(150.6, 151.4, 37.6, 38.8, a0, a1, "wood_dark")
    k.arc(150.7, 151.4, 26, 30, a0, a1, "wood")


def seat(k, r, z, a0, a1):
    k.arc(r, r + 2.4, z + 1.35, z + 1.95, a0, a1, "wood", n=2, collide=True, cn=1)
    k.arc(r + 0.35, r + 2.05, z + 1.9, z + 2.2, a0 + 0.25, a1 - 0.25, "red", n=2)
    for t in (0.12, 0.5, 0.88):
        a = a0 + (a1 - a0) * t
        k.box(polar(r + 1.2, a, z + 0.68), (0.8, 2.0, 1.4), "wood_dark", rot=(0, 0, a), ch=0)


def Arena_Bay(k):
    """One 15-degree bay: battered stone wall with a buttress, slatted windows, a covered gallery and four seat rows with a stair."""
    H = 7.5
    outer_base(k, -H, H, 5)
    ring_wall(k, -H, H)
    for a in (-2.5, 2.5):
        k.box(polar(155.3, a, 28.5), (1.3, 1.5, 27.6), "wood_dark", rot=(0, 0, a), ch=0.12)
    for c in (-5, 0, 5):
        w = 3.9 if c else 4.1
        k.arc(154.7, 155.12, 28.9, 39.1, c - w / 2, c + w / 2, "paper", n=1, glow=True, jitter=0)
        for i in range(1, 7):
            a = c - w / 2 + w * i / 7
            k.box(polar(155.35, a, 34), (0.42, 0.5, 10.4), "wood", rot=(0, 0, a), ch=0)
        k.arc(154.9, 155.5, 33.6, 34.3, c - w / 2 - 0.02, c + w / 2 + 0.02, "wood_dark", n=1)
    # buttress on the seam, with a small tiled cap
    k.push(polar(158.2, -H), (0, 0, -H))
    k.box((0, 0, 12), (6.6, 7.6, 24), "stone", ch=0.3, taper=(0.78, 0.62))
    k.solid_box((0, 0.4, 12), (6.0, 6.2, 24))
    for z in (5.2, 14.4):
        q = 1 - z / 24
        k.box((0, 0, z), (5.4 + 1.6 * q, 5.1 + 3.0 * q, 0.9), "stone_dark", ch=0.12)
    k.box((0, -0.4, 24.7), (7.2, 7.4, 1.0), "slate_tile", rot=(24, 0, 0), ch=0.2)
    k.box((0, 0.2, 25.3), (2.0, 7.2, 0.8), "ink", rot=(24, 0, 0), ch=0.15)
    k.box((0, 2.9, 33.5), (2.2, 2.2, 17), "red", ch=0.18)
    k.beam((0, 2.6, 33.4), (0, -3.0, 38.7), 0.9, 1.1, "wood_light", ch=0.1)
    k.pop()
    k.push(polar(157, 0), (0, 0, 0))  # plain crimson cloth between the buttresses
    k.banner(0, 0.6, 26.4, 5.6, 10.2, "red", arm=1.6)
    k.pop()
    # stands
    k.arc(102, 104.2, 0, 8.9, -H, H, "plaster", collide=True, jitter=0, ao=0.5)
    k.arc(101.6, 102.4, 0, 2.6, -H, H, "stone")
    k.arc(101.75, 102.4, 6.9, 8.4, -H, H, "red")
    k.arc(101.7, 104.5, 8.9, 9.7, -H, H, "stone_dark")
    for a in (-5, 0, 5):
        k.box(polar(101.9, a, 4.4), (1.4, 0.9, 8.8), "wood_dark", rot=(0, 0, a), ch=0.1)
    for i, (r0, r1, z) in enumerate(ROWS):
        z0 = ROWS[i - 1][2] - 0.6 if i else 0
        k.arc(r0, r1 + 0.3, z0, z, -H, H, lambda p, n: "wood_pale" if n.z > 0.5 else "plaster_shade", collide=True, jitter=0, group="Stone")
        k.arc(r0 - 0.35, r0 + 0.9, z - 0.55, z + 0.12, -H, H, "stone_dark")
        if i < 3:
            for s in (-1, 1):
                a = edge(4.2, r0 + 8)
                seat(k, r0 + 7.6, z, *sorted((s * a, s * H * 0.985)))
        if i:  # stair up to this row
            rise = z - ROWS[i - 1][2]
            for q in range(5):
                d = 1.5 * (5 - q)
                k.box((0, -(r0 - d / 2), z0 + 0.6 + rise * (q + 1) / 5 - rise / 10), (6.2 - 0.1 * q, d, rise / 5), "stone", ch=0)
            y = -(r0 - 7.5)
            k.solid([(x, *p) for x in (-3.1, 3.1) for p in ((y - 0.0 + 0.6, z - rise), (-r0 - 0.4, z), (-r0 - 0.4, z - rise))])
    for s in (-1, 1):  # gallery columns
        p = polar(139.8, s * 3.75)
        k.lathe([(1.15, 26), (1.2, 26.9), (0.85, 27.3)], 8, "stone_dark", c=(p.x, p.y, 0), spin=22.5)
        k.lathe([(0.78, 27), (0.72, 39.6)], 8, "red", c=(p.x, p.y, 0), spin=22.5)
        k.solid_box((p.x, p.y, 33), (1.5, 1.5, 14))
        for q in (-1, 1):
            k.beam(polar(139.8, s * 3.75, 36.2), polar(139.8, s * 3.75 + q * 1.35, 39.4), 0.55, 0.7, "wood_light", ch=0)
    k.arc(139.1, 140.5, 39.2, 41.0, -H, H, "wood_dark")
    for a in (-3.75, 3.75):
        k.beam(polar(139.8, a, 40.6), polar(152, a, 40.6), 0.8, 1.1, "wood_dark", ch=0)
    k.hanging_lantern(0, -139.8, 39.3, 1.0, 1.35, 3.0, "red")
    k.ring_roof(133, 148, 163.5, 40, 8, -H, H, "slate_tile")


def Arena_Gatehouse(k):
    """30-degree entrance: a tiled gatehouse with a bell-gable porch, the tunnel to the ring, stairs to the stands and a judges' box."""
    H, X, YF, YB = 15.0, 24.0, -164.0, -132.0
    ym = (YF + YB) / 2
    for s in (-1, 1):
        # lower block beside the tunnel
        k.box((s * 18, ym, 13), (12, YB - YF, 26), "plaster", ch=0, jitter=0, ao=0.4)
        k.solid_box((s * 18, ym, 13), (12, YB - YF, 26))
        for row in range(3):
            n = 3 if row % 2 else 2
            for i in range(n):
                k.box((s * 12 + s * (i + 0.5) * 12.3 / n, YF - 0.3, 2.35 + row * 4.65), (12.3 / n - 0.14, 1.9, 4.5), "stone", ch=0.2, jitter=0.1)
            k.box((s * 24.3, YF + 3.6, 2.35 + row * 4.65), (1.7, 7.6 - (row % 2) * 1.4, 4.5), "stone", ch=0.2, jitter=0.1)
        k.box((s * 18.2, YF - 0.3, 14.5), (13.0, 2.4, 1.1), "stone_dark", ch=0.12)
        k.box((s * 23.4, YF - 0.2, 20.2), (1.8, 1.8, 11.6), "wood_dark", ch=0.12)
        k.great_door((12.6 if s > 0 else -23.8, YF - 2.1), 0, 11.2, 17.2, 1.3, z=0.35, planks=4, both=False)
        k.pillar(s * 15.8, -174, 22.6, 1.35, n=10)
        k.beam((s * 15.8, -175.5, 21.4), (s * 15.8, YF + 0.5, 21.4), 1.2, 1.7, "wood_dark", ch=0.12)
        k.big_lantern(s * 8.6, -174, 22.3, 1.7, 3.6, 0.6)
        # ring wall, roof and rows die into the block
        a = 8.7
        lo, hi = (a, H) if s > 0 else (-H, -a)
        outer_base(k, lo, hi, 3)
        ring_wall(k, lo, hi)
        q0, q1 = (8.4, H) if s > 0 else (-H, -8.4)
        k.ring_roof(133, 148, 163.5, 40, 8, q0, q1, "slate_tile", n=2, rafters=3)
        k.arc(139.1, 140.5, 39.2, 41.0, *((9.6, H) if s > 0 else (-H, -9.6)), "wood_dark", n=2)
        p = polar(139.8, s * 11.25)
        k.lathe([(1.15, 26), (1.2, 26.9), (0.85, 27.3)], 8, "stone_dark", c=(p.x, p.y, 0), spin=22.5)
        k.lathe([(0.78, 27), (0.72, 39.6)], 8, "red", c=(p.x, p.y, 0), spin=22.5)
        k.solid_box((p.x, p.y, 33), (1.5, 1.5, 14))

        def cut(x, r0, r1):
            e = (edge(x, r0), edge(x, r1))
            return (e, (H, H)) if s > 0 else ((-H, -H), (-e[0], -e[1]))
        k.arc(102, 104.2, 0, 8.9, *cut(14.5, 102, 104.2), "plaster", collide=True, jitter=0, n=2, ao=0.5)
        k.arc(101.6, 102.4, 0, 2.6, *cut(14.5, 101.6, 102.4), "stone", n=2)
        k.arc(101.75, 102.4, 6.9, 8.4, *cut(14.5, 101.75, 102.4), "red", n=2)
        k.arc(101.7, 104.5, 8.9, 9.7, *cut(14.6, 101.7, 104.5), "stone_dark", n=2)
        for i, (r0, r1, z) in enumerate(ROWS):
            x = (24, 13.5, 13.5, 23)[i]
            z0 = 0 if i < 2 else ROWS[i - 1][2] - 0.6
            k.arc(r0, r1 + 0.3, z0, z, *cut(x, r0, r1 + 0.3), lambda p, n: "wood_pale" if n.z > 0.5 else "plaster_shade", collide=True, jitter=0, n=2, group="Stone")
            k.arc(r0 - 0.35, r0 + 0.9, z - 0.55, z + 0.12, *cut(x + 0.05, r0 - 0.35, r0 + 0.9), "stone_dark", n=2)
            if 0 < i < 3:
                r = r0 + 7.6
                seat(k, r, z, *sorted((s * edge(15.2 if i == 1 else 26, r + 2.4), s * H * 0.985)))
        # stair from the tunnel up to the first row
        for i in range(5):
            x0 = 13.9 + i * 2.04
            k.box((s * (x0 + 23.97) / 2, -110, 1.2 * i + 0.6), (23.97 - x0, 11.2 - 0.1 * i, 1.2), "stone", ch=0.1)
        k.solid([(s * x, y, z) for y in (-115.6, -104.2) for x, z in ((12.6, 0), (24.2, 6), (24.2, 0))])
        # landing between that stair and the ring wall
        rim = [(s * x, -math.sqrt(104.1 ** 2 - x * x)) for x in (14, 17.4, 20.8, 24.1)]
        plan = [(s * 24.1, -104.6), (s * 14, -104.6)] + rim
        k.add([(*p, z) for z in (0, 5.97) for p in plan], [list(range(6))[::-1], list(range(6, 12))] + [[i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i] for i in range(6)], "stone")
        k.solid([(*p, z) for z in (0, 5.97) for p in plan])
        # tunnel walls between the block and the ring, open at the stair
        for y0, y1, z0, z1 in ((-132, -115.4, 0, 18.2), (-104.8, -101.2, 0, 18.2), (-115.4, -104.8, 12.4, 18.2)):
            k.box((s * 13, (y0 + y1) / 2, (z0 + z1) / 2), (2, y1 - y0, z1 - z0), "plaster", ch=0, jitter=0, ao=0.5)
            k.solid_box((s * 13, (y0 + y1) / 2, (z0 + z1) / 2), (2, y1 - y0, z1 - z0))
        k.box((s * 13, -110.1, 12.5), (2.7, 11.4, 1.1), "red", ch=0.12)
        k.box((s * 13.2, -102.4, 12.9), (3.8, 3.6, 25.8), "stone", ch=0.3)
        k.solid_box((s * 13.2, -102.4, 13), (3.8, 3.6, 26))
        for y in (-156, -146, -136, -123):
            k.box((s * 11.7, y, 8.8), (1.0, 1.5, 17.6), "wood_dark", ch=0.12)
        for y0, y1 in ((-163.6, -132), (-132, -115.6)):  # stone footing along the walls
            k.box((s * 11.75, (y0 + y1) / 2, 1.4), (0.7, y1 - y0 - 0.1, 2.8), "stone", ch=0.12)
    # over the tunnel
    k.box((0, ym, 22.1), (24.2, YB - YF - 0.2, 7.8), "wood_dark", ch=0)
    k.solid_box((0, ym, 22.1), (24.2, YB - YF, 7.8))
    k.box((0, YF - 0.4, 19.6), (25, 2.6, 2.8), "red", ch=0.25)
    k.box((0, -117.3, 22), (28.12, 29.8, 7.8), lambda p, n: "wood_dark" if abs(n.z) > 0.5 else "plaster", ch=0, group="Plaster")
    k.solid_box((0, -117.2, 22), (28, 30, 8))
    for y in (-156, -146, -136, -123, -110):
        k.box((0, y, 17.6), (24.2, 1.36, 1.3), "wood_dark", ch=0.12)
    for y in (-151, -129.5, -116.5):
        k.hanging_lantern(0, y, 18.3, 0.5, 1.15, 2.6)
    # porch
    k.beam((-18.4, -174, 23), (18.4, -174, 23), 1.6, 2.0, "red", ch=0.2)
    top = k.bell_gable(0, -178.5, -162, 24.2, 21, 10.5, "slate_tile", th=0.8, edge=1.2, sink=0.9)
    k.emblem((0, -177.08, 28.5), 3.4)
    # upper hall
    k.rect(-X, YF, X, YB, 26, 24, front=["P", "P", ("W", 13), "P", "P"], back=["P", "P", ("D", 14), "P", "P"], right=["P", ("D", 11.4), ("W", 7.4)],
           left=[("W", 7.4), ("D", 11.4), "P"], dado=4.4, head=7.5, post_w=1.5)
    k.slab(-X + 0.9, YF + 0.9, X - 0.9, YB - 0.9, 26.04, 0.5, "wood_pale", ch=0)
    k.slab(-X + 0.9, YF + 0.9, X - 0.9, YB - 0.9, 47, 0.5, "plaster_shade", ch=0)
    k.beam((-X - 0.8, YF - 0.15, 26.2), (X + 0.8, YF - 0.15, 26.2), 1.5, 1.1, "red", ch=0.12)
    k.push((0, ym, 0))
    peak = k.irimoya(49.3, 33, 25, 21, 10, 6.4, 10.4, 2.4, "slate_tile", rib=3.6, rr=0.56, orn=2.8, rafters=5.5, th=0.8, rafter=(0.6, 0.7), beef=1.6)
    k.plate(X, 16, 50, 49.3, 33, 25, 21, 10, 6.4, 0.8)
    k.pop()
    for x in (-7, 7):
        k.lathe([(1.1, -1.05), (1.25, 0), (1.1, 1.05)], 12, "gold", c=(x, ym, peak + 0.8), rot=(90, 0, 0), hl=[0])
    # judges' box above the tunnel mouth
    k.slab(-14.4, -131.6, 14.4, -101.6, 26.02, 0.6, "wood", ch=0.1)
    k.railing((-13.6, -102.6), (13.6, -102.6), 26, 3.4)
    for s in (-1, 1):
        k.railing((s * 13.6, -102.6), (s * 13.6, -130.4), 25.98, 3.4, first=1)
        for y in (-104.4, -127.0):
            k.box((s * 12.2, y, 32.4), (1.1, 1.1, 12.8), "red", ch=0.12)
            k.solid_box((s * 12.2, y, 32.4), (1.1, 1.1, 12.8))
        k.beam((s * 12.2, -128.6, 38.9), (s * 12.2, -102.8, 38.9), 0.9, 1.2, "wood_dark", ch=0.1)
    for y in (-104.4, -127.0):
        k.beam((-14, y, 38.9), (14, y, 38.9), 1.0, 1.4, "wood_dark", ch=0.1)
    k.push((0, -115.7, 0), (0, 0, 90))
    k.roof(38.9, 16.5, 17, 7, 6.4, 1.0, col="slate_tile", th=0.6, rib=3.0, rr=0.46, nt=2, ns=8, ornament=2.0, rafters=8.0, collide=True)
    k.pop()
    k.box((0, -106.6, 28.1), (15, 2.6, 0.5), "wood_dark", ch=0.1)  # judges' table and seats
    k.box((0, -106.6, 28.4), (6.5, 3.0, 0.2), "red", ch=0.03)
    for x in (-6.6, 6.6):
        k.box((x, -106.6, 27.0), (0.7, 2.2, 2.0), "wood_dark", ch=0)
    k.solid_box((0, -106.6, 27.2), (15, 2.6, 2.4))
    for x in (-5, 0, 5):
        k.box((x, -110.4, 27.0), (2.8, 2.6, 2.0), "wood", ch=0.1)
        k.box((x, -111.6, 29.2), (2.8, 0.5, 3.4), "red", ch=0.1)
        k.solid_box((x, -110.6, 27.0), (2.8, 3.0, 2.0))
    k.push((0, -101.4, 0), (0, 0, 180))  # the emblem faces the ring
    k.box((0, 0.2, 22), (24.6, 0.9, 7.4), "red", ch=0.12)
    k.emblem((0, -0.3, 22), 3.0)
    k.pop()


def Arena_Mast(k):
    """Tall banner mast that stands on the ring roof. Four of them mark the diagonals and carry the lantern lines."""
    k.box((0, -148, 48.6), (4.2, 6.4, 2.6), "wood_dark", ch=0.25)
    k.box((0, -148, 50.4), (3.0, 3.6, 1.6), "stone_dark", ch=0.2)
    k.lathe([(0.95, 48), (0.85, 66), (0.6, 88)], 10, "red", c=(0, -148, 0))
    k.solid_box((0, -148, 68), (1.6, 1.6, 40))
    k.solid_box((0, -148, 49.6), (4.2, 5.4, 3.0))
    for z in (54, 70, 84):
        k.lathe([(0.9, -0.5), (1.08, -0.35), (1.08, 0.35), (0.9, 0.5)], 10, "gold" if z > 60 else "ink", c=(0, -148, z), hl=[1])
    for s in (-1, 1):
        k.beam((s * 5.2, -148, 48.0), (0, -148, 57), 0.6, 0.8, "wood_light", ch=0)
    k.lathe([(0.6, 88), (1.4, 88.4), (1.4, 88.9), (0.6, 89.4), (1.25, 90.6), (0.95, 91.8), (0.3, 93.8), (0, 94.4)], 10, "gold", c=(0, -148, 0), hl=[1])
    k.beam((-0.6, -148, 82.4), (9.2, -148, 82.4), 0.5, 0.6, "wood_dark")
    k.sheet(lambda u, v: (1.3 + 7.2 * u + 0.5 * v * v, -148 + 0.55 * math.sin(v * 6 + u * 1.5) * v, 82.3 - 24 * v), 4, 10, 0.16, "red", group="Details")
    for v0 in (0.86, 0.93):
        k.sheet(lambda u, v, v0=v0: (1.22 + 7.36 * u + 0.5 * v0 * v0, -148 + 0.55 * math.sin((v0 + 0.03 * v) * 6 + u * 1.5) * v0, 82.3 - 24 * (v0 + 0.03 * v)), 4, 1, 0.3,
                "gold", group="Details")
    for f in (0, 180):
        k.push((4.9, -148, 75.5), (0, 0, f))
        k.emblem((0, -0.75, 0), 2.3)
        k.pop()
    k.tube([(4.9, -149, 75.5), (4.9, -147, 75.5)], 0.6, "ink", n=6)


BAYS = [22.5 + 15 * i for i in range(10)] + [202.5 + 15 * i for i in range(10)]
ASSETS = {"Main_Gate": [(Main_Gate, [0])],
          "Exam_Arena": [(Arena_Gatehouse, [0, 180]), (Arena_Bay, BAYS), (Arena_Mast, [45, 135, 225, 315])]}
CAMS = {  # (camera, target, lens); the arena's main entrance is at the bottom (-Y)
    "Main_Gate": {"front": ((0, -330, 34), (0, 0, 46), 50), "back": ((0, 330, 34), (0, 0, 46), 50), "side": ((330, 0, 34), (0, 6, 46), 50),
                  "threequarter": ((190, -260, 120), (0, 0, 44), 50), "player": ((8, -120, 5.5), (0, 0, 36), 22), "spawn": ((-6, 100, 6), (0, 0, 36), 20),
                  "passage": ((-26, -34, 6), (30, 30, 16), 18), "dusk": ((190, -260, 120), (0, 0, 44), 50)},
    "Exam_Arena": {"front": ((0, -560, 60), (0, 0, 22), 42), "back": ((0, 560, 60), (0, 0, 22), 42), "side": ((560, 0, 60), (0, 0, 22), 42),
                   "threequarter": ((290, -420, 260), (0, -5, 5), 42), "player": ((14, -262, 5.5), (-2, -160, 30), 22), "spawn": ((0, 62, 5.5), (0, -110, 26), 18),
                   "stand": ((-104, -62, 24.5), (20, -60, 10), 18), "passage": ((-5, -170, 5.5), (2, -100, 7), 20), "stairs": ((-80, -70, 13), (-22, -122, 18), 20),
                   "dusk": ((290, -420, 260), (0, -5, 5), 42)}}


# ------------------------------------------------------------------ checks
def turned(pts, deg):
    m = Matrix.Rotation(R(deg), 3, "Z")
    return [m @ p for p in pts]


class Hulls:
    def __init__(self, hulls):
        self.hulls = hulls


def blocked(trees, boxes, step=2.0):
    """Shoot rays the long way through boxes that must stay empty."""
    out = []
    for name, axis, (x0, x1), (y0, y1), (z0, z1) in boxes:
        for label, tree in trees:
            a, b = (x0, x1) if axis == "y" else (y0, y1)
            n, m = max(2, int((b - a) / step)), max(2, int((z1 - z0) / step))
            for i in range(n + 1):
                for j in range(m + 1):
                    q, z = a + (b - a) * i / n, z0 + (z1 - z0) * j / m
                    p, v, L = (Vector((q, y0, z)), Vector((0, 1, 0)), y1 - y0) if axis == "y" else (Vector((x0, q, z)), Vector((1, 0, 0)), x1 - x0)
                    h = tree.ray_cast(p, v, L)
                    if h[0] is not None:
                        out.append([name, label] + [round(c, 1) for c in h[0]])
    return out


def walk(tree, path, step=0.5, up=2.2, head=6.0):
    """Follow a route on the collision, as a 5-stud player. Returns the first place that is too steep, too low or has no floor."""
    z = path[0][2]
    for a, b in zip(path, path[1:]):
        a, b = Vector(a[:2]), Vector(b[:2])
        n = max(1, int((b - a).length / step))
        for i in range(n + 1):
            p = a.lerp(b, i / n)
            h = max((tree.ray_cast(Vector((p.x + e, p.y + e * 0.7, z + up)), Vector((0, 0, -1)), 8) for e in (0.02, -0.03)), key=lambda q: q[0].z if q[0] else -9)
            new = h[0].z if h[0] is not None else (0.0 if z < 6 else None)  # the ground is terrain at 0
            if new is None or abs(new - z) > up:
                return ["no floor or step too high", round(p.x, 1), round(p.y, 1), round(z, 1)]
            z = max(new, 0.0)
            c = tree.ray_cast(Vector((p.x + 0.02, p.y + 0.014, z + 0.7)), Vector((0, 0, 1)), head - 0.6)
            if c[0] is not None:
                return ["ceiling too low", round(p.x, 1), round(p.y, 1), round(c[0].z, 1)]
    return ["ok, ends at height", round(z, 1)]


def check(name, parts):
    """Whole-model checks. The arena is checked as a gatehouse with its two neighbour bays, and for routes round the full ring."""
    hulls = Hulls([turned(h, a) for k, _, angles in parts for a in angles for h in k.hulls])
    hit = B.hull_tree(hulls)
    objs = []
    for k, group, angles in parts:
        for a in angles:
            if name == "Exam_Arena" and a not in (0, 22.5, 45, 337.5):
                continue
            for o in group:
                c = o.copy()
                c.data = o.data.copy()
                c.data.transform(Matrix.Rotation(R(a), 4, "Z"))
                objs.append(c)
    see, out = tree_of(objs), {}
    both = (("mesh", see), ("collision", hit))
    if name == "Main_Gate":
        boxes = [("road opening", "y", (-37.5, 37.5), (-34, 52), (0.3, 24)), ("opening to the lintel", "y", (-18, 18), (-34, 52), (0.3, 38.5))]
        boxes += [(d["name"], "x", tuple(sorted((d["x"] - 4, d["x"] + 4))), (-5, 5), (0.9, 12.4)) for d in k_of(parts).doors]
        out["blocked"] = blocked(both, boxes)
        out["routes"] = {"road": walk(hit, [(0, -40, 0), (0, 60, 0)]), "road edge": walk(hit, [(36.5, -40, 0), (36.5, 60, 0)]),
                         "east guard room": walk(hit, [(30, 0, 0), (54, 0, 0.6), (54, 6, 0.6)]), "west guard room": walk(hit, [(-30, 0, 0), (-54, 0, 0.6)]),
                         "gallery loop": walk(hit, [(-47, -13, 59.6), (47, -13, 59.6), (47, 13, 59.6), (-47, 13, 59.6), (-47, -13, 59.6)]),
                         "gallery into the lookout": walk(hit, [(47, 4.5, 59.6), (0, 4.5, 59.9), (-47, 4.5, 59.6)])}
    else:
        out["blocked"] = blocked(both, [("tunnel", "y", (-10.8, 10.8), (-186, -96), (0.4, 13)), ("tunnel stair", "x", (8, 13.9), (-114.5, -105.5), (7.2, 11.5)),
                                        ("hall to judges' box", "y", (-5, 5), (-140, -126), (26.6, 38))])
        rim = [(*polar(144, a)[:2], 26) for a in range(12, 349, 6)]
        up = [polar(105.6, 13), polar(105.6, 22.5), polar(142, 22.5)]
        out["routes"] = {"front to ring": walk(hit, [(0, -200, 0), (0, -80, 0)]), "back to ring": walk(hit, [(0, 200, 0), (0, 80, 0)]),
                         "ring to top row": walk(hit, [(0, -90, 0), (0, -110, 0), (23, -110, 0)] + [tuple(p) for p in up]),
                         "gallery, both halves": walk(hit, [p for p in rim if polar(1, 0) is not None]),
                         "gallery through the hall to the judges' box": walk(hit, [tuple(polar(144, 14, 26)), (22, -142.6, 26), (0, -142.6, 26), (0, -124, 26), (9, -120, 26)])}
        reach = max((Vector(p[:2]).length < 100 and 0.1 < p[2] < 24) for h in hulls.hulls for p in h)
        out["floor_kept_clear"] = not reach and min(Vector(v.co[:2]).length for o in objs for v in o.data.vertices if v.co.z < 24) > 100
    at = z_fight(objs, 0.62 if name == "Exam_Arena" else 0.4, every=True)[1]
    if name == "Exam_Arena":  # end faces on a seam are covered by the next module, provided the ring closes
        ring = sorted([(a - 7.5) % 360 for a in BAYS] + [(a - 15 + 15 * i) % 360 for a in (0, 180) for i in (0, 1)])
        out["ring_closes"] = ring == [7.5 * (2 * i + 1) - 7.5 + ring[0] for i in range(24)]
        seam = [h for h in at if abs((math.degrees(math.atan2(h[0], -h[1])) - 15 + 7.5) % 15 - 7.5) < 0.02]
        out["on_covered_seams"] = len(seam)
        at = [h for h in at if h not in seam]
    out["z_fight"], out["z_fight_at"] = len(at), at[:12]
    flat = Hulls([h for h in hulls.hulls if name == "Main_Gate" or all(p.y < -80 and p.x > -45 and p.x < 95 for p in h)])
    out["roof"] = B.roof_match(flat, see, hit, 38 if name == "Exam_Arena" else 46)
    return out


def k_of(parts):
    return parts[0][0]


def shoot(name, parts, folder, views):
    sc = bpy.context.scene
    kit.render([], name, (100, 40, 40), folder, setup_only=True)
    for o in [o for o in bpy.data.objects if o.name.startswith("Cube")]:  # scale figures: one by the entrance, more on the ring
        o.location.x += 52.6 + (14 if name == "Main_Gate" else 8)
        o.location.y += -46 if name == "Main_Gate" else -186
    for k, group, angles in parts:
        for a in angles:
            for o in group:
                if a == 0:
                    continue
                c = o.copy()
                c.rotation_euler = (0, 0, R(a))
                sc.collection.objects.link(c)
        if 0 not in angles:
            for o in group:
                o.hide_render = True
    if name == "Exam_Arena":  # stand-in for the packed-earth terrain floor, never exported
        bpy.ops.mesh.primitive_circle_add(radius=101.9, vertices=96, fill_type="NGON", location=(0, 0, 0.02))
        m = bpy.data.materials.new("Earth")
        m.use_nodes = True
        m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.36, 0.22, 0.11, 1)
        bpy.context.object.data.materials.append(m)
    cam, sun = sc.camera, bpy.data.objects["Sun"]
    bg = next(n for n in sc.world.node_tree.nodes if n.type == "BACKGROUND")
    glow = bpy.data.materials["NLO_Kit_Glow"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    res = int(os.environ.get("KIT_RES", 640))
    sc.render.resolution_x, sc.render.resolution_y = res, res * 5 // 8
    cam.data.clip_end = 5000
    for v in views:
        at, to, cam.data.lens = CAMS[name][v]
        dusk = v == "dusk"
        bg.inputs[0].default_value, bg.inputs[1].default_value = ((0.16, 0.2, 0.42, 1), 0.5) if dusk else ((0.62, 0.74, 0.95, 1), 0.75)
        sun.data.energy, sun.data.color = (0.7, (1, 0.55, 0.35)) if dusk else (3.4, (1, 0.93, 0.8))
        glow.default_value = 3.0 if dusk else 0.35
        cam.location, cam.rotation_euler = at, (Vector(to) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(folder, f"{name}_{v}.png")
        bpy.ops.render.render(write_still=True)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    opt = {}
    for flag in ("--render", "--views"):
        if flag in argv:
            i = argv.index(flag)
            opt[flag] = argv[i + 1]
            del argv[i:i + 2]
    folder = opt.get("--render")
    if folder:
        os.makedirs(folder, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    kit.clear()
    extend_palette(B.EXTRA, 6, 4)
    atlas = make_atlas(os.path.join(OUT, "NLO_Buildings_Palette.png"))
    for name in argv or list(ASSETS):
        kit.clear()
        path = os.path.join(OUT, name)
        os.makedirs(path, exist_ok=True)
        parts, rep = [], dict(name=name, modules={})
        for fn, angles in ASSETS[name]:
            k = Grand(fn.__name__, seed=5)
            k.rooms, k.doors = [], []
            fn(k)
            group, r = k.finish(atlas, ao_dist=7.0, split=True)
            for o in bpy.data.objects:
                o.select_set(o in group)
            base = os.path.join(path, fn.__name__)
            bpy.ops.export_scene.gltf(filepath=f"{base}_v{VERSION}.glb", export_format="GLB", use_selection=True, export_yup=True)
            r["collision_solids"] = export_hulls(k, f"{base}_Collision_v{VERSION}.glb")
            pts = [p for h in k.hulls for p in h]
            lo, hi = ([f(p[i] for p in pts) for i in range(3)] for f in (min, max))
            r.update(about=fn.__doc__, total=sum(r["tris"].values()), copies=len(angles), angles=angles, rooms=k.rooms, doors=k.doors,
                     centre=[*r["centre_xy"], round(r["base_z"] + r["size"][2] / 2, 2)], collision_size=[round(b - a, 2) for a, b in zip(lo, hi)],
                     collision_centre=[round((a + b) / 2, 2) for a, b in zip(lo, hi)])
            rep["modules"][fn.__name__] = r
            parts.append((k, group, angles))
            print("MOD", fn.__name__, json.dumps({q: r[q] for q in ("total", "tris", "size", "base_z", "open_edges", "degenerate", "floating", "floating_at", "pieces",
                                                                     "collision_solids")}), flush=True)
        rep["triangles_placed"] = sum(m["total"] * m["copies"] for m in rep["modules"].values())
        rep["test"] = check(name, parts)
        print("ALL", name, rep["triangles_placed"], json.dumps(rep["test"]), flush=True)
        with open(os.path.join(path, "report.json"), "w") as f:
            json.dump(rep, f, indent=1)
        if folder:
            shoot(name, parts, folder, opt.get("--views", "front,back,side,threequarter,player,dusk").split(","))


if __name__ == "__main__":
    main()
