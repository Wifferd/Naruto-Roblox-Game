"""NLO landmark buildings v3: Ninja Academy, Library and Hospital.

Run:  blender -b -P tools/blender/build_landmark_buildings.py -- [--render DIR] [--views a,b] [Building ...]
  or: python tools/blender/build_landmark_buildings.py ...      (with the `bpy` module)

Each building is a hollow shell: open doorways and empty ground-floor rooms, so the interiors already in Studio can move in.
Writes assets/blender/buildings/<Name>/<Name>_v1.glb (one mesh per material), <Name>_Collision_v1.glb (convex solids) and report.json.
"""
import json
import math
import os
import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_village_kit as kit  # noqa: E402
from nlo_arch import Arch  # noqa: E402
from nlo_kit import export_hulls, extend_palette, make_atlas, tree_of, z_fight  # noqa: E402

OUT = os.path.join(HERE, "..", "..", "assets", "blender", "buildings")
VERSION = 1
R = math.radians
F = 1.8  # ground-floor level
BUILDINGS = {}
EXTRA = {"sage": (122, 142, 122), "wood_pale": (208, 172, 124), "plaster_shade": (216, 200, 172), "leaf_gold": (190, 152, 62)}


def building(fn):
    BUILDINGS[fn.__name__] = fn
    return fn


def room(k, name, x0, y0, x1, y1, h=14.4):
    """Floor, ceiling and the record of one clear room."""
    k.slab(x0, y0, x1, y1, F + 0.02, 0.5, "wood_pale", ch=0)
    k.slab(x0, y0, x1, y1, F + h + 0.5, 0.5, "plaster_shade", ch=0)
    k.rooms.append(dict(name=name, x=[x0 + 1, x1 - 1], y=[y0 + 1, y1 - 1], floor=F, height=h))


def door(k, name, x, y, axis, w=14.0):
    """Record a doorway for the clearance test. axis is the direction you walk through it."""
    k.doors.append(dict(name=name, x=x, y=y, axis=axis, w=w))


def shrub(k, x, y, s=1.0, col="moss"):
    k.rock((x, y, -0.15), (1.25 * s, 1.15 * s, 1.35 * s), col, moss=False, sub=1, cuts=5, rot=k.rng.uniform(0, 360), group="Details")


