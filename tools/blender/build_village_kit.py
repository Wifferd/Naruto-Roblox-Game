"""NLO village kit: original props that fill the documented empty areas (lawns, plaza, avenue, training grounds).

Run:  blender -b -P tools/blender/build_village_kit.py -- [--render DIR] [Asset ...]
  or: python tools/blender/build_village_kit.py [--render DIR] [Asset ...]      (with the `bpy` module)
Writes assets/blender/village_kit/<Asset>/<Asset>_v1.glb plus a report .json per asset.
"""
import json
import math
import os
import sys

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nlo_kit import Kit, make_atlas, z_fight  # noqa: E402

OUT = os.path.join(HERE, "..", "..", "assets", "blender", "village_kit")
VERSION = 1
R = math.radians
ASSETS = {}


def asset(budget):
    def wrap(fn):
        ASSETS[fn.__name__] = (fn, budget)
        return fn
    return wrap


def ring(n, r, z=0.0, spin=0.0):
    return [(r * math.cos(2 * math.pi * i / n + R(spin)), r * math.sin(2 * math.pi * i / n + R(spin)), z)
            for i in range(n)]


def lantern_paper(k, c, r, h, n=10, col="paper", cap="ink", glow=True):
    """Ribbed paper lantern with top and bottom caps."""
    prof = [(r * 0.55, -h / 2)]
    for i in range(1, 6):
        t = i / 6
        prof.append((r * (0.62 + 0.38 * math.sin(math.pi * t)), -h / 2 + h * t))
    prof.append((r * 0.55, h / 2))
    k.lathe(prof, n, col, c=c, glow=glow, jitter=0)
    for z in (-h / 2, h / 2):
        k.lathe([(r * 0.62, -0.09), (r * 0.7, 0), (r * 0.62, 0.09)], n, cap, c=(c[0], c[1], c[2] + z), hl=[1])


def rope_ring(k, r, z, thick=0.14, n=16, col="rope"):
    k.tube([(x, y, z) for x, y, _ in ring(n, r)], thick, col, n=4, closed=True)


def streamers(k, xs, y, z, s=0.5):
    """Folded paper streamers in three offset steps."""
    for x in xs:
        for i in range(3):
            k.box((x + (0.16 if i % 2 else -0.06) * s * 2, y + 0.03 * (i % 2), z - s * (0.5 + 0.85 * i)), (s * 0.7, 0.05, s), "bone",
                  rot=(0, 9 if i % 2 else -9, 0), ch=0.01, jitter=0.02)


def barrel(k, c, r=1.25, h=3.0, col="wood", n=12):
    prof = [(r * 0.82, 0), (r * 0.95, h * 0.25), (r, h * 0.5), (r * 0.95, h * 0.75), (r * 0.82, h), (r * 0.72, h),
            (r * 0.72, h - 0.16)]
    k.lathe(prof, n, col, c=c, hl=[4])
    for t, f in ((0.16, 0.915), (0.5, 1.01), (0.84, 0.915)):
        k.lathe([(r * f - 0.05, -0.13), (r * f + 0.07, -0.11), (r * f + 0.07, 0.11), (r * f - 0.05, 0.13)], n, "ink",
                c=(c[0], c[1], c[2] + h * t), hl=[1])


def crate(k, c, s, rot=0):
    k.push(c, (0, 0, rot))
    x, y, z = s
    k.box((0, 0, z / 2), (x * 0.92, y * 0.92, z * 0.94), "wood", tone=0.1, ch=0)
    e = min(s) * 0.13
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box((sx * (x - e) / 2, sy * (y - e) / 2, z / 2), (e, e, z), "wood_dark")
    for sz in (e / 2, z - e / 2):
        for sy in (-1, 1):
            k.box((0, sy * (y - e) / 2, sz), (x - e, e * 0.7, e * 0.7), "wood_dark", ch=0)
        for sx in (-1, 1):
            k.box((sx * (x - e) / 2, 0, sz), (e * 0.7, y - e, e * 0.85), "wood_dark", ch=0)
    for sy in (-1, 1):
        k.beam((-x / 2 + e, sy * (y * 0.48 - 0.07), e), (x / 2 - e, sy * (y * 0.48 - 0.07), z - e), 0.12, e, "wood_light")
    k.pop()


def sack(k, c, s=1.0, rot=0, tilt=0, col="straw"):
    k.push(c, (tilt, 0, rot), s)
    k.lathe([(0.75, 0), (1.05, 0.25), (1.15, 0.8), (1.0, 1.4), (0.6, 1.85), (0.28, 2.0), (0.26, 2.12), (0.5, 2.4),
             (0.42, 2.44)], 10, col)
    k.lathe([(0.26, -0.1), (0.36, 0), (0.26, 0.1)], 8, "red", c=(0, 0, 2.05))
    k.pop()


