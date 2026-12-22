"""Shared modelling helpers for the NLO village kit.

1 Blender unit = 1 stud. Z up, front faces -Y, origin at the base centre.
Every asset is a list of closed pieces. finish() joins them, bakes painted tone (AO, height, edge light)
into the UVs of one shared palette atlas, and returns one `Body` mesh plus an optional `Glow` mesh.
"""
import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

# name: sRGB mid tone. The atlas adds a cool shadow and a warm light for each one.
PALETTE = {
    "ink": (46, 40, 44), "wood_dark": (92, 58, 40), "wood": (140, 90, 54), "wood_light": (190, 138, 86),
    "red": (194, 54, 44), "terracotta": (178, 80, 48), "slate_tile": (74, 84, 100), "plaster": (238, 222, 192),
    "stone": (156, 150, 140), "stone_dark": (108, 105, 103), "moss": (118, 130, 62), "straw": (198, 160, 98),
    "rope": (228, 206, 156), "paper": (255, 222, 156), "iron": (66, 68, 78), "gold": (216, 164, 62),
    "navy": (46, 62, 110), "water": (112, 184, 198), "bamboo": (150, 146, 84), "bone": (243, 239, 230),
}
NAMES = list(PALETTE)
COLS, ROWS, ATLAS = 5, 4, 512

# mesh part each colour belongs to when an asset is split by material (buildings)
PARTS = {"plaster": "Plaster", "plaster_shade": "Plaster", "stone": "Stone", "stone_dark": "Stone", "terracotta": "Roof",
         "slate_tile": "Roof", "sage": "Roof", "ink": "Trim", "red": "Trim", "wood": "Timber", "wood_dark": "Timber",
         "wood_light": "Timber", "wood_pale": "Timber"}


def extend_palette(extra, cols, rows):
    """Use a bigger palette sheet. Call before make_atlas; the village kit keeps its own 5 x 4 sheet."""
    global NAMES, COLS, ROWS
    PALETTE.update(extra)
    NAMES, COLS, ROWS = list(PALETTE), cols, rows