# ------------------------------------------------------------------ Academy
@building
def Ninja_Academy(k):
    """School hall with a bell turret, a deep porch on the courtyard and a separate dojo wing. Reads as a school from the avenue."""
    X0, X1, Y0, Y1 = -60.0, 32.0, -13.0, 29.0
    cx = (X0 + X1) / 2
    k.plinth(X0 - 5, Y0 - 6, X1 + 1, Y1 + 2, F - 0.02)
    k.plinth(X1 - 1, -22, 64, Y1 + 1.4, F - 0.02)
    room(k, "Classroom hall", X0, Y0, X1, Y1)
    room(k, "Dojo", X1, -20, 62, 28)
    # ground floor
    k.rect(X0, Y0, X1, Y1, F, 16, front=["P", "P", "W", "P", ("D", 14), "P", "W", "P", "P"], back=["P", "W", "P", "P", "W", "P", "P", "W", "P"],
           left=["P", "W", "W", "P"])
    k.facade((X1, Y0), (X1, Y1), F, 16, ["W", ("D", 14), "W"], dado=0, head=2.4)
    door(k, "Main entrance", cx, Y0, "y")
    door(k, "Hall to dojo", X1, 8, "x")
    # veranda along the courtyard side
    for i in range(18):
        w = (X1 - X0 + 4) / 18
        k.box((X0 - 4 + (i + 0.5) * w, Y0 - 2.7, F + 0.1), (w - 0.08, 5.6, 0.3), "wood", ch=0, jitter=0.1)
    k.solid_box((cx - 2, Y0 - 2.7, F + 0.1), (X1 - X0 + 4, 5.6, 0.3))
    for x in (X0 - 3.4, X0 + 9, X0 + 21.5, cx - 11, cx + 11, X1 - 21.5, X1 - 9):
        k.box((x, Y0 - 5, F + 7.2), (0.9, 0.9, 14.4), "red", ch=0.1)
        k.box((x, Y0 - 5, F + 0.55), (1.3, 1.3, 0.8), "ink", ch=0)
        k.beam((x, Y0 - 5, F + 12), (x, Y0 - 0.2, F + 14), 0.4, 0.55, "wood_light", ch=0)
        k.solid_box((x, Y0 - 5, F + 7.2), (0.9, 0.9, 14.4))
    k.beam((X0 - 4.4, Y0 - 5, F + 14.1), (X1 + 0.5, Y0 - 5, F + 14.1), 0.7, 0.9, "wood_dark")
    for a, b in ((X0 - 3.4, cx - 11), (cx + 11, X1 - 0.8)):
        k.railing((a, Y0 - 5), (b, Y0 - 5), F + 0.2, 2.6, col="wood_dark")
    # roof between the storeys, then the upper floor
    k.push((cx, 8, 0))
    k.roof(F + 15.4, 52, 27, 43.6, 3.6, 1.0, col="terracotta", th=0.5, rib=3.0, rr=0.46, nt=2, ns=8, ornament=1.6, ridge=False, ty=18.6, rafters=5.0,
           soffit="wood_dark", collide=True)
    k.plate(46, 21, F + 16, F + 15.4, 52, 27, 43.6, 18.6, 3.6)
    k.pop()
    k.rect(cx - 43, -10, cx + 43, 26, F + 17.4, 12.6, front=["W", "P", "P", "P", "R", "P", "P", "P", "W"], back=["P", "P", "W", "P", "P", "P", "W", "P", "P"],
           right=["P", "W", "P"], left=["P", "W", "P"], dado=3.4, head=2.0, fine=False)
    k.push((cx, 8, 0))
    top = k.irimoya(F + 29.6, 49.5, 24.5, 38, 12.5, 4.6, 8.2, 1.5, "terracotta", orn=2.2)
    k.plate(43, 18, F + 30, F + 29.6, 49.5, 24.5, 38, 12.5, 4.6, 0.6)
    k.pop()
    # bell turret on the ridge
    k.box((cx, 8, top - 0.6), (11.5, 11.5, 4.2), "wood_dark", ch=0.15)
    k.solid_box((cx, 8, top - 0.6), (11.5, 11.5, 4.2))
    t = top + 1.5
    k.box((cx, 8, t + 0.1), (13, 13, 0.6), "ink", ch=0.12)
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box((cx + sx * 5, 8 + sy * 5, t + 3.9), (0.9, 0.9, 7.2), "red", ch=0.1)
        k.beam((cx + sx * 5, 3, t + 7.1), (cx + sx * 5, 13, t + 7.1), 0.7, 0.9, "wood_dark", ext=0.8, ch=0)
        k.beam((cx - 5, 8 + sx * 5, t + 7.1), (cx + 5, 8 + sx * 5, t + 7.1), 0.7, 0.9, "wood_dark", ext=0.8, ch=0)
        k.railing((cx + sx * 5, 3), (cx + sx * 5, 13), t + 0.4, 2.2)
        k.railing((cx - 5, 8 + sx * 5), (cx + 5, 8 + sx * 5), t + 0.4, 2.2)
    k.beam((cx - 5, 8, t + 7.0), (cx + 5, 8, t + 7.0), 0.6, 0.7, "wood_dark")
    k.tube([(cx, 8, t + 6.9), (cx, 8, t + 5.6)], 0.16, "iron")
    k.lathe([(0.35, 5.8), (1.1, 5.4), (1.35, 4.7), (1.45, 3.2), (1.6, 2.7), (1.9, 2.2), (1.7, 2.1), (1.3, 2.5)], 14, "gold", c=(cx, 8, t), hl=[4], tone=-0.1)
    k.push((cx, 8, 0))
    k.roof(t + 6.2, 9, 9, 0.6, 5, 1.2, rib=1.7, rr=0.3, th=0.4, ornament=1.3, rafters=4.0, soffit="wood_dark", collide=True, col="terracotta")
    k.pop()
    k.lathe([(0.8, 0), (0.95, 0.3), (0.45, 0.6), (0.7, 1.2), (0.6, 1.7), (0.15, 2.8), (0, 3.0)], 10, "gold", c=(cx, 8, t + 11.6), hl=[2])
    # entrance porch, gable to the courtyard
    for sx in (-1, 1):
        for y in (-29.0, -19.5):
            k.box((cx + sx * 10, y, F + 7.4), (1.4, 1.4, 14.8), "red", ch=0.14)
            k.box((cx + sx * 10, y, F + 0.6), (2.1, 2.1, 1.2), "stone_dark", ch=0.15)
            k.solid_box((cx + sx * 10, y, F + 7.4), (1.4, 1.4, 14.8))
        k.beam((cx + sx * 10, -30.5, F + 14.6), (cx + sx * 10, -14, F + 14.6), 0.9, 1.2, "wood_dark")
    k.beam((cx - 12, -29, F + 13.2), (cx + 12, -29, F + 13.2), 0.9, 1.5, "wood_dark")
    k.plinth(cx - 13, -31, cx + 13, -18.6, F - 0.02)
    k.stairs(cx, -31, 18, F, 3)
    k.push((cx, -23, 0), (0, 0, -90))
    k.roof(F + 14.6, 10.5, 15, 10.5, 9.2, 0.7, col="terracotta", th=0.5, rib=2.6, rr=0.42, gable=True, ornament=2.0, rafters=5.0, soffit="wood_dark",
           collide=True)
    k.gable_wall(7.4, F + 14.6, 12, F + 14.6, 15, 9.2)
    k.plate(8.4, 10.5, F + 15.2, F + 14.6, 10.5, 15, 10.5, 0, 9.2, sides="NS", col="wood_dark")
    k.pop()
    k.box((cx, -22, F + 15.5), (19.4, 17, 0.3), "wood_light", ch=0)  # porch ceiling
    k.emblem((cx, -31.25, F + 18.6), 2.7)
    k.noren(cx, Y0 - 0.45, 11.9, F + 14.8, 2.5, "navy", 4)
    for sx in (-1, 1):
        k.hanging_lantern(cx + sx * 6.6, -29, F + 12.6, 0.9, 1.2, 2.8, "red")
        k.banner(cx + sx * 28.5, Y0 - 5.45, F + 13.85, 3.4, 9.8, "red")
    # dojo wing
    k.facade((X1, -20), (62, -20), F, 16, ["L", ("D", 14), "L"], dado=3.4)
    door(k, "Dojo entrance", 47, -20, "y")
    k.stairs(47, -22, 16, F, 3)
    k.facade((62, -20), (62, 28), F, 16, ["L", "L", "W", "L", "L"], dado=3.4)
    k.facade((62, 28), (X1, 28), F, 16, ["W", "L", "W"], dado=3.4)
    k.facade((X1, -13), (X1, -20), F, 16, ["W"], dado=3.4)
    k.push((47, 4, 0), (0, 0, -90))
    k.roof(F + 15.6, 28.5, 19.5, 28.5, 11.5, 0.9, col="terracotta", th=0.55, rib=3.0, rr=0.46, gable=True, ornament=2.2, rafters=5.0, soffit="wood_dark",
           collide=True)
    for s in (-1, 1):
        k.gable_wall(s * 24.2, F + 15.4, 15.4, F + 15.6, 19.5, 11.5, 0.55)
    k.plate(24, 15, F + 16, F + 15.6, 28.5, 19.5, 28.5, 0, 11.5, 0.55, sides="NS")
    k.pop()
    k.round_window((47, -20.6, F + 20.2), 2.3, "red", 0.9)
    k.noren(47, -20.45, 11.9, F + 14.8, 2.5, "red", 4)
    # courtyard edge: practice posts and planting
    for i in range(5):
        x = 38 + i * 4.6 - 44 * 0
        if abs(x - 47) < 9:
            continue
        k.lathe([(0.45, 0), (0.42, 5.4), (0.5, 5.5), (0.4, 5.7)], 9, "wood", c=(x, -26, 0))
        for z in (3.0, 4.2):
            k.lathe([(0.45, -0.35), (0.6, -0.2), (0.6, 0.2), (0.45, 0.35)], 9, "rope", c=(x, -26, z))
        k.solid_box((x, -26, 2.8), (1, 1, 5.6))
    for x, s in ((-62, 1.3), (-57, 1.0), (-44, 1.2), (-39.5, 0.9), (13, 1.2), (18, 0.95), (26, 1.25)):
        shrub(k, x, -21.6, s, "moss" if s > 1 else "leaf_gold")