# ------------------------------------------------------------------ assets
@asset(5000)
def Fire_Watch_Tower(k):
    """Tall timber lookout with a bronze bell. A skyline marker and a jump target for the open lawns."""
    H, b, t = 30.0, 6.2, 4.1

    def leg(sx, sy, z):
        q = b + (t - b) * z / H
        return Vector((sx * q, sy * q, z))
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box((sx * b, sy * b, 0.6), (2.5, 2.5, 1.2), "stone_dark", ch=0.2, taper=(0.82, 0.82))
            k.beam(leg(sx, sy, 0.9), leg(sx, sy, H + 0.4), 1.1, 1.1, "wood_dark", ch=0.14)
            k.box(leg(sx, sy, 1.75), (1.45, 1.45, 0.45), "ink", ch=0)
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for lv, (z0, z1) in enumerate(((3.5, 12), (12, 20.5), (20.5, 28.6))):
        for i in range(4):
            a, c = corners[i], corners[(i + 1) % 4]
            k.beam(leg(*a, z1), leg(*c, z1), 0.6, 0.85, "wood", ext=1.0, ch=0)
            if lv == 0:
                k.beam(leg(*a, z0), leg(*c, z0), 0.6, 0.85, "wood", ext=1.0, ch=0)
            if i != 0:
                k.beam(leg(*a, z0), leg(*c, z1), 0.42, 0.55, "wood_light", ch=0)
                k.beam(leg(*c, z0), leg(*a, z1), 0.42, 0.55, "wood_light", ch=0)
    # platform
    k.box((0, 0, H + 0.25), (12.4, 12.4, 0.6), "wood_dark", ch=0.12)
    for i in range(9):
        k.box((-5.6 + i * 1.4, 0, H + 0.68), (1.3, 12.8, 0.34), "wood", ch=0, jitter=0.11)
    for i in range(4):
        k.beam((*[6.0 * v for v in corners[i]], H - 0.5), (*[6.0 * v for v in corners[(i + 1) % 4]], H - 0.5), 0.5, 0.9,
               "ink", ext=0.7, ch=0)
        for z in (H - 2.6,):
            sx, sy = corners[i]
            k.beam(leg(sx, sy, z), (sx * 5.8, sy * 5.8, H - 0.5), 0.45, 0.45, "wood_light", ch=0)
    f = H + 0.85
    for i, (sx, sy) in enumerate(corners):
        k.box((sx * 5.3, sy * 5.3, f + 4.6), (0.8, 0.8, 9.4), "red", ch=0)
        k.box((sx * 5.3, sy * 5.3, f + 0.3), (1.05, 1.05, 0.6), "ink", ch=0)
        nx, ny = corners[(i + 1) % 4]
        for z, w in ((3.0, 0.5), (1.5, 0.35)):
            if i == 0:  # opening at the ladder
                k.beam((-5.3, -5.3, f + z), (-2.0, -5.3, f + z), w, w, "red", ch=0)
                k.beam((2.0, -5.3, f + z), (5.3, -5.3, f + z), w, w, "red", ch=0)
            else:
                k.beam((sx * 5.3, sy * 5.3, f + z), (nx * 5.3, ny * 5.3, f + z), w, w, "red", ch=0)
        k.beam((sx * 5.3, sy * 5.3, f + 8.9), (nx * 5.3, ny * 5.3, f + 8.9), 0.7, 0.95, "wood_dark", ext=0.9, ch=0)
        k.beam((sx * 5.3, sy * 5.3, f + 7.0), (sx * 5.3 + (nx - sx) * 0.95, sy * 5.3 + (ny - sy) * 0.95, f + 8.6), 0.35,
               0.4, "wood_light", ch=0)
    for x in (-2.0, 2.0):
        k.box((x, -5.3, f + 1.7), (0.58, 0.58, 3.4), "red", ch=0)
    # roof: hip with a short ridge
    zr = f + 9.1
    k.box((0, 0, zr + 0.35), (12.6, 12.6, 0.4), "wood_dark")
    for i in range(6):
        x = -5.5 + i * 2.2
        k.box((x, 0, zr + 0.62), (0.45, 16.6, 0.42), "wood_light", ch=0)
        k.box((0, x, zr + 0.62), (16.6, 0.45, 0.42), "wood_light", ch=0)
    k.roof(zr + 0.85, 9.0, 9.0, 1.8, 5.2, 1.3, rib=1.65, rr=0.29, th=0.4, ornament=1.25)
    # bell, hung from a cross beam
    k.beam((-5.3, 0, f + 8.6), (5.3, 0, f + 8.6), 0.7, 0.8, "wood_dark")
    k.tube([(0, 0, f + 8.4), (0, 0, f + 6.7)], 0.16, "iron")
    k.lathe([(0.35, 6.9), (0.95, 6.6), (1.2, 6.0), (1.25, 4.6), (1.38, 4.2), (1.62, 3.75), (1.5, 3.65), (1.2, 4.0)], 11,
            "gold", c=(0, 0, f), hl=[4], tone=-0.12)
    k.lathe([(1.24, 5.3), (1.36, 5.38), (1.36, 5.52), (1.22, 5.6)], 11, "gold", c=(0, 0, f), hl=[1])
    k.beam((1.6, -1.9, f + 4.6), (1.6, 1.4, f + 4.6), 0.4, 0.4, "wood_light")
    k.tube([(1.6, -1.4, f + 4.7), (1.6, -1.4, f + 8.9)], 0.07, "rope", n=4)
    k.tube([(1.6, 0.9, f + 4.7), (1.6, 0.9, f + 8.9)], 0.07, "rope", n=4)
    k.beam((1.6, -1.4, f + 8.9), (1.6, 0.9, f + 8.9), 0.35, 0.35, "wood_dark")
    k.beam((1.6, 0, f + 8.85), (0, 0, f + 8.75), 0.35, 0.4, "wood_dark")
    # ladder on the front face, following the lean
    for x in (-1.1, 1.1):
        k.beam((x, -b - 0.75, 0), (x, -t - 1.9, H + 3.6), 0.4, 0.45, "wood", ch=0)
    for i in range(20):
        z = 1.2 + i * 1.5
        y = -b - 0.75 + (b - t - 1.15) * z / (H + 3.6)
        k.beam((-1.36, y, z), (1.36, y, z), 0.38, 0.3, "wood_light", ch=0)
    for z in (12.0, 20.5, 28.6):
        yl = -b - 0.75 + (b - t - 1.15) * z / (H + 3.6)
        for x in (-1.1, 1.1):
            k.beam((x, yl, z), (x, leg(1, -1, z).y, z), 0.3, 0.35, "wood_dark", ch=0)
    # red lookout lantern
    k.tube([(-4.0, -5.3, f + 8.7), (-4.0, -5.3, f + 7.4)], 0.06, "ink", n=4)
    lantern_paper(k, (-4.0, -5.3, f + 6.4), 0.85, 1.9, n=8, col="red", glow=True)


@asset(5000)
def Roofed_Well(k):
    """Stone well with a tiled gable roof, pulley and bucket. A small centre for each residential lawn."""
    n = 9
    for lv in range(3):
        for i in range(n):
            a = 360 / n * (i + 0.5 * (lv % 2))
            k.push((0, 0, 0), (0, 0, a))
            k.box((2.75, 0, 0.5 + lv * 0.92), (1.0 + k.rng.uniform(-0.1, 0.12), 2.02, 0.9), "stone", ch=0.15, jitter=0.1)
            k.pop()
    k.lathe([(2.35, 2.75), (3.45, 2.75), (3.5, 2.95), (3.4, 3.12), (2.35, 3.12), (2.35, 2.75)], 20, "stone_dark", hl=[1, 2])
    k.lathe([(2.45, 2.1), (2.45, 2.25), (0, 2.3)], 20, "water")
    k.lathe([(4.7, 0), (4.7, 0.16), (4.45, 0.24), (2.4, 0.24), (2.4, 0)], 20, "stone_dark")
    for sx in (-1, 1):
        k.box((sx * 3.9, 0, 0.45), (1.3, 1.5, 0.9), "stone_dark", ch=0.15)
        k.box((sx * 3.9, 0, 5.2), (0.7, 0.8, 9.4), "wood_dark", ch=0.1)
        for sy in (-1, 1):
            k.beam((sx * 3.9, 0, 6.6), (sx * 3.9, sy * 2.2, 8.9), 0.4, 0.45, "wood_light", ch=0)
        k.beam((sx * 3.9, -3.4, 9.0), (sx * 3.9, 3.4, 9.0), 0.6, 0.6, "wood_dark")
        k.box((sx * 3.9, 0, 10.2), (0.5, 0.6, 2.2), "wood_dark")
    k.beam((-5.2, 0, 11.2), (5.2, 0, 11.2), 0.6, 0.6, "wood_dark")
    for sy in (-1, 1):
        k.beam((-5.2, sy * 2.9, 9.3), (5.2, sy * 2.9, 9.3), 0.5, 0.5, "wood_dark", ch=0)
    k.roof(9.45, 5.6, 4.0, 5.6, 2.7, 0.45, col="slate_tile", gable=True, rib=1.15, rr=0.22)
    k.beam((-4.4, 0, 7.4), (4.4, 0, 7.4), 0.5, 0.5, "wood")
    k.lathe([(0.75, -0.35), (0.75, -0.22), (0.5, -0.12), (0.5, 0.12), (0.75, 0.22), (0.75, 0.35)], 12, "ink",
            c=(0, 0, 7.4), rot=(0, 90, 0))
    k.tube([(0, -0.55, 7.3), (0, -0.55, 4.9)], 0.09, "rope", n=5)
    k.push((0, -0.55, 3.35))
    k.lathe([(0.6, 0), (0.82, 1.25), (0.7, 1.25), (0.62, 1.05)], 12, "wood_light", hl=[1])
    for z, r in ((0.25, 0.69), (0.95, 0.81)):
        k.lathe([(r - 0.05, -0.09), (r + 0.03, -0.08), (r + 0.03, 0.08), (r - 0.05, 0.09)], 12, "ink", c=(0, 0, z), hl=[1])
    k.tube([(0.75 * math.cos(R(a)), 0, 1.1 + 0.6 * math.sin(R(a))) for a in range(0, 181, 30)], 0.06, "ink", n=4)
    k.pop()
    barrel(k, (5.9, -2.0, 0), 0.95, 1.9, "wood_light", n=9)
    k.rock((-5.0, -2.4, 0), (1.1, 0.9, 1.0), "stone")