def make_atlas(path):
    """Paint the palette: each cell runs dark (bottom) to light (top) in four soft steps."""
    img = bpy.data.images.new("NLO_VillageKit_Palette", ATLAS, ATLAS)
    px = [0.0] * (ATLAS * ATLAS * 4)
    for y in range(ATLAS):
        row = min(ROWS - 1, y * ROWS // ATLAS)
        v = (y * ROWS / ATLAS) % 1.0
        step = v * 4
        soft = (math.floor(step) + min(1, max(0, (step % 1 - 0.3) / 0.4))) / 4
        v = 0.45 * v + 0.55 * soft
        for x in range(ATLAS):
            i = min(len(NAMES) - 1, row * COLS + min(COLS - 1, x * COLS // ATLAS))
            mid = [c / 255 for c in PALETTE[NAMES[i]]]
            if v < 0.5:
                k = v * 2
                dark = [mid[0] * 0.36, mid[1] * 0.36, min(1, mid[2] * 0.42 + 0.035)]
                rgb = [d + (m - d) * k for d, m in zip(dark, mid)]
            else:
                k = (v - 0.5) * 2
                light = [min(1, mid[0] * 1.22 + 0.07), min(1, mid[1] * 1.2 + 0.055), min(1, mid[2] * 1.12 + 0.03)]
                rgb = [m + (l - m) * k for l, m in zip(light, mid)]
            o = (y * ATLAS + x) * 4
            px[o:o + 4] = rgb + [1.0]
    img.pixels = px
    img.filepath_raw = path
    img.file_format = "PNG"
    img.save()
    return img


def swatch_uv(name, tone):
    i = NAMES.index(name)
    return ((i % COLS + 0.5) / COLS, (i // COLS + 0.08 + 0.84 * min(1, max(0, tone))) / ROWS)


class Kit:
    def __init__(self, name, seed=1):
        self.name, self.pieces, self.stack = name, [], [Matrix.Identity(4)]
        self.hulls = []  # convex collision solids, as lists of world points
        self.rng = random.Random(seed)

    # --- transforms -------------------------------------------------------
    def push(self, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0):
        m = Matrix.Translation(loc)
        for axis, a in zip("XYZ", rot):
            m = m @ Matrix.Rotation(math.radians(a), 4, axis)
        self.stack.append(self.stack[-1] @ m @ Matrix.Scale(scale, 4))

    def pop(self):
        self.stack.pop()

    # --- piece ------------------------------------------------------------
    def add(self, verts, faces, col, light=None, glow=False, tone=0.0, jitter=0.05, may_float=False, group=None, ao=1.0):
        """Add one closed piece. `light` is a per-face tone lift, `col` a name or f(centre, normal)."""
        bm = bmesh.new()
        layer = bm.faces.layers.float.new("light")
        bv = [bm.verts.new(self.stack[-1] @ Vector(v)) for v in verts]
        for i, f in enumerate(faces):
            if len(set(f)) < 3:
                continue
            try:
                face = bm.faces.new([bv[j] for j in f])
            except ValueError:
                continue
            face[layer] = light[i] if light else 0.0
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
        bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-4)
        loose = [v for v in bm.verts if not v.link_faces]
        bmesh.ops.delete(bm, geom=loose, context="VERTS")
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        if bm.calc_volume(signed=True) < 0:
            bmesh.ops.reverse_faces(bm, faces=bm.faces)
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
        self.pieces.append(dict(bm=bm, col=col, glow=glow, may_float=may_float, group=group, ao=ao,
                                tone=tone + self.rng.uniform(-jitter, jitter)))

    def solid(self, pts):
        """Add a convex collision solid from its corner points."""
        self.hulls.append([self.stack[-1] @ Vector(p) for p in pts])

    def solid_box(self, c, s, rot=(0, 0, 0)):
        self.push(c, rot)
        self.solid([(x * s[0] / 2, y * s[1] / 2, z * s[2] / 2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)])
        self.pop()

    # --- primitives -------------------------------------------------------
    def box(self, c, s, col, rot=(0, 0, 0), ch=0.08, taper=(1, 1), **kw):
        """Chamfered box. The chamfer faces are painted lighter, like a brushed edge highlight."""
        ch = min(ch, min(s) * 0.3)
        hx, hy, hz = (d / 2 for d in s)
        if ch < 0.055:  # small member: a plain 12-triangle box with a lighter top
            verts = [(x * hx * (taper[0] if z > 0 else 1), y * hy * (taper[1] if z > 0 else 1), z * hz)
                     for z in (-1, 1) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            faces = [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
            self.push(c, rot)
            self.add(verts, faces, col, [0, 0.08, 0.04, 0.04, 0.04, 0.04], **kw)
            self.pop()
            return
        vid, verts, faces, light = {}, [], [], []
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1):
                    for ax in range(3):
                        p = [sx * (hx - ch * (ax != 0)), sy * (hy - ch * (ax != 1)), sz * (hz - ch * (ax != 2))]
                        if sz > 0:
                            p[0] *= taper[0]
                            p[1] *= taper[1]
                        vid[sx, sy, sz, ax] = len(verts)
                        verts.append(p)
        for ax in range(3):
            o1, o2 = [a for a in range(3) if a != ax]
            for sg in (-1, 1):
                q = []
                for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    k = [0, 0, 0]
                    k[ax], k[o1], k[o2] = sg, a, b
                    q.append(vid[(*k, ax)])
                faces.append(q)
                light.append(0.0)
        for a1, a2, a3 in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
            for s1 in (-1, 1):
                for s2 in (-1, 1):
                    k, m = [0, 0, 0], [0, 0, 0]
                    k[a1], k[a2], k[a3] = s1, s2, -1
                    m[a1], m[a2], m[a3] = s1, s2, 1
                    faces.append([vid[(*k, a1)], vid[(*k, a2)], vid[(*m, a2)], vid[(*m, a1)]])
                    light.append(0.2)
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1):
                    faces.append([vid[sx, sy, sz, a] for a in range(3)])
                    light.append(0.24)
        self.push(c, rot)
        self.add(verts, faces, col, light, **kw)
        self.pop()

    def beam(self, a, b, w, d, col, ch=0.07, ext=0.0, **kw):
        """Chamfered timber between two points. w is across, d is the more vertical size."""
        a, b = Vector(a), Vector(b)
        z = (b - a).normalized()
        up = Vector((0, 0, 1)) if abs(z.z) < 0.95 else Vector((0, 1, 0))
        x = up.cross(z).normalized()
        y = z.cross(x)
        m = Matrix((x, y, z)).transposed().to_4x4()
        self.stack.append(self.stack[-1] @ Matrix.Translation((a + b) / 2) @ m)
        self.box((0, 0, 0), (w, d, (b - a).length + 2 * ext), col, ch=ch, **kw)
        self.stack.pop()

    def lathe(self, prof, n, col, c=(0, 0, 0), rot=(0, 0, 0), spin=0.0, hl=None, **kw):
        """Revolve (radius, z) points. `hl` lifts the tone of the listed bands."""
        verts, faces, light = [], [], []
        for r, z in prof:
            for i in range(n):
                a = 2 * math.pi * i / n + math.radians(spin)
                verts.append((r * math.cos(a), r * math.sin(a), z))
        for j in range(len(prof) - 1):
            for i in range(n):
                k = (i + 1) % n
                faces.append([j * n + i, j * n + k, (j + 1) * n + k, (j + 1) * n + i])
                light.append(0.18 if hl and j in hl else 0.0)
        ring = prof[0] == prof[-1]  # a closed profile is a hoop and needs no caps
        if prof[0][0] > 1e-4 and not ring:
            faces.append(list(range(n))[::-1])
            light.append(0.0)
        if prof[-1][0] > 1e-4 and not ring:
            faces.append([(len(prof) - 1) * n + i for i in range(n)])
            light.append(0.05)
        self.push(c, rot)
        self.add(verts, faces, col, light, **kw)
        self.pop()

    def sweep(self, path, section, col, scale=None, up=(0, 0, 1), light=None, closed=False, **kw):
        """Sweep a closed 2D section (side, up) along a path."""
        P = [Vector(p) for p in path]
        n, m = len(P), len(section)
        verts, faces, fl = [], [], []
        for i, p in enumerate(P):
            if closed:
                t = P[(i + 1) % n] - P[i - 1]
            else:
                t = P[min(i + 1, n - 1)] - P[max(i - 1, 0)]
            t.normalize()
            u = Vector(up)
            side = t.cross(u)
            if side.length < 1e-3:
                side = t.cross(Vector((0.3, 1, 0)))
            side.normalize()
            u = side.cross(t)
            k = scale[i] if scale else 1.0
            verts += [p + (side * a + u * b) * k for a, b in section]
        for i in range(n if closed else n - 1):
            for j in range(m):
                a, b = i * m + j, i * m + (j + 1) % m
                i2 = (i + 1) % n
                faces.append([a, b, i2 * m + (j + 1) % m, i2 * m + j])
                fl.append(light[j] if light else 0.0)
        if not closed:
            faces += [list(range(m))[::-1], [(n - 1) * m + j for j in range(m)]]
            fl += [0.1, 0.1]
        self.add(verts, faces, col, fl, **kw)

    def tube(self, path, r, col, n=6, scale=None, **kw):
        sec = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)]
        self.sweep(path, sec, col, scale, **kw)

    def sheet(self, fn, nu, nv, th, col, along=(0, 1, 0), **kw):
        """A thin closed cloth. fn(u, v) gives the surface, `along` is the thickness direction."""
        verts, faces = [], []
        for off in (-th / 2, th / 2):
            for j in range(nv + 1):
                for i in range(nu + 1):
                    p = Vector(fn(i / nu, j / nv))
                    verts.append(p + Vector(along) * off)
        w, half = nu + 1, (nu + 1) * (nv + 1)
        for j in range(nv):
            for i in range(nu):
                a = j * w + i
                faces.append([a, a + 1, a + w + 1, a + w])
                faces.append([half + a, half + a + w, half + a + w + 1, half + a + 1])
        rim = [i for i in range(w)] + [j * w + nu for j in range(1, nv + 1)]
        rim += [nv * w + i for i in range(nu - 1, -1, -1)] + [j * w for j in range(nv - 1, 0, -1)]
        for a, b in zip(rim, rim[1:] + rim[:1]):
            faces.append([a, half + a, half + b, b])
        self.add(verts, faces, col, **kw)

    def rock(self, c, s, col, rot=0, cuts=11, moss=True, sub=2, **kw):
        """A faceted boulder: a sphere sliced by random planes, with moss on the upward faces."""
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
        planes = []
        for _ in range(cuts):
            d = Vector((self.rng.gauss(0, 1), self.rng.gauss(0, 1), self.rng.gauss(0, 0.8))).normalized()
            planes.append((d, self.rng.uniform(0.62, 0.86)))
        planes.append((Vector((0.1, 0.05, 1)).normalized(), 0.7))
        for v in bm.verts:
            for d, k in planes:
                over = v.co.dot(d) - k
                if over > 0:
                    v.co -= d * over
            v.co.z = max(v.co.z, -0.55)
        bmesh.ops.dissolve_limit(bm, angle_limit=0.1, verts=bm.verts, edges=bm.edges)
        bmesh.ops.triangulate(bm, faces=bm.faces)
        verts = [(v.co.x * s[0], v.co.y * s[1], (v.co.z + 0.5) * s[2]) for v in bm.verts]
        faces = [[v.index for v in f.verts] for f in bm.faces]
        light = [self.rng.uniform(-0.05, 0.07) for _ in faces]
        bm.free()
        fn = (lambda p, n: "moss" if n.z > 0.86 else col) if moss else col
        self.push(c, (0, 0, rot))
        self.add(verts, faces, fn, light, **kw)
        self.pop()

    # --- roof system ------------------------------------------------------
    def roof(self, z, ax, ay, tx, h, lift, col="terracotta", th=0.35, rib=1.1, rr=0.2, gable=False, trim="ink",
             nt=3, ns=6, ornament=1.0, ridge=True, ty=0.0, rafters=0.0, soffit=None, collide=False, rafter=(0.4, 0.45)):
        """Tiled roof with a concave sweep and lifted corners. The ridge runs along X, 2*tx long.

        With ty > 0 the slopes stop at a tx x ty rectangle: a skirt roof, or the lower half of a hip-and-gable roof.
        """
        def curve(t):
            return 0.55 * t + 0.45 * t * t

        def point(side, s, t):
            if side in "NS":
                w, d = ax + (tx - ax) * t, ay + (ty - ay) * t
                x, y = s * w, d * (-1 if side == "S" else 1)
            else:
                w, d = ay + (ty - ay) * t, ax + (tx - ax) * t
                x, y = d * (-1 if side == "W" else 1), s * w
            return Vector((x, y, z + h * curve(t) + lift * abs(s) ** 3 * (1 - t) ** 2))

        for side in ("NS" if gable else "NSEW"):
            verts, faces = [], []
            for off in (0, -th):
                for j in range(nt + 1):
                    for i in range(ns + 1):
                        verts.append(point(side, i / ns * 2 - 1, j / nt) + Vector((0, 0, off)))
            w, half = ns + 1, (ns + 1) * (nt + 1)
            for j in range(nt):
                for i in range(ns):
                    a = j * w + i
                    faces.append([a, a + 1, a + w + 1, a + w])
                    faces.append([half + a, half + a + w, half + a + w + 1, half + a + 1])
            rim = list(range(w)) + [j * w + ns for j in range(1, nt + 1)]
            rim += [nt * w + i for i in range(ns - 1, -1, -1)] + [j * w for j in range(nt - 1, 0, -1)]
            for a, b in zip(rim, rim[1:] + rim[:1]):
                faces.append([a, half + a, half + b, b])
            paint = (lambda p, n: soffit if n.z < -0.4 else col) if soffit else col
            self.add(verts, faces, paint, tone=-0.12, jitter=0.0, group="Roof", ao=0.6 if collide else 1.0)
            if collide:
                for t0, t1 in ((0.0, 0.5), (0.5, 1.0)):
                    c = [point(side, q, t) - Vector((0, 0, lift * abs(q) ** 3 * (1 - t) ** 2)) for t in (t0 or -0.03, t1) for q in (-1.02, 1.02)]
                    self.solid([v + Vector((0, 0, off)) for v in c for off in (rr * 0.5, -0.7)])
            if rafters:
                wide = ax if side in "NS" else ay
                m = max(2, round(2 * wide / rafters))
                for c in range(m):
                    x = -wide + (c + 0.5) * 2 * wide / m
                    top_w = tx if side in "NS" else ty
                    end = 0.5 if abs(x) <= top_w else min(0.5, 0.9 * (wide - abs(x)) / max(1e-3, wide - top_w))
                    if end < 0.14 or abs(x) > 0.86 * wide:
                        continue
                    q = [point(side, x / (wide + (top_w - wide) * t), t) + Vector((0, 0, -th - 0.2)) for t in (0.05, end)]
                    self.beam(q[0], q[1], *rafter, "wood_dark", ch=0)
            # round cover tiles, clipped where the hip cuts them off
            width, top = (ax, tx) if side in "NS" else (ay, ty)
            count = max(2, round(2 * width / rib))
            for c in range(count):
                x = -width + (c + 0.5) * 2 * width / count
                end = 1.0 if abs(x) <= top + 1e-6 else (width - abs(x)) / (width - top)
                if end < 0.12:
                    continue
                path = []
                for j in range(nt + 1):
                    t = end * j / nt
                    path.append(point(side, max(-1, min(1, x / max(1e-3, width + (top - width) * t))), t)
                                + Vector((0, 0, rr * 0.25)))
                out = (path[0] - path[1]).normalized() * rr * 0.9
                path[0] = path[0] + out
                sec = [(rr, -rr * 0.4), (rr * 0.55, rr * 0.85), (-rr * 0.55, rr * 0.85), (-rr, -rr * 0.4)]
                self.sweep(path, sec, col, light=[0.02, 0.16, 0.02, -0.1], tone=0.04, jitter=0.05)
            # dark fascia under the eave
            run = (ay - ty) if side in "NS" else (ax - tx)
            f, inset = 0.16, 0.03 * run
            if abs(inset - f) < 0.05:  # never flush with the roof edge, or the two faces flicker
                inset = f - 0.05 if inset < f else f + 0.05
            path = [point(side, i / ns * 2 - 1, inset / run) + Vector((0, 0, -th - 0.12)) for i in range(ns + 1)]
            self.sweep(path, [(-f, -f), (f, -f), (f, f), (-f, f)], trim, light=[0, 0, 0, 0.1])
        # hip or gable edge ridges, ending in an upward tip
        for sx in (-1, 1):
            for side in "NS":
                nudge = 0.07 * sx if side == "S" else 0  # the two slopes meet at the ridge; keep their faces apart
                path = [point(side, sx, 1 - j / 4) + Vector((nudge, 0, 0.1)) for j in range(5)]
                d = (path[-1] - path[-2]).normalized()
                tip = 0.75 * ornament
                path += [path[-1] + d * tip * 0.6 + Vector((0, 0, tip * 0.25)),
                         path[-1] + d * tip + Vector((0, 0, tip * 0.75))]
                r = rr * 1.35
                sec = [(-r, -r), (r, -r), (r, r * 0.7), (0, r * 1.25), (-r, r * 0.7)]
                self.sweep(path, sec, trim, scale=[1] * 5 + [0.85, 0.4], light=[0, 0.05, 0.2, 0.2, 0.05])
        top = z + h
        if ridge:
            L = max(tx, 0.35)
            self.box((0, 0, top + 0.12), (2 * L + 0.5, 0.95 * ornament, 0.55 * ornament), trim, ch=0.1)
            self.box((0, 0, top + 0.12 + 0.42 * ornament), (2 * L + 0.8, 0.6 * ornament, 0.34 * ornament), trim,
                     ch=0.1, tone=0.12)
            if tx > 1:
                for sx in (-1, 1):
                    self.curl((sx * (L + 0.15), 0, top + 0.05), 0.85 * ornament * (0.72 if gable else 1), sx)
        return top

    def curl(self, c, s, sx, col="ink"):
        """Original ridge-end ornament: one rising wave that curls back over a gold bead."""
        path, sc = [], []
        for i in range(12):  # rise outward, then hook back in and taper to a point
            a = math.radians(-95 + i * 27)
            r = s * (0.92 - 0.05 * i)
            path.append((c[0] + sx * (r * math.cos(a) + 0.15 * s), c[1], c[2] + s * 0.95 + r * math.sin(a)))
            sc.append(1.15 - 0.085 * i)
        q = 0.2 * s
        self.sweep(path, [(-q * 1.6, -q), (q * 1.6, -q), (q * 1.6, q), (-q * 1.6, q)], col, scale=sc, up=(0, 1, 0.01),
                   light=[0.16, 0, 0.16, 0.05])
        self.box((c[0], c[1], c[2] + s * 0.18), (s * 0.58, s * 0.92, s * 0.75), col)
        self.lathe([(0, -s * 0.36), (s * 0.2, -s * 0.3), (s * 0.28, 0), (s * 0.2, s * 0.3), (0, s * 0.36)], 8, "gold",
                   c=(c[0] + sx * s * 0.2, c[1], c[2] + s * 0.92), rot=(90, 0, 0))

    # --- finish -----------------------------------------------------------
    def check(self):
        """Piece-level checks: closed surfaces, and every piece connected to the ground through its neighbours."""
        # neighbours are found by bounding box first, so whole buildings stay quick
        open_edges = sum(1 for p in self.pieces for e in p["bm"].edges if not e.is_manifold)
        tiny = sum(1 for p in self.pieces for f in p["bm"].faces if f.calc_area() < 1e-6)
        trees, low, boxes = [], [], []
        for p in self.pieces:
            bm = p["bm"].copy()
            for v in bm.verts:
                v.co += v.normal * 0.02
            trees.append((BVHTree.FromBMesh(bm), [v.co.copy() for v in bm.verts]))
            low.append(min(v.co.z for v in bm.verts))
            boxes.append([f(v.co[a] for v in bm.verts) for f in (min, max) for a in range(3)])
            bm.free()

        def inside(tree, pt):
            # count crossings: the nearest face alone gives wrong answers beside sharp edges
            d, n = Vector((0.137, 0.271, 0.953)).normalized(), 0
            pt = pt.copy()
            while n < 40:
                loc, _, _, _ = tree.ray_cast(pt, d)
                if loc is None:
                    break
                n, pt = n + 1, loc + d * 1e-4
            return n % 2 == 1

        ground = max(0.0, min(low))  # a module made to stand on another one starts at its own foot
        todo = [i for i, z in enumerate(low) if z < ground + 0.06]
        seen = set(todo)
        while todo:
            i = todo.pop()
            for j in range(len(trees)):
                if j in seen:
                    continue
                a, b = boxes[i], boxes[j]
                if a[0] > b[3] or b[0] > a[3] or a[1] > b[4] or b[1] > a[4] or a[2] > b[5] or b[2] > a[5]:
                    continue
                if (trees[i][0].overlap(trees[j][0]) or inside(trees[i][0], trees[j][1][0])
                        or inside(trees[j][0], trees[i][1][0])):
                    seen.add(j)
                    todo.append(j)
        floating = [i for i in range(len(trees)) if i not in seen and not self.pieces[i]["may_float"]]
        return dict(open_edges=open_edges, degenerate=tiny, floating=len(floating), pieces=len(self.pieces),
                    floating_at=[[str(self.pieces[i]["col"])[:9]] + [round(c, 1) for c in trees[i][1][0]] for i in floating[:8]])

    def finish(self, atlas, ao_dist=None, split=False):
        report = self.check()
        pts = [v.co for p in self.pieces for v in p["bm"].verts]
        lo = Vector([min(p[i] for p in pts) for i in range(3)])
        hi = Vector([max(p[i] for p in pts) for i in range(3)])
        size = hi - lo
        ao_dist = ao_dist or max(0.8, min(5.0, size.length * 0.14))
        # one occluder made of every piece, plus the ground
        av, af = [], []
        for p in self.pieces:
            base = len(av)
            p["bm"].verts.index_update()
            av += [v.co.copy() for v in p["bm"].verts]
            af += [[base + v.index for v in f.verts] for f in p["bm"].faces]
        g = len(av)
        av += [Vector((x * 200, y * 200, lo.z - 0.02)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        af.append([g, g + 1, g + 2, g + 3])
        tree = BVHTree.FromPolygons(av, af)
        rng = random.Random(7)
        dirs = []
        while len(dirs) < 20:
            d = Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1)))
            if 0.1 < d.length < 1:
                dirs.append(d.normalized())

        def ao(p, n):
            free = 0.0
            for d in dirs:
                v = (d + n * 1.02).normalized()
                hit = tree.ray_cast(p + n * 0.03, v, ao_dist)
                free += 1.0 if hit[0] is None else hit[3] / ao_dist
            return free / len(dirs)

        out = []
        def part(p):
            if p["glow"]:
                return "Glow"
            if not split:
                return "Body"
            return p["group"] or PARTS.get(p["col"] if isinstance(p["col"], str) else "stone", "Details")

        order = ["Body", "Stone", "Timber", "Plaster", "Roof", "Trim", "Details", "Glow"]
        for key in order:
            glow = key == "Glow"
            verts, faces, uvs = [], [], []
            for p in self.pieces:
                if part(p) != key:
                    continue
                bm, base = p["bm"], len(verts)
                layer = bm.faces.layers.float["light"]
                verts += [v.co.copy() for v in bm.verts]
                for f in bm.faces:
                    c, n = f.calc_center_median(), f.normal
                    name = p["col"](c, n) if callable(p["col"]) else p["col"]
                    faces.append([base + v.index for v in f.verts])
                    for v in f.verts:
                        q = v.co.lerp(c, 0.12)
                        k = 0.75 if glow else p["ao"]
                        hgt = (v.co.z - lo.z) / max(0.1, size.z) - 0.5
                        tone = 0.6 + p["tone"] + f[layer] + 0.12 * n.z + 0.1 * hgt
                        tone -= 0.18 if glow else 0.0
                        tone -= (0.25 if glow else 0.55) * (1 - max(0.25, ao(q, n))) * k
                        uvs.append(swatch_uv(name, tone))
            if not faces:
                continue
            mesh = bpy.data.meshes.new(f"{self.name}_{key}")
            mesh.from_pydata(verts, [], faces)
            layer = mesh.uv_layers.new(name="UVMap")
            for i, uv in enumerate(uvs):
                layer.data[i].uv = uv
            mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
            mesh.set_sharp_from_angle(angle=math.radians(38))
            mesh.materials.append(material(atlas, glow))
            obj = bpy.data.objects.new(mesh.name, mesh)
            bpy.context.scene.collection.objects.link(obj)
            out.append(obj)
        report["tris"] = {o.name: sum(len(p.vertices) - 2 for p in o.data.polygons) for o in out}
        report["size"] = [round(v, 2) for v in size]
        report["base_z"] = round(lo.z, 3)
        report["centre_xy"] = [round((lo.x + hi.x) / 2, 2), round((lo.y + hi.y) / 2, 2)]
        return out, report


def tree_of(objs):
    v, f = [], []
    for o in objs:
        b = len(v)
        v += [p.co.copy() for p in o.data.vertices]
        f += [[b + i for i in p.vertices] for p in o.data.polygons]
    return BVHTree.FromPolygons(v, f)


def z_fight(objs, step, every=False):
    """Count spots where a second face lies on a visible one, facing the same way: those flicker in a game engine."""
    see, corners, polys = tree_of(objs), [], []
    for o in objs:
        polys += [[len(corners) + i for i in p.vertices] for p in o.data.polygons]
        corners += [v.co for v in o.data.vertices]
    lo = [min(p.co[a] for o in objs for p in o.data.vertices) for a in range(3)]
    hi = [max(p.co[a] for o in objs for p in o.data.vertices) for a in range(3)]
    at = []
    for axis, sign in ((2, -1), (1, 1), (1, -1), (0, 1), (0, -1)):
        a, b = [q for q in range(3) if q != axis]
        v = Vector((0, 0, 0))
        v[axis] = sign
        for i in range(int((hi[a] - lo[a]) / step)):
            for j in range(int((hi[b] - lo[b]) / step)):
                p = Vector((0, 0, 0))
                p[a], p[b] = lo[a] + step * (i + 0.47), lo[b] + step * (j + 0.53)
                p[axis] = lo[axis] - 5 if sign > 0 else hi[axis] + 5
                h = see.ray_cast(p, v)
                if h[0] is None or abs(h[1].dot(v)) < 0.2:
                    continue
                for q in see.find_nearest_range(h[0], 0.012):
                    if q[2] == h[2] or q[1].dot(h[1]) < 0.999:
                        continue
                    c = [corners[k] for k in polys[q[2]]]
                    w = [(c[(k + 1) % len(c)] - c[k]).cross(h[0] - c[k]).dot(q[1]) / max(1e-9, (c[(k + 1) % len(c)] - c[k]).length) for k in range(len(c))]
                    if min(w) > 0.004:  # really inside the other face, not just beside it
                        at.append([round(c, 3) for c in h[0]] + ["xyz"[axis]])
                        break
    return len(at), at if every else at[::max(1, len(at) // 12)]


def export_hulls(kit, path):
    """Write the collision solids as one GLB: each object is convex, so Hull fidelity in Studio is exact."""
    objs = []
    for i, pts in enumerate(kit.hulls):
        bm = bmesh.new()
        for p in pts:
            bm.verts.new(p)
        hull = bmesh.ops.convex_hull(bm, input=bm.verts)
        bmesh.ops.delete(bm, geom=list({g for g in hull["geom_unused"] + hull["geom_interior"] if isinstance(g, bmesh.types.BMVert)}),
                         context="VERTS")
        mesh = bpy.data.meshes.new(f"Col_{i + 1:02d}")
        bm.to_mesh(mesh)
        bm.free()
        o = bpy.data.objects.new(mesh.name, mesh)
        bpy.context.scene.collection.objects.link(o)
        objs.append(o)
    for o in bpy.data.objects:
        o.select_set(o in objs)
    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB", use_selection=True, export_yup=True)
    for o in objs:
        bpy.data.objects.remove(o)
    return len(objs)


def material(atlas, glow):
    name = "NLO_Kit_Glow" if glow else "NLO_Kit_Paint"
    mat = bpy.data.materials.get(name)
    if mat:
        return mat
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = atlas
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.92
    bsdf.inputs["Metallic"].default_value = 0.0
    if glow:
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = 0.6
    return mat