# ------------------------------------------------------------------ Library
@building
def Library(k):
    """Fireproof scroll storehouse: thick white walls on a tile-lattice base, a lit roof lantern, and a low reading room beside it."""
    X0, X1, Y0, Y1 = -26.0, 8.0, -16.0, 24.0
    cx = (X0 + X1) / 2
    k.plinth(X0 - 2, Y0 - 2, X1 + 1, Y1 + 2, F - 0.02)
    k.plinth(X1 - 1, -13, 31, 23, F - 0.02)
    room(k, "Scroll store", X0, Y0, X1, Y1)
    room(k, "Reading room", X1, -11, 29, 21, 12.3)
    st = dict(dado=0, skirt=7.0, post="plaster", post_w=1.7)
    k.rect(X0, Y0, X1, Y1, F, 16.6, front=["W", ("D", 14), "W"], back=["W", "S", "W"], left=["S", "W", "S"], **st)
    k.facade((X1, Y0), (X1, Y1), F, 16.6, [("W", 14), ("D", 13), "W"], dado=0, post="wood_dark")
    door(k, "Main entrance", cx, Y0, "y")
    door(k, "Store to reading room", X1, 4.5, "x", 13)
    # string course and upper storey
    for a, b in (((X0, Y0), (X1, Y0)), ((X1, Y0), (X1, Y1)), ((X1, Y1), (X0, Y1)), ((X0, Y1), (X0, Y0))):
        k.beam((*a, F + 16.9), (*b, F + 16.9), 1.9, 0.7, "stone_dark", ext=0.9)
    k.rect(X0, Y0, X1, Y1, F + 16.6, 11.4, front=["S", "S"], right=["S", "W", "S"], back=["S", "S"], left=["S", "S", "S"], dado=0, post="plaster",
           post_w=1.7)
    k.push((cx, 4, 0), (0, 0, -90))
    top = k.roof(F + 27.6, 24.5, 21.5, 24.5, 12.5, 0.9, col="slate_tile", th=0.7, rib=2.9, rr=0.5, gable=True, ornament=2.3, rafters=5.0,
                 soffit="wood_dark", collide=True)
    for s in (-1, 1):
        k.gable_wall(s * 19.2, F + 27.4, 17, F + 27.6, 21.5, 12.5, 0.7)
    k.plate(20, 17, F + 28, F + 27.6, 24.5, 21.5, 24.5, 0, 12.5, 0.7, sides="NS")
    k.pop()
    k.round_window((cx, Y0 - 0.7, F + 32.2), 2.6, "ink", 1.0)
    # lit roof lantern along the ridge
    k.box((cx, 4, top + 0.2), (7.6, 17, 4.6), "wood_dark", ch=0.12)
    k.box((cx, 4, top + 2.0), (7.9, 16, 2.2), "paper", ch=0, glow=True, jitter=0)
    for i in range(9):
        k.box((cx, -3.6 + i * 1.9, top + 2.0), (8.2, 0.3, 2.3), "wood_dark", ch=0)
    k.box((cx, 4, top + 3.3), (8.6, 17.6, 0.5), "wood_dark", ch=0.1)
    k.solid_box((cx, 4, top + 1), (8.2, 17, 5))
    k.push((cx, 4, 0), (0, 0, -90))
    k.roof(top + 3.6, 11, 6.6, 11, 3.6, 0.5, col="slate_tile", th=0.4, rib=1.9, rr=0.32, gable=True, ornament=1.5, soffit="wood_dark", collide=True)
    for s in (-1, 1):
        k.gable_wall(s * 8.4, top + 3.4, 5, top + 3.6, 6.6, 3.6, 0.4)
    k.plate(8.6, 4.2, top + 3.5, top + 3.6, 11, 6.6, 11, 0, 3.6, 0.4, sides="NS", col="wood_dark")
    k.pop()
    # vault doors, folded open against the wall
    for sx in (-1, 1):
        for i, (w, d) in enumerate(((6.4, 0.6), (5.6, 1.1), (4.8, 1.6))):
            k.box((cx + sx * 10.6, Y0 - 0.05 - d / 2, F + 6.6), (w, d, 13.0 - i * 0.9), "plaster", ch=0.12, tone=0.03 * i)
        k.box((cx + sx * 10.6, Y0 - 1.75, F + 6.6), (4.1, 0.24, 10.2), "ink", ch=0.05)
        for z in (3.0, 10.2):
            k.box((cx + sx * 10.6, Y0 - 1.9, F + z), (4.4, 0.2, 0.6), "iron", ch=0)
        k.lathe([(0.75, -0.12), (0.95, 0), (0.75, 0.12), (0.5, 0.12), (0.5, -0.12), (0.75, -0.12)], 12, "gold", c=(cx + sx * 9.3, Y0 - 1.95, F + 6.6), rot=(90, 0, 0))
        k.solid_box((cx + sx * 10.6, Y0 - 1.2, F + 6.6), (6.4, 1.8, 13))
    # porch
    k.plinth(cx - 9.6, Y0 - 13, cx + 9.6, Y0 - 1.4, F - 0.02)
    k.stairs(cx, Y0 - 13, 13, F, 3)
    for sx in (-1, 1):
        k.box((cx + sx * 8, Y0 - 11.4, F + 7.3), (1.1, 1.1, 14.6), "wood_dark", ch=0.12)
        k.box((cx + sx * 8, Y0 - 11.4, F + 0.5), (1.7, 1.7, 1.0), "stone_dark", ch=0.12)
        k.solid_box((cx + sx * 8, Y0 - 11.4, F + 7.3), (1.1, 1.1, 14.6))
        k.beam((cx + sx * 8, Y0 - 12.4, F + 14.7), (cx + sx * 8, Y0, F + 14.7), 0.8, 1.0, "wood_dark")
        k.beam((cx + sx * 8, Y0 - 11.4, F + 11.2), (cx + sx * 4.6, Y0 - 11.4, F + 13.6), 0.45, 0.6, "wood_light", ch=0)
    k.beam((cx - 9.6, Y0 - 11.4, F + 14.1), (cx + 9.6, Y0 - 11.4, F + 14.1), 0.9, 1.3, "wood_dark")
    k.push((cx, Y0 - 7.4, 0))
    k.roof(F + 15.0, 12, 7.5, 12, 4.6, 0.6, col="slate_tile", th=0.5, rib=2.6, rr=0.42, gable=True, ornament=1.6, rafters=4.0, soffit="wood_dark",
           collide=True)
    for s in (-1, 1):
        k.gable_wall(s * 9.6, F + 14.9, 6, F + 15.0, 7.5, 4.6)
    k.plate(9.6, 4.5, F + 14.7, F + 15.0, 12, 7.5, 12, 0, 4.6, sides="NS", col="wood_dark")
    k.pop()
    # sign: a carved wooden scroll
    y, z = Y0 - 12.05, F + 13.85
    k.box((cx, y, z), (8.4, 0.5, 1.9), "bone", ch=0.08, group="Details")
    for s in (-1, 1):
        k.lathe([(0.45, -1.2), (0.62, -1.1), (0.62, 1.1), (0.45, 1.2)], 12, "straw", c=(cx + s * 4.3, y - 0.1, z))
        for q in (-1, 1):
            k.lathe([(0.26, 0), (0.36, 0.1), (0.26, 0.3), (0, 0.38)], 10, "red", c=(cx + s * 4.3, y - 0.1, z + q * 1.15), rot=(0 if q > 0 else 180, 0, 0), group="Details")
    for i, w in enumerate((5.6, 6.2, 4.4)):
        k.box((cx - (6.2 - w) / 2, y - 0.3, z + 0.5 - i * 0.5), (w, 0.12, 0.17), "ink", ch=0, group="Details")
    k.hanging_lantern(cx - 5.4, Y0 - 11.4, F + 13.4, 0.5, 1.05, 2.4)
    k.hanging_lantern(cx + 5.4, Y0 - 11.4, F + 13.4, 0.5, 1.05, 2.4)
    # reading room
    k.facade((X1, -11), (29, -11), F, 14, ["L", "L", "L"], dado=3.2)
    k.facade((29, -11), (29, 21), F, 14, ["L", "L", "L", "L"], dado=3.2)
    k.facade((29, 21), (X1, 21), F, 14, ["W", "L", "W"], dado=3.2)
    k.push((19.6, 5, 0), (0, 0, -90))
    k.roof(F + 13.7, 20.5, 12.1, 13, 6.6, 1.0, col="slate_tile", th=0.5, rib=2.8, rr=0.44, ornament=1.8, rafters=5.0, soffit="wood_dark", collide=True)
    k.pop()
    k.push((19.6, 5, 0), (0, 0, -90))
    k.plate(16, 9.4, F + 14, F + 13.7, 20.5, 12.1, 13, 0, 6.6)
    k.pop()
    # engawa with a book-airing rack
    for i in range(9):
        k.box((8.9 + i * 2.45, -13.2, F + 0.08), (2.36, 3.8, 0.3), "wood", ch=0, jitter=0.1)
    for x, s, c in ((-29.5, 1.2, "moss"), (-28.8, 0.9, "leaf_gold"), (12, 1.0, "moss"), (16, 1.25, "moss"), (21, 0.9, "leaf_gold"), (26, 1.15, "moss")):
        shrub(k, x, -17.2 if x > 0 else -14 - 4 * s, s, c)
    k.rock((-30.5, 8, 0), (2.0, 1.7, 2.2), "stone", rot=40)