@asset(4500)
def Wayside_Shrine(k):
    """Little raised shrine with a rope, paper streamers and an offering box. Marks lanes and forest paths."""
    k.box((0, 0, 0.45), (9.5, 9.0, 0.9), "stone_dark", ch=0.2)
    k.box((0, 0.5, 1.25), (7.6, 6.8, 0.9), "stone", ch=0.18)
    k.box((0, -4.7, 0.25), (3.6, 1.4, 0.5), "stone", ch=0.12)
    k.box((0, -3.4, 1.1), (3.4, 1.4, 0.6), "stone", ch=0.12)
    for sx in (-1, 1):
        for y in (-1.6, 3.0):
            k.box((sx * 2.5, y, 4.6), (0.6, 0.6, 6.4), "red", ch=0.08)
            k.box((sx * 2.5, y, 1.95), (0.85, 0.85, 0.55), "ink")
    k.box((0, 0.7, 2.55), (6.2, 5.8, 0.4), "wood_dark")
    k.box((0, 1.0, 4.8), (4.7, 3.7, 4.3), "plaster", ch=0.05)
    for x in (-2.0, 2.0):
        k.box((x, -0.9, 4.8), (0.4, 0.35, 4.3), "wood_dark")
    for sx in (-1, 1):
        k.box((sx * 0.92, -0.93, 4.45), (1.7, 0.25, 3.5), "wood", ch=0.05)
        for i in range(4):
            k.box((sx * 0.92, -1.07, 3.2 + i * 0.85), (1.6, 0.14, 0.16), "ink", ch=0.03)
        k.lathe([(0.2, -0.06), (0.24, 0), (0.2, 0.06)], 8, "gold", c=(sx * 0.2, -1.1, 4.4), rot=(90, 0, 0))
    k.box((0, -0.95, 6.45), (4.6, 0.4, 0.4), "wood_dark")
    for sx in (-1, 1):  # timber framing on the side walls
        for z in (2.95, 4.6, 6.75):
            k.box((sx * 2.36, 1.0, z), (0.22, 3.8, 0.34), "wood_dark", ch=0)
        k.box((sx * 2.36, 1.0, 4.8), (0.26, 0.36, 4.2), "wood_dark", ch=0)
    for z in (2.95, 4.6, 6.75):
        k.box((0, 2.86, z), (4.6, 0.22, 0.34), "wood_dark", ch=0)
    for x in (-0.8, 0.8):
        k.box((x, 2.86, 4.8), (0.34, 0.26, 4.2), "wood_dark", ch=0)
    for y in (-1.6, 3.0):
        k.beam((-2.5, y, 7.5), (2.5, y, 7.5), 0.55, 0.6, "red", ext=1.0)
    for sx in (-1, 1):
        k.beam((sx * 2.5, -1.6, 7.9), (sx * 2.5, 3.0, 7.9), 0.5, 0.5, "wood_dark", ext=1.2)
        k.add([(sx * 2.25, -1.9, 7.9), (sx * 2.25, 3.4, 7.9), (sx * 2.25, 0.75, 10.4),
               (sx * 2.55, -1.9, 7.9), (sx * 2.55, 3.4, 7.9), (sx * 2.55, 0.75, 10.4)],
              [[0, 1, 2], [3, 4, 5], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]], "plaster")
        k.beam((sx * 2.6, 0.75, 8.0), (sx * 2.6, 0.75, 10.3), 0.3, 0.35, "wood_dark")
    k.beam((-4.0, 0.75, 10.35), (4.0, 0.75, 10.35), 0.5, 0.5, "wood_dark")
    k.push((0, 0.75, 0))
    k.roof(8.0, 4.7, 4.6, 4.7, 3.1, 0.6, gable=True, rib=1.05, rr=0.2)
    k.pop()
    # sagging rope and streamers
    pts = [(-2.5 + 5.0 * i / 10, -1.95, 7.05 - 0.75 * math.sin(math.pi * i / 10)) for i in range(11)]
    k.tube(pts, 0.24, "rope", n=7, scale=[0.65 + 0.5 * math.sin(math.pi * i / 10) for i in range(11)])
    streamers(k, (-1.35, 0, 1.35), -1.97, 6.5, 0.46)
    # offering box
    k.box((0, -2.55, 2.15), (2.3, 1.15, 1.0), "wood_dark")
    for i in range(6):
        k.box((-0.9 + i * 0.36, -2.55, 2.7), (0.17, 1.05, 0.16), "wood_light", ch=0.03)
    for sx in (-1, 1):
        k.rock((sx * 4.6, 3.6, 0), (1.2, 1.0, 1.1), "stone", rot=40 * sx)
        k.box((sx * 3.3, -2.35, 2.0), (0.9, 0.9, 0.6), "stone_dark")
        k.lathe([(0.2, 2.3), (0.34, 2.55), (0.3, 2.95), (0.16, 3.15), (0.2, 3.25)], 8, "bone", c=(sx * 3.3, -2.35, 0))


@asset(1500)
def Stone_Lantern(k):
    """Carved six-sided garden lantern with a warm fire chamber."""
    k.lathe([(1.75, 0), (1.75, 0.35), (1.55, 0.5), (1.3, 0.55), (1.1, 0.85), (0.75, 1.0)], 6, "stone_dark", hl=[1])
    k.lathe([(0.62, 0.9), (0.55, 2.0), (0.68, 2.1), (0.68, 2.35), (0.55, 2.45), (0.6, 3.5)], 12, "stone", hl=[2])
    k.lathe([(0.65, 3.4), (1.3, 3.85), (1.38, 4.1), (1.2, 4.2)], 6, "stone", hl=[1])
    for i in range(6):
        k.push((0, 0, 0), (0, 0, 60 * i))
        k.box((1.0, 0, 4.85), (0.3, 0.34, 1.45), "stone", ch=0.05)
        k.pop()
    k.lathe([(0.82, 4.15), (0.82, 5.55)], 6, "paper", glow=True, jitter=0, spin=0)
    k.lathe([(1.1, 5.5), (1.85, 5.5), (2.1, 5.72), (1.95, 5.86), (1.25, 6.25), (0.7, 6.75), (0.4, 7.0)], 6, "stone_dark",
            hl=[1, 2])
    for i in range(6):
        a = R(60 * i)
        c, s = math.cos(a), math.sin(a)
        k.sweep([(1.2 * c, 1.2 * s, 6.3), (1.9 * c, 1.9 * s, 5.88), (2.2 * c, 2.2 * s, 5.95), (2.35 * c, 2.35 * s, 6.25)],
                [(-0.13, -0.13), (0.13, -0.13), (0.1, 0.13), (-0.1, 0.13)], "stone", scale=[0.8, 1, 1.05, 0.6],
                light=[0, 0, 0.15, 0])
    k.lathe([(0.42, 6.9), (0.5, 7.05), (0.3, 7.2), (0.46, 7.5), (0.42, 7.75), (0.12, 8.1), (0, 8.2)], 10, "stone", hl=[2])
    k.rock((1.5, -1.3, 0), (0.7, 0.6, 0.65), "stone")
    k.rock((-1.6, -0.9, 0), (0.5, 0.45, 0.5), "stone", rot=70)