# ------------------------------------------------------------------ Hospital
@building
def Hospital(k):
    """Three-storey healing house with two wings around a herb garden. White walls, pale timber, sage tiles and a gourd sign."""
    T = dict(wood="wood", post="wood_light", frame="wood_dark")
    CX, CY0, CY1 = 21.0, -8.0, 34.0
    WX, WY0, WY1 = 45.0, -28.0, 34.0
    k.plinth(-CX - 1, CY0 - 2, CX + 1, CY1 + 2, F - 0.02)
    room(k, "Reception", -CX, CY0, CX, CY1)
    for s, n in ((-1, "West ward"), (1, "East ward")):
        x0, x1 = sorted((s * CX, s * WX))
        k.plinth(x0 - (2 if s < 0 else 0), WY0 - 2, x1 + (2 if s > 0 else 0), WY1 + 2, F - 0.02)
        room(k, n, x0, WY0, x1, WY1)
    # centre block
    k.facade((-CX, CY0), (CX, CY0), F, 16, ["W", "P", ("D", 16), "P", "W"], **T)
    door(k, "Main entrance", 0, CY0, "y", 16)
    k.facade((CX, CY1 - 0.08), (-CX, CY1 - 0.08), F, 16, ["P", "W", "P", "W", "P"], **T)
    k.push((0, 13, 0))
    k.roof(F + 15.4, 26, 25.6, 20.6, 3.2, 0.7, col="sage", th=0.5, rib=3.0, rr=0.46, ns=8, nt=2, ornament=1.4, ridge=False, ty=20.6, rafters=5.0, soffit="wood_light",
           collide=True)
    k.plate(21, 21, F + 16, F + 15.4, 26, 25.6, 20.6, 20.6, 3.2)
    k.pop()
    k.rect(-20, -7, 20, 33, F + 17.2, 12.2, front=["W", "P", ("D", 12), "P", "W"], right=["W", "P", "W", "P", "W"], back=["W", "P", "W", "P", "W"],
           left=["W", "P", "W", "P", "W"], dado=0, head=2.0, fine=False, **T)
    k.slab(-19, -6, 19, 32, F + 17.6, 0.4, "wood_pale", ch=0)
    k.slab(-19, -6, 19, 32, F + 29.0, 0.4, "plaster_shade", ch=0)
    k.push((0, 13, 0))
    k.roof(F + 28.6, 24.5, 24.5, 18.6, 3.0, 0.8, col="sage", th=0.5, rib=3.0, rr=0.46, ns=8, nt=2, ornament=1.4, ridge=False, ty=18.6, rafters=5.0,
           soffit="wood_light", collide=True)
    k.plate(20, 20, F + 29.4, F + 28.6, 24.5, 24.5, 18.6, 18.6, 3.0)
    k.pop()
    k.rect(-18, -5, 18, 31, F + 30.4, 10.2, front=["W", "P", "R", "P", "W"], right=["W", "P", "W"], back=["W", "P", "W"], left=["W", "P", "W"], dado=0,
           head=1.8, fine=False, **T)
    k.push((0, 13, 0))
    top = k.irimoya(F + 40.2, 24, 24, 15.5, 12.5, 4.4, 7.4, 1.5, "sage", orn=2.1, soffit="wood_light")
    k.plate(18, 18, F + 40.6, F + 40.2, 24, 24, 15.5, 12.5, 4.4, 0.6)
    k.pop()
    k.lathe([(0.9, 0), (1.05, 0.4), (0.5, 0.8), (0.85, 1.6), (0.7, 2.2), (0.2, 3.4), (0, 3.6)], 10, "gold", c=(0, 13, top + 0.9), hl=[2])
    # balcony over the entrance, with linen airing
    z = F + 18.6
    k.slab(-15, -14.5, 15, -6.5, z, 0.7, "wood_light", ch=0.1)
    for x in (-14, -5, 5, 14):
        k.beam((x, -14, z - 0.6), (x, -7, z - 0.6), 0.6, 0.8, "wood_dark", ch=0)
    k.railing((-14.6, -14.1), (14.6, -14.1), z, 3.2, "wood_light")
    for s in (-1, 1):
        k.railing((s * 14.6, -14.1), (s * 14.6, -7.4), z - 0.02, 3.2, "wood_light", first=1)
        for x in (8.2, 14.0):
            k.box((s * x, -12.4, z + 4.2), (0.35, 0.35, 8.4), "wood_dark", ch=0)
        k.beam((s * 7.6, -12.4, z + 8.2), (s * 14.6, -12.4, z + 8.2), 0.3, 0.3, "wood_dark", ch=0)
        for i, w in enumerate((2.5, 2.3)):
            x = s * (9.6 + i * 2.8)
            k.sheet(lambda u, v, x=x, w=w, i=i: (x - w / 2 + w * u, -12.4 + 0.22 * math.sin(u * 7 + i * 2) * (0.3 + 0.7 * v), z + 8.4 - (4.4 + 0.6 * i) * v), 10, 4, 0.12,
                    "bone", group="Details")
    # entrance porch
    k.plinth(-14, -17, 14, -9.6, F - 0.02)
    k.stairs(0, -17, 20, F, 3)
    for x in (-12.5, 12.5):
        k.box((x, -15.4, F + 9), (1.3, 1.3, 18), "wood_light", ch=0.14)
        k.box((x, -15.4, F + 0.6), (2.0, 2.0, 1.2), "stone_dark", ch=0.14)
        k.solid_box((x, -15.4, F + 9), (1.3, 1.3, 18))
        k.beam((x, -15.4, F + 11), (x * 0.6, -15.4, F + 14.4), 0.5, 0.7, "wood_dark", ch=0)
    k.beam((-14, -15.4, F + 15.2), (14, -15.4, F + 15.2), 0.9, 1.5, "wood_dark")
    k.noren(0, CY0 - 0.45, 13.9, F + 14.8, 2.5, "sage", 5)
    # gourd sign: the healer's medicine flask
    gx, gy, gz = 0, -16.6, F + 11.2
    k.tube([(gx, -15.6, F + 14.6), (gx, gy, F + 14.4)], 0.18, "iron", n=6)
    k.tube([(gx, gy, F + 14.4), (gx, gy, gz + 2.5)], 0.08, "ink", n=4)
    k.lathe([(0, -1.6), (0.9, -1.45), (1.45, -0.7), (1.4, 0.1), (0.8, 0.75), (0.55, 1.0), (0.85, 1.45), (0.85, 1.9), (0.45, 2.3), (0.25, 2.5), (0.3, 2.8), (0, 2.85)],
            14, "straw", c=(gx, gy, gz + 0.2), group="Details")
    k.lathe([(0.55, 1.05), (0.78, 1.2), (0.6, 1.36)], 12, "red", c=(gx, gy, gz + 0.05), group="Details")
    for s in (-1, 1):
        k.hanging_lantern(s * 7.6, -15.4, F + 14.5, 0.5, 1.15, 2.6)
    # wings
    for s in (-1, 1):
        side = ["W", "P", "W", "P", "W", "P", "W"]
        x0, x1 = sorted((s * CX, s * WX))
        k.facade((x0, WY0), (x1, WY0), F, 16, [("W", 5), "P", ("W", 5)], **T)
        k.facade((x1, WY1), (x0, WY1), F, 16, ["W", "P", "W"], **T)
        inner = [("W", 5), ("P", 10), ("W", 19), ("D", 14), "W"]
        if s > 0:
            k.facade((WX, WY0), (WX, WY1), F, 16, side, **T)
            k.facade((CX, WY1), (CX, WY0), F, 16, inner[::-1], **T)
        else:
            k.facade((-WX, WY1), (-WX, WY0), F, 16, side, **T)
            k.facade((-CX, WY0), (-CX, WY1), F, 16, inner, **T)
        door(k, f"Reception to {'east' if s > 0 else 'west'} ward", s * CX, WY0 + 41, "x")
        c = s * (CX + WX) / 2
        k.push((c, 3, 0))
        k.roof(F + 15.4, 16.5, 35.5, 11.6, 3.0, 0.8, col="sage", th=0.5, rib=3.0, rr=0.46, ns=8, nt=2, ornament=1.4, ridge=False, ty=30.6, rafters=5.0,
               soffit="wood_light", collide=True)
        k.plate(12, 31, F + 16, F + 15.4, 16.5, 35.5, 11.6, 30.6, 3.0)
        k.pop()
        k.rect(c - 11, WY0 + 1, c + 11, WY1 - 1, F + 17.0, 11.6, front=[("W", 4), "P", ("W", 4)], right=["W", "P", "W", "P", "W", "P", "W"], back=["W", "P", "W"],
               left=["W", "P", "W", "P", "W", "P", "W"], dado=0, head=2.0, fine=False, **T)
        k.push((c, 3, 0), (0, 0, -90))
        k.irimoya(F + 28.2, 34.35, 15.5, 26, 7.6, 3.4, 5.4, 1.2, "sage", orn=1.8, soffit="wood_light")
        k.plate(30, 11, F + 28.6, F + 28.2, 34.35, 15.5, 26, 7.6, 3.4, 0.6)
        k.pop()
    # herb garden
    for sx in (-1, 1):
        for y in (-25.5, -20.5):
            x = sx * 14.6
            k.box((x, y, 0.6), (9, 3.4, 1.2), "wood_dark", ch=0.1)
            k.box((x, y, 1.12), (8.3, 2.7, 0.3), "wood", tone=-0.3, ch=0)
            k.solid_box((x, y, 0.6), (9, 3.4, 1.2))
            for i in range(5):
                px = x - 3.4 + i * 1.7
                col = ("moss", "leaf_gold", "moss", "bone", "moss")[(i + (y > -22)) % 5]
                for j in range(5):
                    a = 72 * j + k.rng.uniform(-14, 14)
                    c, q, h = math.cos(R(a)), math.sin(R(a)), k.rng.uniform(1.0, 1.5)
                    k.sweep([(px, y, 1.15), (px + 0.35 * c, y + 0.35 * q, 1.2 + h * 0.6), (px + 0.85 * c, y + 0.85 * q, 1.2 + h)],
                            [(-0.2, -0.04), (0.2, -0.04), (0, 0.08)], col if j % 2 else "moss", scale=[0.7, 1.2, 0.12], tone=0.05, group="Details")
    for i in range(5):
        k.box((k.rng.uniform(-0.6, 0.6), -23.4 - i * 2.6, 0.1), (5.5 - 0.5 * (i % 2), 2.1, 0.3), "stone", rot=(0, 0, k.rng.uniform(-5, 5)), ch=0.1, jitter=0.1)
    for x, y, s, c in ((-49, -24, 1.3, "moss"), (-49.5, -8, 1.0, "leaf_gold"), (-49, 12, 1.25, "moss"), (49, -24, 1.0, "leaf_gold"), (49.5, -5, 1.3, "moss"), (49, 15, 1.1, "moss"),
                       (-36, -32, 1.1, "moss"), (36, -32, 1.2, "moss")):
        shrub(k, x, y, s, c)


# ------------------------------------------------------------------ checks
def hull_tree(k):
    import bmesh
    v, f = [], []
    for pts in k.hulls:
        bm = bmesh.new()
        for p in pts:
            bm.verts.new(p)
        bmesh.ops.convex_hull(bm, input=bm.verts)
        bm.verts.index_update()
        b = len(v)
        v += [q.co.copy() for q in bm.verts]
        f += [[b + q.index for q in t.verts] for t in bm.faces]
        bm.free()
    return BVHTree.FromPolygons(v, f)


def roof_match(k, see, hit, zmin):
    """Compare roof collision with the visible roof, straight down on a grid."""
    # drop test: from above, visible surface against collision surface
    pts = [p for t in k.hulls for p in t]
    x0, x1 = min(p.x for p in pts), max(p.x for p in pts)
    y0, y1 = min(p.y for p in pts), max(p.y for p in pts)
    gaps, miss, n, steep, off = [], 0, 0, 0.0, []
    for i in range(70):
        for j in range(60):
            p = Vector((x0 + (x1 - x0) * (i + 0.5) / 70, y0 + (y1 - y0) * (j + 0.5) / 60, 200))
            a, b = see.ray_cast(p, Vector((0, 0, -1))), hit.ray_cast(p, Vector((0, 0, -1)))
            if a[0] is None or a[0].z < zmin:
                continue
            n += 1
            if b[0] is None or abs(b[0].z - a[0].z) > 4:
                miss += 1
                off.append([round(p.x), round(p.y), round(a[0].z, 1), None if b[0] is None else round(b[0].z, 1)])
            else:
                gaps.append(abs(a[0].z - b[0].z))
                if b[1].z > 0.1:
                    steep = max(steep, math.degrees(math.acos(min(1, b[1].z))))
    gaps.sort()
    return dict(samples=n, over_4_studs_off=miss, off_at=off[::max(1, len(off) // 14)], median_gap=round(gaps[len(gaps) // 2], 2), p95_gap=round(gaps[int(len(gaps) * 0.95)], 2),
                       steepest_walkable=round(steep))


def test(k, objs):
    """Walk rays through every doorway, look for clutter in the rooms, and compare roof collision with the visible roof."""
    see, hit = tree_of(objs), hull_tree(k)
    out = {}
    blocked = []
    for d in k.doors:
        for name, tree in (("mesh", see), ("collision", hit)):
            for off in (-4.8, -2.5, 0, 2.5, 4.8):  # a clear way 9.6 wide by 12 tall
                for z in (0.6, 3, 6, 9, 11.9):
                    p = Vector((d["x"] + off, d["y"] - 5, F + z)) if d["axis"] == "y" else Vector((d["x"] - 5, d["y"] + off, F + z))
                    v = Vector((0, 1, 0)) if d["axis"] == "y" else Vector((1, 0, 0))
                    if tree.ray_cast(p, v, 10)[0] is not None:
                        blocked.append((d["name"], name, off, z))
    out["doors"], out["door_blocks"] = len(k.doors), blocked[:6]
    clutter, where = 0, []
    for r in k.rooms:
        x0, x1, y0, y1 = r["x"][0] + 0.2, r["x"][1] - 0.2, r["y"][0] + 0.2, r["y"][1] - 0.2
        for i in range(25):
            for j in range(25):
                p = Vector((x0 + (x1 - x0) * i / 24, y0 + (y1 - y0) * j / 24, F + 0.5))
                h = see.ray_cast(p, Vector((0, 0, 1)), 100)
                if h[0] is None or h[3] < r["height"] - 0.8:
                    clutter += 1
                    where.append((r["name"], round(p.x), round(p.y), None if h[0] is None else round(h[3], 1)))
    out["room_clutter"], out["clutter_at"] = clutter, where[:4]
    out["z_fight"], out["z_fight_at"] = z_fight(objs, 0.31)
    out["roof"] = roof_match(k, see, hit, F + 12)
    return out


VIEWS = {"front": (-90, 7), "side": (0, 7), "back": (90, 7), "threequarter": (-55, 20), "left": (-125, 16), "above": (-60, 48)}


def shoot(k, objs, name, size, folder, views):
    """Building views, plus a player-eye shot 30 studs from the door, an interior and dusk."""
    sc = bpy.context.scene
    os.environ.setdefault("KIT_RES", "640")
    keep = list(objs)
    kit.render(keep, name, size, folder, setup_only=True)
    cam, sun = sc.camera, bpy.data.objects["Sun"]
    bg = next(n for n in sc.world.node_tree.nodes if n.type == "BACKGROUND")
    day = (tuple(bg.inputs[0].default_value), bg.inputs[1].default_value, sun.data.energy, tuple(sun.data.color))
    glow = bpy.data.materials["NLO_Kit_Glow"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    r = max(size[0], size[1] * 0.9, size[2] * 1.75) / 2
    res = int(os.environ["KIT_RES"])
    sc.render.resolution_x, sc.render.resolution_y = res, res * 5 // 8
    d0 = k.doors[0]
    for v in views:
        bg.inputs[0].default_value, bg.inputs[1].default_value, sun.data.energy, sun.data.color = day
        glow.default_value = 0.35
        cam.data.lens, cam.data.clip_end = 50, 3000
        if v == "player":
            at, to = Vector((d0["x"] + 9, d0["y"] - 46, 5.5)), Vector((d0["x"] - 2, d0["y"], 13))
            cam.data.lens = 26
        elif v == "interior":
            rm = k.rooms[0]
            at, to = Vector((rm["x"][0] + 3, rm["y"][1] - 3, F + 6)), Vector((rm["x"][1] - 8, rm["y"][0], F + 6))
            cam.data.lens = 20
        else:
            az, el = VIEWS["threequarter" if v == "dusk" else v]
            d = Vector((math.cos(R(az)) * math.cos(R(el)), math.sin(R(az)) * math.cos(R(el)), math.sin(R(el))))
            to = Vector((0, 0, size[2] * 0.4))
            at = to + d * r * 3.3
        if v == "dusk":
            bg.inputs[0].default_value, bg.inputs[1].default_value = (0.16, 0.2, 0.42, 1), 0.5
            sun.data.energy, sun.data.color = 0.7, (1, 0.55, 0.35)
            glow.default_value = 3.0
        cam.location, cam.rotation_euler = at, (to - at).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(folder, f"{name}_{v}.png")
        bpy.ops.render.render(write_still=True)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    folder, views = None, ["front", "side", "back", "threequarter", "player", "dusk"]
    if "--views" in argv:
        i = argv.index("--views")
        views = argv[i + 1].split(",")
        del argv[i:i + 2]
    if "--render" in argv:
        i = argv.index("--render")
        folder = argv[i + 1]
        del argv[i:i + 2]
        os.makedirs(folder, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    kit.clear()
    extend_palette(EXTRA, 6, 4)
    atlas = make_atlas(os.path.join(OUT, "NLO_Buildings_Palette.png"))
    for name in argv or list(BUILDINGS):
        kit.clear()
        k = Arch(name, seed=5)
        k.rooms, k.doors = [], []
        BUILDINGS[name](k)
        objs, rep = k.finish(atlas, ao_dist=5.0, split=True)
        path = os.path.join(OUT, name)
        os.makedirs(path, exist_ok=True)
        for o in bpy.data.objects:
            o.select_set(o in objs)
        bpy.ops.export_scene.gltf(filepath=os.path.join(path, f"{name}_v{VERSION}.glb"), export_format="GLB", use_selection=True, export_yup=True)
        rep["test"] = test(k, objs)
        rep["collision_solids"] = export_hulls(k, os.path.join(path, f"{name}_Collision_v{VERSION}.glb"))
        rep.update(name=name, about=BUILDINGS[name].__doc__, total=sum(rep["tris"].values()), rooms=k.rooms, doors_at=k.doors)
        with open(os.path.join(path, "report.json"), "w") as f:
            json.dump(rep, f, indent=1)
        print("BLD", name, json.dumps({q: rep[q] for q in ("total", "tris", "size", "base_z", "centre_xy", "open_edges", "degenerate", "floating", "floating_at", "pieces",
                                                           "collision_solids", "test")}), flush=True)
        if folder:
            shoot(k, objs, name, rep["size"], folder, views)


if __name__ == "__main__":
    main()