@asset(1500)
def Lantern_Post(k):
    """Street post with a curved arm, small tiled cap and one hanging paper lantern."""
    k.box((0, 0, 0.5), (1.9, 1.9, 1.0), "stone_dark", ch=0.18, taper=(0.85, 0.85))
    k.box((0, 0, 6.2), (0.62, 0.62, 11.4), "wood_dark", ch=0.09)
    k.box((0, 0, 1.35), (0.9, 0.9, 0.6), "ink")
    k.box((0, 0, 8.4), (0.8, 0.8, 0.3), "red", ch=0)
    k.sweep([(-0.9, 0, 9.5), (0, 0, 9.55), (1.3, 0, 9.65), (2.5, 0, 9.95), (3.3, 0, 10.45)],
            [(-0.2, -0.24), (0.2, -0.24), (0.2, 0.24), (-0.2, 0.24)], "red", scale=[1, 1, 1, 0.9, 0.6], light=[0, 0, 0.15, 0])
    k.beam((0, 0, 7.6), (1.7, 0, 9.5), 0.3, 0.36, "wood")
    k.box((0, 0, 11.05), (2.0, 1.6, 0.25), "ink", ch=0)
    k.roof(11.2, 1.7, 1.5, 0.45, 1.0, 0.25, rib=0.85, rr=0.14, th=0.16, nt=2, ns=4, ornament=0.5)
    k.tube([(2.3, 0, 9.8), (2.3, 0, 8.4)], 0.06, "ink", n=4)
    lantern_paper(k, (2.3, 0, 7.35), 0.95, 2.2, n=9)
    k.lathe([(0.07, 0.62), (0.17, 0.5), (0.11, 0.2), (0.2, -0.45)], 6, "red", c=(2.3, 0, 5.72), jitter=0)


@asset(3000)
def Roof_Water_Tank(k):
    """Round stave water tank on stilts. Breaks up flat rooflines and gives rooftop runners cover."""
    for sx in (-1, 1):
        k.box((sx * 2.9, 0, 0.3), (0.9, 8.2, 0.6), "ink")
        for sy in (-1, 1):
            k.beam((sx * 2.9, sy * 2.9, 0.4), (sx * 2.6, sy * 2.6, 4.4), 0.7, 0.7, "wood_dark", ch=0.1)
            k.beam((sx * 2.88, sy * 2.88, 0.9), (sx * 2.65, -sy * 2.65, 3.9), 0.35, 0.4, "wood_light", ch=0)
        k.beam((-2.6, sx * 2.6, 3.9), (2.6, sx * 2.6, 3.9), 0.5, 0.6, "wood_dark", ext=0.8)
        k.beam((-2.88, sx * 2.88, 0.9), (2.65, sx * 2.65, 3.9), 0.44, 0.4, "wood_light")
    k.box((0, 0, 4.4), (7.0, 7.0, 0.5), "wood_dark", ch=0.1)
    n = 20
    for i in range(n):
        k.push((0, 0, 0), (0, 0, 360 / n * i))
        k.box((3.05, 0, 7.4), (0.5, 0.97, 5.8), "wood", ch=0.09, jitter=0.1)
        k.pop()
    k.lathe([(2.95, 4.6), (2.95, 10.2)], n, "wood_dark")
    for z in (5.3, 7.4, 9.5):
        k.lathe([(3.2, z - 0.2), (3.42, z - 0.17), (3.42, z + 0.17), (3.2, z + 0.2)], n, "ink", hl=[1])
    k.lathe([(3.0, 10.1), (4.05, 9.95), (4.15, 10.15), (3.95, 10.3), (2.6, 11.0), (1.2, 12.0), (0.5, 12.75), (0, 12.8)],
            n, "terracotta", hl=[1, 2])
    for i in range(10):
        a = R(36 * i)
        c, s = math.cos(a), math.sin(a)
        k.tube([(q * c, q * s, z) for q, z in ((0.45, 12.75), (1.2, 12.05), (2.6, 11.05), (4.12, 10.26))], 0.15, "ink", n=5)
    k.lathe([(0.55, 12.55), (0.7, 12.75), (0.4, 12.95), (0.5, 13.25), (0.25, 13.6), (0, 13.85)], 10, "gold", hl=[2])
    k.lathe([(0.26, 0), (0.26, 1.0)], 8, "iron", c=(0, -3.2, 5.2), rot=(90, 0, 0))
    k.tube([(0, -4.0, 5.2), (0, -4.3, 5.1), (0, -4.35, 4.5)], 0.26, "iron", n=8)
    k.lathe([(0.42, -0.05), (0.42, 0.05)], 8, "red", c=(0, -4.0, 5.65), rot=(0, 0, 0))
    k.tube([(0, -4.0, 5.2), (0, -4.0, 5.66)], 0.07, "iron", n=5)
    for x in (-0.6, 0.6):
        k.beam((3.75 + 0.35, x, 0), (3.75, x, 10.0), 0.16, 0.2, "wood_dark")
    for i in range(8):
        k.beam((4.05 - i * 0.04, -0.75, 1.0 + i * 1.15), (4.05 - i * 0.04, 0.75, 1.0 + i * 1.15), 0.34, 0.18, "wood_light", ch=0)
    for x in (-0.6, 0.6):
        k.beam((3.0, x, 9.5), (3.95, x, 9.5), 0.16, 0.2, "ink")


@asset(4000)
def Market_Handcart(k):
    """Two-wheeled handcart loaded with rice sacks, a barrel and a crate."""
    def wheel(x):
        k.push((x, 0.5, 2.3), (0, 90, 0))
        k.lathe([(1.88, -0.2), (2.22, -0.2), (2.3, 0), (2.22, 0.2), (1.88, 0.2), (1.88, -0.2)], 20, "wood_dark", hl=[1, 2])
        k.lathe([(0.3, -0.5), (0.5, -0.32), (0.55, 0.32), (0.3, 0.5)], 10, "ink", hl=[1])
        for i in range(8):
            a = R(45 * i)
            k.beam((0.4 * math.cos(a), 0.4 * math.sin(a), 0), (1.95 * math.cos(a), 1.95 * math.sin(a), 0), 0.24, 0.24, "wood_light",
                   ch=0.05)
        k.pop()
    wheel(-2.9)
    wheel(2.9)
    k.tube([(-3.2, 0.5, 2.3), (3.2, 0.5, 2.3)], 0.2, "iron", n=8)
    for sx in (-1, 1):
        k.sweep([(sx * 1.9, 4.3, 2.85), (sx * 1.9, -3.6, 2.85), (sx * 1.8, -5.6, 3.0), (sx * 1.65, -7.6, 3.5)],
                [(-0.2, -0.25), (0.2, -0.25), (0.2, 0.25), (-0.2, 0.25)], "wood_dark", light=[0, 0, 0.15, 0], scale=[1, 1, 0.9, 0.75])
        k.beam((sx * 1.9, 0.5, 2.2), (sx * 1.9, 0.5, 2.8), 0.55, 0.6, "ink")
        k.beam((sx * 1.7, -3.2, 2.8), (sx * 1.7, -3.7, 0.0), 0.32, 0.32, "wood")
        k.box((sx * 2.15, 0.5, 4.0), (0.25, 7.0, 0.55), "wood")
        k.box((sx * 2.15, 0.5, 4.75), (0.25, 7.0, 0.5), "wood")
        for y in (-2.7, 0.5, 3.7):
            k.box((sx * 2.1, y, 4.1), (0.42, 0.42, 2.1), "wood_dark")
    k.beam((-1.65, -7.4, 3.45), (1.65, -7.4, 3.45), 0.32, 0.32, "red", ext=0.35)
    for i in range(9):
        k.box((0, -2.65 + i * 0.79, 3.22), (4.4, 0.74, 0.28), "wood", jitter=0.09)
    k.box((0, 3.95, 4.35), (4.3, 0.25, 1.5), "wood")
    barrel(k, (-0.95, 2.5, 3.3), 1.0, 2.5)
    crate(k, (1.05, 2.45, 3.3), (1.9, 1.9, 1.7), 6)
    sack(k, (-0.95, -0.2, 3.3), 0.85, 20)
    sack(k, (0.95, 0.1, 3.3), 0.9, 80, col="rope")
    sack(k, (0.0, -1.7, 3.3), 0.8, 50)
    k.push((1.1, 2.3, 4.92))
    for i, (x, y) in enumerate(((-0.4, -0.3), (0.35, -0.35), (0.0, 0.35))):
        k.lathe([(0.0, 0), (0.33, 0.12), (0.42, 0.38), (0.28, 0.66), (0.0, 0.72)], 8, "terracotta" if i else "red", c=(x, y, 0))
    k.pop()


@asset(2500)
def Training_Dummy(k):
    """Straw striking dummy with rope binding, padded arms and a plain painted target disc."""
    k.box((0, 0, 0.3), (4.4, 0.8, 0.6), "wood_dark", ch=0.12)
    k.box((0, 0, 0.35), (0.8, 4.4, 0.6), "wood_dark", ch=0.12)
    k.lathe([(0.42, 0.4), (0.42, 6.9)], 10, "wood")
    for i in range(4):
        k.push((0, 0, 0), (0, 0, 90 * i))
        k.beam((1.7, 0, 0.6), (0.3, 0, 2.2), 0.35, 0.35, "wood_light")
        k.pop()
    k.lathe([(0.72, 1.95), (1.02, 2.1), (1.05, 2.6), (0.98, 3.0), (1.14, 3.6), (1.24, 4.3), (1.16, 4.9), (0.8, 5.25), (0.45, 5.35)],
            14, "straw")
    for i in range(14):
        a = R(360 / 14 * i)
        c, s = math.cos(a), math.sin(a)
        k.beam((0.8 * c, 0.8 * s, 2.3), (1.18 * c, 1.18 * s, 1.35 + 0.18 * (i % 3)), 0.3, 0.16, "straw", ch=0.04, jitter=0.12)
    for z, r in ((2.45, 1.08), (3.05, 1.02), (4.85, 1.2)):
        rope_ring(k, r, z, 0.13, 14)
        rope_ring(k, r - 0.01, z + 0.22, 0.12, 14)
    k.lathe([(0.4, 5.3), (0.72, 5.5), (0.86, 6.0), (0.72, 6.5), (0.35, 6.8), (0.2, 6.85)], 12, "rope")
    k.lathe([(0.84, -0.17), (0.92, -0.14), (0.92, 0.14), (0.82, 0.17)], 12, "red", c=(0, 0, 6.1), hl=[1])
    for s, rz in ((-0.18, 18), (0.18, -12)):
        k.box((s + 0.05, 1.05 + 0.15 * max(s, 0), 5.72), (0.26, 0.09, 1.0), "red", rot=(14, rz, 0), ch=0.03)
    k.tube([(-2.7, 0, 4.45), (2.7, 0, 4.45)], 0.24, "wood", n=8)
    for sx in (-1, 1):
        k.lathe([(0.34, 0), (0.5, 0.1), (0.52, 1.05), (0.34, 1.15)], 10, "straw", c=(sx * 1.35, 0, 4.45), rot=(0, 90 * sx, 0))
        for d in (0.3, 0.85):
            k.lathe([(0.48, -0.1), (0.6, 0), (0.48, 0.1)], 10, "rope", c=(sx * (1.35 + d), 0, 4.45), rot=(0, 90, 0))
    for r, y, c in ((0.78, -1.14, "bone"), (0.54, -1.22, "red"), (0.24, -1.3, "bone")):
        k.lathe([(r, -0.09), (r, 0.03), (r * 0.94, 0.08)], 14, c, c=(0, y, 3.95), rot=(90, 0, 0), hl=[1], jitter=0)


@asset(2500)
def Throwing_Target(k):
    """Leaning A-frame with a layered straw target and three stuck throwing blades."""
    for sx in (-1, 1):
        k.beam((sx * 2.2, -1.1, 0), (sx * 0.9, 0.35, 7.2), 0.45, 0.5, "wood_dark", ch=0.08)
    k.beam((0, 3.2, 0), (0, 0.4, 7.0), 0.45, 0.5, "wood_dark")
    k.beam((-2.05, -0.88, 1.1), (2.05, -0.88, 1.1), 0.4, 0.45, "wood")
    k.beam((-1.05, 0.25, 6.8), (1.05, 0.25, 6.8), 0.5, 0.5, "red", ext=0.4)
    k.beam((0, -0.6, 1.1), (0, 2.75, 1.1), 0.3, 0.35, "wood_light")
    k.push((0, -0.55, 3.9), (78.5, 0, 0))
    k.lathe([(2.0, -0.5), (2.35, -0.4), (2.4, 0), (2.35, 0.3), (2.1, 0.42)], 20, "straw", hl=[3])
    for r, z, c in ((1.95, 0.44, "bone"), (1.5, 0.5, "red"), (1.05, 0.56, "bone"), (0.6, 0.62, "red"), (0.24, 0.68, "gold")):
        k.lathe([(r, -0.15), (r, 0.0), (r - 0.05, 0.05)], 20, c, c=(0, 0, z), hl=[1], jitter=0)
    for i in range(6):
        a = R(60 * i + 15)
        k.beam((2.31 * math.cos(a), 2.31 * math.sin(a), -0.55), (2.31 * math.cos(a), 2.31 * math.sin(a), 0.41), 0.3, 0.27, "rope", ch=0.04)
    for x, y, tz, tx in ((0.5, 0.35, 20, 12), (-0.9, 0.7, -35, -10), (0.25, -1.1, 5, 16)):
        k.push((x, y, 0.55), (tx, tz * 0.4, tz), 1.35)
        k.add([(0, 0, -0.2), (0.2, 0, 0.42), (0, 0.07, 0.42), (-0.2, 0, 0.42), (0, -0.07, 0.42), (0, 0, 0.72)],
              [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 1], [5, 2, 1], [5, 3, 2], [5, 4, 3], [5, 1, 4]], "iron", tone=0.15)
        k.tube([(0, 0, 0.6), (0, 0, 1.2)], 0.07, "red", n=6)
        k.tube([(0.14 * math.cos(R(t)), 0, 1.32 + 0.14 * math.sin(R(t))) for t in range(0, 360, 45)], 0.045, "iron", n=4,
               closed=True, up=(0, 1, 0))
        k.pop()
    k.pop()


@asset(5000)
def Garden_Pond_Bridge(k):
    """Koi pond ringed with stones under a small vermilion arched bridge. The lawn centrepiece."""
    n = 28

    def shore(a, f=1.0):
        q = 1 + 0.09 * math.sin(2 * a + 0.6) + 0.06 * math.sin(3 * a)
        return Vector((13.5 * f * q * math.cos(a), 9.0 * f * q * math.sin(a), 0))
    P = [shore(2 * math.pi * i / n) for i in range(n)]
    k.add([(p.x, p.y, 0.0) for p in P] + [(p.x, p.y, 0.32) for p in P] + [(0, 0, 0.32), (0, 0, 0)],
          [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)] + [[n + i, n + (i + 1) % n, 2 * n] for i in range(n)]
          + [[(i + 1) % n, i, 2 * n + 1] for i in range(n)], "water", tone=0.02, jitter=0)
    for i in range(26):
        a = 2 * math.pi * i / 26
        p = shore(a, 1.03)
        if abs(p.y) < 3.4 and abs(p.x) > 11:
            continue
        s = k.rng.uniform(0.85, 1.55)
        k.rock((p.x, p.y, -0.1), (1.35 * s, 1.1 * s, 0.95 * s), "stone" if i % 3 else "stone_dark", rot=k.rng.uniform(0, 360), sub=1,
               cuts=8, moss=i % 2 == 0)
    # lily pads
    for x, y, r, a in ((-6, -4.6, 1.0, 20), (-7.4, -3.6, 0.7, 100), (5.6, 4.6, 1.05, 210), (7.2, 4.0, 0.75, 300), (4.2, -5.4, 0.8, 60)):
        pts = [(r * math.cos(R(t)), r * math.sin(R(t))) for t in range(20, 341, 40)] + [(0, 0)]
        m = len(pts)
        k.push((x, y, 0.3), (0, 0, a))
        k.add([(*q, 0) for q in pts] + [(*q, 0.1) for q in pts],
              [[i, (i + 1) % m, m + (i + 1) % m, m + i] for i in range(m)] + [[m - 1, (i + 1) % (m - 1), i] for i in range(m - 2)]
              + [[2 * m - 1, m + i, m + i + 1] for i in range(m - 2)], "moss")
        k.pop()
    for x, y in ((-6.2, -4.5), (5.8, 4.7)):
        for i in range(6):
            k.push((x, y, 0.42), (0, 0, 60 * i))
            k.add([(0.05, 0, 0), (0.42, 0.18, 0.28), (0.72, 0, 0.55), (0.42, -0.18, 0.28), (0.36, 0, 0.12)],
                  [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4], [0, 3, 1], [1, 3, 2]], "bone", tone=0.08)
            k.pop()
        k.lathe([(0.12, -0.05), (0.14, 0.2), (0, 0.28)], 6, "gold", c=(x, y, 0.42))
    # koi
    for x, y, a, c in ((-3.4, -5.2, 30, "red"), (3.2, 5.6, 200, "bone"), (8.6, -2.6, 110, "terracotta")):
        k.push((x, y, 0.32), (0, 0, a))
        k.add([(1.0, 0, 0), (0.35, 0.3, 0), (0.35, -0.3, 0), (0.35, 0, 0.16), (-0.7, 0, 0.02), (-1.2, 0.32, 0.02), (-1.2, -0.32, 0.02),
               (0.3, 0, -0.12)],
              [[0, 1, 3], [0, 3, 2], [1, 4, 3], [3, 4, 2], [0, 7, 1], [0, 2, 7], [1, 7, 4], [7, 2, 4]], c, tone=0.05)
        k.add([(-0.6, 0, 0.03), (-1.25, 0.36, 0.05), (-1.05, 0, 0.05), (-1.25, -0.36, 0.05), (-1.0, 0, -0.05)],
              [[0, 1, 2], [0, 2, 3], [0, 4, 1], [0, 3, 4], [1, 4, 2], [2, 4, 3]], c)
        k.pop()
    # bridge along X
    L, H = 14.6, 4.2

    def arc(t):
        return (L * t, 0.35 + H * (1 - t * t))
    N = 24
    for i in range(N):
        t = -0.98 + 1.96 * (i + 0.5) / N
        x, z = arc(t)
        k.box((x, 0, z + 0.1), (1.16, 5.5, 0.3), "wood", rot=(0, math.degrees(math.atan2(2 * H * t, L)), 0), jitter=0.08, ch=0.06)
    for sy in (-1, 1):
        path = [(arc(-1 + 2 * i / 14)[0], sy * 2.55, arc(-1 + 2 * i / 14)[1] - 0.3) for i in range(15)]
        k.sweep(path, [(-0.28, -0.45), (0.28, -0.45), (0.28, 0.38), (-0.28, 0.38)], "red", light=[0, 0, 0.12, 0], tone=-0.06)
        for h, w in ((2.75, 0.24), (1.55, 0.15)):
            path = [(arc(-0.93 + 1.86 * i / 14)[0], sy * 2.6, arc(-0.93 + 1.86 * i / 14)[1] + h) for i in range(15)]
            if h > 2:
                e0, e1 = path[0], path[-1]
                path = [(e0[0] - 0.9, e0[1], e0[2] - 0.2)] + path + [(e1[0] + 0.9, e1[1], e1[2] - 0.2)]
            k.sweep(path, [(-w, -w), (w, -w), (w, w), (-w, w)], "red", light=[0, 0, 0.18, 0])
        for i in range(7):
            t = -0.93 + 1.86 * i / 6
            x, z = arc(t)
            big = i in (0, 3, 6)
            w = 0.62 if big else 0.36
            k.box((x, sy * 2.6, z + (1.45 if big else 1.3)), (w, w, 3.7 if big else 3.0), "red", ch=0.08)
            if big:
                k.lathe([(0.3, 0), (0.42, 0.12), (0.42, 0.3), (0.26, 0.42), (0.4, 0.72), (0.3, 1.0), (0, 1.3)], 8, "gold",
                        c=(x, sy * 2.6, z + 3.2), hl=[3])
    for sx in (-1, 1):
        k.box((sx * 14.9, 0, 0.25), (2.6, 6.8, 0.6), "stone_dark", ch=0.15)
    # reeds
    for bx, by in ((-9.5, 6.4), (9.8, -6.6)):
        for i in range(7):
            dx, dy = k.rng.uniform(-0.9, 0.9), k.rng.uniform(-0.7, 0.7)
            h = k.rng.uniform(2.6, 4.4)
            k.tube([(bx + dx, by + dy, 0), (bx + dx * 1.2, by + dy * 1.2, h * 0.6), (bx + dx * 1.9, by + dy * 1.6, h)], 0.12, "bamboo", n=4,
                   scale=[1, 0.85, 0.2])


@asset(3500)
def Supply_Stack(k):
    """Barrels, crates and sacks grouped as one prop for shop sides and training sheds."""
    crate(k, (-1.7, 0.6, 0), (3.2, 3.0, 2.9), 4)
    crate(k, (-1.5, 0.75, 2.9), (2.2, 2.2, 1.9), -14)
    barrel(k, (1.5, 0.9, 0), 1.35, 3.3)
    barrel(k, (3.5, -0.4, 0), 1.05, 2.5, "wood_light")
    sack(k, (0.7, -1.7, 0), 1.0, 30)
    sack(k, (-1.3, -2.1, 0), 0.9, 110, col="rope")
    k.push((3.1, -2.5, 0.62), (0, 0, 28))
    k.lathe([(0.55, -1.2), (0.62, -1.15), (0.62, 1.15), (0.55, 1.2)], 10, "navy", rot=(90, 0, 0))
    for y in (-0.7, 0.7):
        k.lathe([(0.6, -0.1), (0.7, 0), (0.6, 0.1)], 10, "rope", c=(0, y, 0), rot=(90, 0, 0))
    k.pop()
    pts = [(1.5 + 0.62 * math.cos(i * 0.75) * (1 - i * 0.012), 0.9 + 0.62 * math.sin(i * 0.75), 3.3 + 0.022 * i) for i in range(26)]
    k.tube(pts, 0.14, "rope", n=5)


@asset(3500)
def Tea_Bench_Parasol(k):
    """Low bench with a crimson cloth and a big paper parasol. A rest spot for the plaza and avenue."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box((sx * 3.0, sy * 1.1, 0.75), (0.5, 0.5, 1.5), "wood_dark")
        k.beam((sx * 3.0, -1.1, 0.7), (sx * 3.0, 1.1, 0.7), 0.3, 0.35, "wood_dark")
    k.beam((-3.0, 0, 0.7), (3.0, 0, 0.7), 0.3, 0.35, "wood_dark")
    for i in range(4):
        k.box((0, -1.2 + i * 0.8, 1.62), (7.4, 0.74, 0.32), "wood", jitter=0.08)
    k.box((-0.4, 0, 1.83), (4.2, 3.3, 0.14), "red", ch=0.03)
    for sy in (-1, 1):
        k.sheet(lambda u, v, s=sy: (-2.5 + 4.2 * u, s * (1.68 + 0.08 * v * math.sin(u * 16)), 1.88 - 0.95 * v), 14, 2, 0.1, "red")
        k.sheet(lambda u, v, s=sy: (-2.54 + 4.28 * u, s * (1.74 + 0.08 * math.sin(u * 16) * (0.8 + 0.2 * v)), 1.12 - 0.12 * v), 14, 1, 0.12, "gold")
    # parasol
    px, py = 2.7, 2.3
    k.box((px, py, 0.4), (1.9, 1.9, 0.8), "stone_dark", ch=0.2, taper=(0.8, 0.8))
    k.lathe([(0.2, 0.5), (0.17, 9.75)], 8, "wood_dark", c=(px, py, 0))
    n = 16
    k.push((px, py, 0), (7, -6, 0))
    top, rim = [], []
    verts, faces, fl = [], [], []
    prof = ((0.25, 10.35), (2.0, 9.95), (3.9, 9.2), (5.6, 8.15))
    for off in (0, -0.14):
        for r, z in prof:
            verts += [(r * math.cos(2 * math.pi * i / n) * (1 if i % 2 else 0.975), r * math.sin(2 * math.pi * i / n) * (1 if i % 2 else 0.975),
                       z + off + (0 if i % 2 else 0.07 * r / 5)) for i in range(n)]
    m = len(prof)
    for s in (0, 1):
        for j in range(m - 1):
            for i in range(n):
                a = (s * m + j) * n
                q = [a + i, a + (i + 1) % n, a + n + (i + 1) % n, a + n + i]
                faces.append(q if s else q[::-1])
        faces.append([s * m * n + i for i in range(n)])
    for i in range(n):
        a, b = (m - 1) * n, (2 * m - 1) * n
        faces.append([a + i, a + (i + 1) % n, b + (i + 1) % n, b + i])

    def paint(p, nrm):
        q = k.stack[0].inverted() @ p
        d = math.hypot(q.x - px + 0.95, q.y - py + 1.1)
        return "bone" if 3.1 < d < 4.3 else "red"
    k.add(verts, faces, "red", jitter=0)
    k.lathe([(4.75, 8.78), (4.95, 8.68), (4.7, 8.86)], n, "bone", spin=0, jitter=0)
    for i in range(n):
        a = 2 * math.pi * i / n
        c, s = math.cos(a), math.sin(a)
        k.tube([(r * c, r * s, z - 0.2) for r, z in prof], 0.06, "wood_light", n=4)
    k.lathe([(0.35, 10.2), (0.42, 10.45), (0.22, 10.65), (0.26, 10.85), (0, 11.05)], 8, "gold")
    k.pop()
    # tea tray
    k.box((1.2, -0.2, 1.98), (1.5, 1.2, 0.14), "ink", ch=0.03)
    k.lathe([(0.2, 2.04), (0.4, 2.15), (0.44, 2.4), (0.26, 2.62), (0.08, 2.66), (0.09, 2.76)], 10, "slate_tile", c=(1.45, -0.1, 0))
    k.tube([(1.45 - 0.36, -0.1, 2.34), (1.45 - 0.6, -0.1, 2.44), (1.45 - 0.68, -0.1, 2.6)], 0.07, "slate_tile", n=5)
    k.tube([(1.45 + 0.35 * math.cos(R(t)), -0.1, 2.5 + 0.42 * math.sin(R(t))) for t in range(0, 181, 36)], 0.045, "wood_light", n=4)
    for x, y in ((0.75, -0.55), (1.15, -0.6)):
        k.lathe([(0.1, 2.04), (0.15, 2.3), (0.11, 2.3), (0.1, 2.16)], 8, "bone", c=(x, y, 0))


@asset(1500)
def Bamboo_Fence(k):
    """12-stud fence module. Posts sit on the module ends, so sections tile without gaps."""
    for sx in (-1, 1):
        k.box((sx * 6.0, 0, 2.6), (0.7, 0.7, 5.2), "wood_dark", ch=0.1)
        k.lathe([(0.55, 0), (0.55, 0.12), (0, 0.42)], 4, "ink", c=(sx * 6.0, 0, 5.15), spin=45)
        k.box((sx * 6.0, 0, 0.25), (1.05, 1.05, 0.5), "stone_dark")
    for i in range(15):
        x = -5.32 + i * 0.76
        h = 4.1 + 0.18 * math.sin(i * 2.1)
        r = 0.32
        k.lathe([(r, 0.05), (r * 0.95, 1.95), (r * 1.14, 2.05), (r * 0.95, 2.15), (r * 0.95, h)], 6, "bamboo",
                c=(x, 0, 0), jitter=0.1, hl=[1, 2])
    for z in (1.0, 3.3):
        for sy in (-1, 1):
            k.tube([(-5.8, sy * 0.36, z), (5.8, sy * 0.36, z)], 0.17, "bamboo", n=6, tone=-0.12)
        for i in range(5):
            x = -4.8 + i * 2.4
            k.box((x, 0, z), (0.2, 1.12, 0.44), "ink", ch=0)


@asset(3000)
def Laundry_Line(k):
    """Two bamboo poles with hanging cloth. Puts signs of daily life in the residential yards."""
    for sx in (-1, 1):
        k.box((sx * 6.5, 0, 0.3), (1.5, 1.5, 0.6), "stone_dark", ch=0.15)
        k.lathe([(0.24, 0.3), (0.22, 8.6), (0.15, 8.7)], 8, "bamboo", c=(sx * 6.5, 0, 0))
        k.beam((sx * 6.5, -0.9, 8.0), (sx * 6.5, 0.9, 8.0), 0.3, 0.35, "wood_dark")
    k.tube([(-7.4, 0, 8.3), (7.4, 0, 8.3)], 0.19, "bamboo", n=7)

    def cloth(x0, w, h, col, ph, band=None):
        def fn(u, v):
            fold = 0.26 * math.sin(u * w * 2.3 + ph) * (0.35 + 0.65 * v) + 0.1 * math.sin(u * w * 5.1 + ph * 2) * v
            return (x0 + w * u * (1 - 0.03 * v), 0.3 * v * v + fold * 0.8 - 0.22, 8.5 - h * v + 0.1 * math.sin(u * math.pi) * -v)
        nu = max(8, int(w * 4))
        k.sheet(fn, nu, 6, 0.12, col)
        k.sheet(lambda u, v: tuple(Vector(fn(u, 0.0)) + Vector((0, 0.44 + 0.0 * u, -1.1 * v))), nu, 1, 0.12, col)
        k.sheet(lambda u, v: tuple(Vector(fn(u, 0.0)) + Vector((0, 0.56 * v - 0.06, 0.04))), nu, 1, 0.12, col, along=(0, 0, 1))
        if band:
            k.sheet(lambda u, v: fn(u, 0.8 + 0.1 * v), nu, 1, 0.2, band)
    cloth(-5.7, 3.4, 5.0, "bone", 0.4, "navy")
    cloth(-1.8, 2.5, 3.6, "navy", 1.7, "bone")
    cloth(1.2, 1.8, 2.8, "red", 0.2)
    cloth(3.4, 2.4, 4.4, "straw", 2.6, "red")
    k.push((-3.6, -2.6, 0))
    k.lathe([(1.1, 0), (1.35, 0.95), (1.2, 0.95), (1.05, 0.3)], 12, "wood_light", hl=[1])
    k.lathe([(1.18, 0.3), (1.29, 0.32), (1.33, 0.55), (1.22, 0.57)], 12, "ink", hl=[1])
    k.lathe([(1.0, 0.3), (1.05, 0.75), (0.6, 1.1), (0, 1.2)], 9, "bone")
    k.pop()


@asset(1500)
def Mossy_Rock_Cluster(k):
    """Three leaning faceted boulders with moss caps. Breaks up flat lawns and hides terrain seams."""
    k.rock((0, 0.4, -0.2), (3.0, 2.4, 4.4), "stone", rot=20)
    k.rock((2.7, -0.7, -0.2), (2.0, 1.7, 2.3), "stone_dark", rot=80)
    k.rock((-2.5, -1.0, -0.2), (1.7, 1.5, 1.6), "stone", rot=150)
    k.rock((0.7, -2.2, -0.1), (0.9, 0.8, 0.8), "stone_dark", rot=10, sub=1)
    for bx, by in ((-1.0, -1.9), (3.9, 0.9), (-3.4, 0.6)):
        for i in range(6):
            a = 60 * i + k.rng.uniform(-15, 15)
            h = k.rng.uniform(0.9, 1.6)
            c, s = math.cos(R(a)), math.sin(R(a))
            k.sweep([(bx, by, 0), (bx + 0.3 * c, by + 0.3 * s, h * 0.7), (bx + 0.8 * c, by + 0.8 * s, h)],
                    [(-0.16, -0.03), (0.16, -0.03), (0, 0.06)], "moss", scale=[1, 0.8, 0.12], tone=0.06)


# ------------------------------------------------------------------ export and preview
def clear():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    for m in list(bpy.data.meshes):
        bpy.data.meshes.remove(m)


def render(objs, name, size, folder, grass=False, setup_only=False):
    """Four views on parchment with a 5-stud figure for scale. The figure is never exported."""
    res, samples = int(os.environ.get("KIT_RES", 640)), int(os.environ.get("KIT_SAMPLES", 20))
    sc = bpy.context.scene
    dim = Vector(size)
    x = -dim.x / 2 - 2.6
    grey = bpy.data.materials.get("Scale") or bpy.data.materials.new("Scale")
    grey.use_nodes = True
    grey.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.09, 0.16, 0.3, 1)
    for c, s in (((0, 0, 1), (1.7, 0.9, 2)), ((0, 0, 3), (2, 1, 2)), ((0, 0, 4.5), (1.1, 1.1, 1)), ((-1.45, 0, 3), (0.8, 0.9, 2)),
                 ((1.45, 0, 3), (0.8, 0.9, 2))):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x + c[0], c[1], c[2]))
        o = bpy.context.object
        o.scale = s
        o.data.materials.append(grey)
    bpy.ops.mesh.primitive_plane_add(size=3000, location=(0, 0, -0.01))
    ground = bpy.data.materials.get("Ground") or bpy.data.materials.new("Ground")
    ground.use_nodes = True
    ground.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.2, 0.3, 0.09, 1) if grass else (0.68, 0.6, 0.44, 1)
    bpy.context.object.data.materials.append(ground)
    sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN"))
    sun.data.energy, sun.data.angle, sun.data.color = 3.4, 0.05, (1, 0.93, 0.8)
    sun.rotation_euler = (R(48), R(8), R(-38))
    sc.collection.objects.link(sun)
    world = bpy.data.worlds.get("W") or bpy.data.worlds.new("W")
    world.use_nodes = True
    bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value, bg.inputs[1].default_value = (0.62, 0.74, 0.95, 1), 0.75
    sc.world = world
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.lens = 60
    sc.render.engine = "CYCLES"
    sc.cycles.device, sc.cycles.samples, sc.cycles.use_denoising, sc.cycles.max_bounces = "CPU", samples, True, 2
    sc.render.resolution_x = sc.render.resolution_y = res
    sc.view_settings.view_transform = "Standard"
    if grass:
        cam.data.lens = 42
        cam.location = (6, -98, 40)
        cam.rotation_euler = (Vector((3, 6, 11)) - cam.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.resolution_y = res * 10 // 16
        sc.render.filepath = os.path.join(folder, f"{name}.png")
        for o in [o for o in bpy.data.objects if o.name.startswith("Cube")]:
            bpy.data.objects.remove(o)
        bpy.ops.render.render(write_still=True)
        return
    if setup_only:
        return
    centre = Vector((-1.6, 0, dim.z * 0.48))
    r = max(6, (Vector((dim.x + 5, dim.y, max(dim.z, 5)))).length / 2)
    for view, (az, el) in {"front": (-90, 6), "side": (0, 6), "back": (90, 6), "threequarter": (-52, 24)}.items():
        d = Vector((math.cos(R(az)) * math.cos(R(el)), math.sin(R(az)) * math.cos(R(el)), math.sin(R(el))))
        cam.location = centre + d * r * 3.65
        cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(folder, f"{name}_{view}.png")
        bpy.ops.render.render(write_still=True)


FAMILY = (("Garden_Pond_Bridge", 0, 0, 0), ("Fire_Watch_Tower", -26, 30, 20), ("Wayside_Shrine", 20, 20, -20),
          ("Roofed_Well", -29, 2, 25), ("Tea_Bench_Parasol", 23, -9, 15), ("Stone_Lantern", 17.5, -1, 0),
          ("Lantern_Post", -18, -9, 0), ("Market_Handcart", -21, -20, 50), ("Supply_Stack", -11, -21, 15),
          ("Training_Dummy", 6, -21, -10), ("Throwing_Target", 13, -20, -20), ("Laundry_Line", 38, 9, -25),
          ("Bamboo_Fence", 2, 26, 0), ("Bamboo_Fence", -10, 26, 0), ("Mossy_Rock_Cluster", 26, -22, 60),
          ("Roof_Water_Tank", 3, 36, 0))


def family(folder):
    """One lawn with every asset, to check that they read as one village."""
    clear()
    for name, x, y, rot in FAMILY:
        before = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=os.path.join(OUT, name, f"{name}_v{VERSION}.glb"))
        for o in set(bpy.data.objects) - before:
            o.rotation_mode = "XYZ"
            o.location, o.rotation_euler = (x, y, 0), (0, 0, R(rot))
    render([], "Family", (0, 0, 5), folder, grass=True)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    folder = None
    if "--render" in argv:
        i = argv.index("--render")
        folder = argv[i + 1]
        del argv[i:i + 2]
        os.makedirs(folder, exist_ok=True)
    if "--family" in argv:
        return family(folder)
    names = argv or list(ASSETS)
    os.makedirs(OUT, exist_ok=True)
    clear()
    atlas = make_atlas(os.path.join(OUT, "NLO_VillageKit_Palette.png"))
    for i, name in enumerate(names):
        clear()
        fn, budget = ASSETS[name]
        k = Kit(name, seed=11 + list(ASSETS).index(name))
        fn(k)
        objs, rep = k.finish(atlas)
        path = os.path.join(OUT, name)
        os.makedirs(path, exist_ok=True)
        for o in bpy.data.objects:
            o.select_set(o in objs)
        bpy.ops.export_scene.gltf(filepath=os.path.join(path, f"{name}_v{VERSION}.glb"), export_format="GLB", use_selection=True,
                                  export_yup=True, export_apply=True)
        rep["z_fight"], rep["z_fight_at"] = z_fight(objs, max(rep["size"]) / 110)
        rep.update(name=name, budget=budget, about=fn.__doc__, total=sum(rep["tris"].values()))
        with open(os.path.join(path, "report.json"), "w") as f:
            json.dump(rep, f, indent=1)
        flag = "OK " if not (rep["open_edges"] or rep["degenerate"] or rep["floating"] or rep["z_fight"] or rep["total"] > budget) else "FIX"
        print("KIT", flag, name, json.dumps({q: rep[q] for q in ("total", "budget", "size", "base_z", "open_edges", "degenerate", "floating", "floating_at", "z_fight", "z_fight_at")}),
              flush=True)
        if folder:
            render(objs, name, rep["size"], folder)


if __name__ == "__main__":
    main()
