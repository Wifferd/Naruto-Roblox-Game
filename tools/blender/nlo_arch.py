"""Modular Japanese-style building parts for NLO, on top of nlo_kit.

Walls are runs of bays. facade() walks from a to b with the outside on its right, so go counter-clockwise around a
building. Every bay brings its own collision, and door bays stay open.
"""
import math

from mathutils import Vector

from nlo_kit import Kit


class Arch(Kit):
    def facade(self, a, b, z, h, bays, dado=4.2, wood="wood", post="wood_dark", wall="plaster", frame="wood_dark", head=2.4,
               skirt=None, post_w=1.1, collide=True, fine=True):
        """bays: letters, or (letter, width). P paper window, W wall, L slatted window, R round window, S shuttered window,
        D doorway (15 tall at most), O open."""
        a, b = Vector(a), Vector(b)
        length = (b - a).length
        spec = [q if isinstance(q, tuple) else (q, None) for q in bays]
        free = (length - sum(w for _, w in spec if w)) / max(1, sum(1 for _, w in spec if not w))
        self.push((a.x, a.y, z), (0, 0, math.degrees(math.atan2(b.y - a.y, b.x - a.x))))
        x = 0.0
        edges = [0.0]
        solid = None  # start of the current run of closed bays, merged into one collision box
        for kind, w in spec:
            w = w or free
            self.bay(kind, x, w, h, dado, wood, wall, frame, head, skirt, collide, fine)
            if kind in "DO":
                if solid is not None and collide:
                    self.solid_box(((solid + x) / 2, 0.5, h / 2), (x - solid, 1.0, h))
                solid = None
            elif solid is None:
                solid = x
            x += w
            edges.append(x)
        if solid is not None and collide:
            self.solid_box(((solid + x) / 2, 0.5, h / 2), (x - solid, 1.0, h))
        for e in edges:
            self.box((e, 0.35, h / 2), (post_w, 1.5, h), post, ch=0.09 if fine else 0)
        self.box((length / 2, 0.35, h - 0.55), (length + (0.88 if abs(b.x - a.x) > abs(b.y - a.y) else 0.7), 1.7, 1.0), post, ch=0.1)
        self.pop()

    def bay(self, kind, x, w, h, dado, wood, wall, frame, head, skirt, collide, fine):
        c, top = x + w / 2, h - head

        def panel(x0, x1, z0, z1, col=wall):
            if z1 - z0 > 0.05 and x1 - x0 > 0.05:
                self.box(((x0 + x1) / 2, 0.5, (z0 + z1) / 2), (x1 - x0, 0.9, z1 - z0), col, ch=0, jitter=0.015, ao=0.3, tone=0.02)
        if kind == "O":
            return
        if kind == "D":
            dh = min(15.0, h - 1.6)
            panel(x, x + w, dh, h)
            self.box((c, 0.35, dh + 0.35), (w, 1.7, 0.8), frame, ch=0.1)
            for s in (-1, 1):
                self.box((c + s * (w / 2 - 0.75), 0.35, dh / 2), (0.7, 1.6, dh), "red", ch=0.08)
            if collide:
                self.solid_box((c, 0.5, (dh + h) / 2), (w, 1.0, h - dh))
            return
        # lower wall: boards, or the tile-and-plaster lattice of a storehouse
        if skirt:
            self.box((c, 0.3, skirt / 2), (w, 0.9, skirt), "slate_tile", ch=0, tone=-0.1)
            step = 3.0
            for sg in (-1, 1):
                k = -math.ceil(skirt / step)
                while k * step < w + skirt:
                    q = k * step
                    # line px = q + sg * pz, clipped to the bay
                    p = []
                    for pz in (0.0, skirt):
                        p.append([q + (pz if sg > 0 else skirt - pz), pz])
                    (x0, z0), (x1, z1) = p
                    lo, hi = 0.0, 1.0
                    dx = x1 - x0
                    for lim, sign in ((0.0, 1), (w, -1)):
                        t = (lim - x0) / dx
                        if dx * sign > 0:
                            lo = max(lo, t)
                        else:
                            hi = min(hi, t)
                    if hi - lo > 0.08:
                        deep = -0.17 if sg > 0 else -0.13  # one direction lies over the other
                        self.beam((x + x0 + dx * lo, deep, z0 + (z1 - z0) * lo), (x + x0 + dx * hi, deep, z0 + (z1 - z0) * hi), 0.16, 0.34,
                                  "plaster", ch=0, jitter=0.01)
                    k += 1
            self.box((c, 0.3, skirt + 0.2), (w, 1.2, 0.45), "stone_dark", ch=0.08)
        elif dado:
            n = max(2, round(w / (2.1 if fine else 3.4)))
            for i in range(n):
                self.box((x + (i + 0.5) * w / n, 0.3, dado / 2), (w / n - 0.1, 0.75, dado), wood, ch=0, jitter=0.09)
            self.box((c, 0.2, dado + 0.15), (w, 1.25, 0.4), frame, ch=0)
        low = max(dado, skirt or 0) or (3.4 if kind in "PL" else 0.0)
        if kind in "WR" or kind == "S":
            panel(x, x + w, 0, h)
        if kind == "W":
            self.box((c, 0.25, (low + h) / 2 + 0.3), (w, 0.7, 0.45), frame, ch=0)
        elif kind in "PL":
            panel(x, x + w, 0, low)
            panel(x, x + w, top, h)
            self.box((c, 0.5, (low + top) / 2), (w - 0.9, 0.14, top - low), "paper", ch=0, glow=True, jitter=0)
            self.box((c, 0.3, top + 0.05), (w, 0.95, 0.45), frame, ch=0)
            if kind == "P":
                n, m = max(2, round(w / (2.3 if fine else 3.0))), max(2, round((top - low) / (2.6 if fine else 3.2)))
                for i in range(1, n):
                    self.box((x + i * w / n, 0.5, (low + top) / 2), (0.34 if n % 2 == 0 and i == n // 2 else 0.17, 0.46, top - low), frame, ch=0)
                for j in range(1, m):
                    self.box((c, 0.5, low + j * (top - low) / m), (w - 0.8, 0.36, 0.17), frame, ch=0)
            else:
                n = max(4, round(w / 1.25))
                for i in range(1, n):
                    self.box((x + i * w / n, 0.12, (low + top) / 2), (0.3, 0.4, top - low), wood, ch=0, jitter=0.05)
                for t in (0.3, 0.7):
                    self.box((c, 0.3, low + t * (top - low)), (w, 0.3, 0.3), frame, ch=0)
        elif kind == "R":
            r = min(w, h - low) * 0.32
            z = (low + h) / 2 + 0.2
            self.round_window((c, 0.5, z), r, frame)
        elif kind == "S":
            ww, hh = min(4.4, w * 0.42), min(5.6, (h - low) * 0.5)
            z = (low + h) / 2 + 0.4
            self.box((c, 0.05, z), (ww + 1.5, 0.7, hh + 1.5), wall, ch=0.2, tone=0.06)
            self.box((c, 0.0, z), (ww, 0.75, hh), "paper", ch=0, glow=True, jitter=0)
            for i in range(1, 5):
                self.box((c - ww / 2 + i * ww / 5, -0.4, z), (0.28, 0.24, hh), "ink", ch=0)
            for s in (-1, 1):  # shutters standing open
                self.box((c + s * (ww / 2 + 1.15), -0.75, z), (0.65, 1.9, hh + 0.5), wall, rot=(0, 0, -s * 28), ch=0.12)
                self.box((c + s * (ww / 2 + 0.78), -0.75, z), (0.16, 1.3, hh - 0.5), "ink", rot=(0, 0, -s * 28), ch=0)
            self.box((c, -0.55, z + hh / 2 + 1.05), (ww + 3.4, 2.0, 0.4), "slate_tile", rot=(14, 0, 0), ch=0.1)

    def round_window(self, c, r, frame="wood_dark", depth=1.1):
        self.lathe([(r, -depth / 2), (r, depth / 2)], 20, "paper", c=c, rot=(90, 0, 0), glow=True, jitter=0)
        self.lathe([(r - 0.1, -depth / 2 - 0.25), (r + 0.5, -depth / 2 - 0.3), (r + 0.62, 0), (r + 0.5, depth / 2 + 0.3),
                    (r - 0.1, depth / 2 + 0.25), (r - 0.1, -depth / 2 - 0.25)], 20, frame, c=c, rot=(90, 0, 0), hl=[1, 2])
        for q in (-0.45, 0.0, 0.45):
            half = math.sqrt(1 - q * q) * r
            self.box((c[0] + q * r, c[1], c[2]), (0.2, depth + 0.3, 2 * half), frame, ch=0)
            self.box((c[0], c[1], c[2] + q * r), (2 * half, depth + 0.24, 0.2), frame, ch=0)

    def rect(self, x0, y0, x1, y1, z, h, front=None, right=None, back=None, left=None, **kw):
        """Walls round a rectangle. Leave a side out where another wing closes it."""
        for bays, a, b in ((front, (x0, y0), (x1, y0)), (right, (x1, y0), (x1, y1)), (back, (x1, y1), (x0, y1)),
                           (left, (x0, y1), (x0, y0))):
            if bays:
                self.facade(a, b, z, h, bays, **kw)

    def slab(self, x0, y0, x1, y1, z, t, col, collide=True, **kw):
        """A flat floor or ceiling whose top is at z."""
        c, s = ((x0 + x1) / 2, (y0 + y1) / 2, z - t / 2), (x1 - x0, y1 - y0, t)
        self.box(c, s, col, **kw)
        if collide:
            self.solid_box(c, s)

    def plinth(self, x0, y0, x1, y1, h, size=6.5):
        """Coursed stone base with a cap edge."""
        self.box(((x0 + x1) / 2, (y0 + y1) / 2, h / 2), (x1 - x0 - 0.8, y1 - y0 - 0.8, h - 0.04), "stone_dark", ch=0)
        self.solid_box(((x0 + x1) / 2, (y0 + y1) / 2, h / 2), (x1 - x0, y1 - y0, h))
        for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
            a, b = Vector(a), Vector(b)
            L = (b - a).length
            L -= 1.25  # the next side covers the shared corner, so tops never overlap
            n = max(2, round(L / size))
            self.push((a.x, a.y, 0), (0, 0, math.degrees(math.atan2((b - a).y, (b - a).x))))
            for i in range(n):
                self.box(((i + 0.5) * L / n, 0.6, h / 2), (L / n - 0.06, 1.3 + self.rng.uniform(-0.1, 0.1), h), "stone", ch=0.14, jitter=0.1)
            self.pop()

    def stairs(self, x, y, w, h, n=3, run=1.5):
        """Front steps rising toward +Y from y - n*run, with a smooth hidden ramp."""
        for i in range(n):
            q = h * (i + 1) / n
            d = run * (n - i)
            self.box((x, y - d / 2, q / 2), (w - 0.12 * i, d, q), "stone", ch=0.12)
        d = run * (n + 0.4)
        self.solid([(x + s * w / 2, *p) for s in (-1, 1) for p in ((y - d, 0), (y + 0.2, h), (y + 0.2, 0))])

    def irimoya(self, z, ax, ay, bx, by, h1, h2, lift, col, rib=3.0, rr=0.46, orn=2.0, wall="plaster", soffit="wood_dark", rafters=5.0, th=0.6,
                rafter=(0.4, 0.45), beef=1.0):
        """Hip-and-gable roof: a skirt up to bx x by, then a gable on top. Returns the ridge height."""
        self.roof(z, ax, ay, bx, h1, lift, col=col, th=th, rib=rib, rr=rr, nt=2, ns=8, ornament=orn, ridge=False, ty=by, rafters=rafters,
                  soffit=soffit, collide=True, rafter=rafter)
        g = z + h1
        self.roof(g - 0.1, bx + 1.6, by + 0.5, bx + 1.6, h2, lift * 0.25, col=col, th=0.5, rib=rib, rr=rr, ns=6, gable=True, ornament=orn,
                  soffit=soffit, collide=True)
        for s in (-1, 1):
            self.gable_wall(s * (bx - 0.6), g - 0.6, by + 0.2, g - 0.1, by + 0.5, h2, 0.5, wall, beef)
        return g + h2

    def plate(self, hx, hy, z0, z, ax, ay, tx, ty, h, th=0.5, sides="NSEW", col="plaster"):
        """Close the gap between wall tops (at z0, on a hx x hy rectangle) and a roof with these numbers."""
        def under(x, y):
            t = (ay - abs(y)) / (ay - ty)
            if tx < ax:
                t = min(t, (ax - abs(x)) / (ax - tx))
            t = max(0.0, min(1.0, t))
            return max(z0 + 0.05, z + h * (0.55 * t + 0.45 * t * t) - th + 0.25)
        for side in sides:
            n, L = 16, hx if side in "NS" else hy
            sg, verts = 1 if side in "NE" else -1, []
            for i in range(n + 1):
                q = -L + 0.1 + (2 * L - 0.2) * i / n
                for inset in (0.12, 0.88):
                    p = (q, sg * (hy - inset)) if side in "NS" else (sg * (hx - inset), q)
                    verts += [(*p, z0 - 0.4), (*p, under(*p))]
            faces = [[0, 1, 3, 2], [4 * n + i for i in (0, 1, 3, 2)]]
            for i in range(n):
                a, b = 4 * i, 4 * i + 4
                faces += [[a + u, a + v, b + v, b + u] for u, v in ((0, 1), (1, 3), (3, 2), (2, 0))]
            self.add(verts, faces, col, jitter=0, ao=0.5)

    def gable_wall(self, x, z0, hw, z, ay, h, th=0.5, wall="plaster", beef=1.0):
        """Closed wall under a gable end, cut to the roof given by z, ay, h and th, with a king post and two braces."""
        def under(y):
            t = 1 - abs(y) / ay
            return z + h * (0.55 * t + 0.45 * t * t) - th + 0.25
        while under(hw) < z0 + 0.05:
            hw -= 0.1
        n, t = 16, 0.45
        line = [(-hw, z0), (hw, z0)] + [(hw - 2 * hw * i / n, under(hw - 2 * hw * i / n)) for i in range(n + 1)]
        m = len(line)
        self.add([(x + s * t, y, q) for s in (-1, 1) for y, q in line],
                 [list(range(m))[::-1], [m + i for i in range(m)]] + [[i, (i + 1) % m, m + (i + 1) % m, m + i] for i in range(m)], wall,
                 jitter=0, ao=0.5)
        rise = under(0) - 0.25 - z0
        tie = next(hw - 0.1 * i for i in range(400) if under(hw - 0.1 * i) > z0 + rise * 0.2 + 0.6)
        for s in (-1, 1):
            self.box((x + s * 0.5, 0, z0 + rise * 0.42), (0.42 + 0.3 * (beef - 1), 0.8 * beef, rise * 0.84), "wood_dark", ch=0)
            self.box((x + s * 0.5, 0, z0 + rise * 0.2), (0.35 + 0.3 * (beef - 1), tie * 2, 0.7 * beef), "wood_dark", ch=0)
            for q in (-1, 1):
                self.beam((x + s * 0.5, q * tie * 0.8, z0 + rise * 0.22), (x + s * 0.5, q * 0.2, z0 + rise * 0.62), 0.28 + 0.3 * (beef - 1), 0.5 * beef, "wood_dark", ch=0)

    def railing(self, a, b, z, h=3.0, col="red", collide=True, first=0):
        a, b = Vector((*a, z)), Vector((*b, z))
        n = max(1, round((b - a).length / 6))
        for i in range(first, n + 1):  # first=1 when the corner post is already there
            p = a.lerp(b, i / n)
            self.box((p.x, p.y, z + h / 2 + 0.15), (0.5, 0.5, h + 0.3), col, ch=0)
        up = Vector((0, 0, 1))
        for q, w in ((h, 0.45), (h * 0.55, 0.28)):
            self.beam(a + up * q, b + up * q, w, w, col, ch=0, ext=0.3)
        if collide:
            d = (b - a).normalized() * 0.2
            sd = Vector((-d.y, d.x, 0))
            self.solid([p + sd * s + up * q for p in (a, b) for s in (-1, 1) for q in (0, h)])

    def hanging_lantern(self, x, y, z_top, drop, r=1.1, h=2.6, col="paper"):
        z = z_top - drop - h / 2
        self.tube([(x, y, z_top), (x, y, z + h / 2 - 0.1)], 0.08, "ink", n=4)
        prof = [(r * 0.55, -h / 2)] + [(r * (0.62 + 0.38 * math.sin(math.pi * i / 6)), -h / 2 + h * i / 6) for i in range(1, 6)] + [(r * 0.55, h / 2)]
        self.lathe(prof, 10, col, c=(x, y, z), glow=True, jitter=0)
        for q in (-h / 2, h / 2):
            self.lathe([(r * 0.62, -0.12), (r * 0.72, 0), (r * 0.62, 0.12)], 10, "ink", c=(x, y, z + q), hl=[1])

    def noren(self, x, y, w, z, drop, col="navy", panels=4, band="bone"):
        """Short split curtain. Keep z - drop at 12 studs or more above the floor."""
        self.tube([(x - w / 2 - 0.4, y, z), (x + w / 2 + 0.4, y, z)], 0.16, "wood_light", n=6)
        pw = w / panels
        for i in range(panels):
            x0 = x - w / 2 + i * pw
            self.sheet(lambda u, v, x0=x0: (x0 + 0.06 + (pw - 0.12) * u, y - 0.12 * math.sin(u * math.pi * 2) * v, z + 0.1 - drop * v), 4, 2, 0.1, col,
                       group="Details")
            self.sheet(lambda u, v, x0=x0: (x0 + 0.06 + (pw - 0.12) * u, y - 0.12 * math.sin(u * math.pi * 2) * (0.72 + 0.1 * v),
                                            z + 0.1 - drop * (0.72 + 0.12 * v)), 4, 1, 0.18, band, group="Details")

    def banner(self, x, y, z, w, h, col, band="gold", arm=0.0):
        if arm:  # brackets back to the wall
            for s in (-1, 1):
                self.box((x + s * w * 0.4, y + arm / 2, z + 0.05), (0.34, arm + 0.1, 0.34), "wood_dark", ch=0)
        self.box((x, y, z), (w + 0.8, 0.3, 0.3), "wood_dark", ch=0)
        self.sheet(lambda u, v: (x - w / 2 + w * u, y - 0.18 * math.sin(v * 5) * v - 0.05, z - h * v), 3, 7, 0.12, col, group="Details")
        e = 0.04 if arm else 0
        self.sheet(lambda u, v: (x - w / 2 - e + (w + 2 * e) * u, y - 0.18 * math.sin((0.88 + 0.06 * v) * 5) * 0.9 - 0.05, z - h * (0.88 + 0.06 * v)), 3, 1, 0.22, band,
                   group="Details")

    def emblem(self, c, r):
        """NLO's own village emblem (three parchment peaks under a crimson sun), facing -Y."""
        x, y, z = c
        self.lathe([(r * 1.12, -0.25), (r * 1.16, 0.1), (r * 1.05, 0.3)], 28, "gold", c=c, rot=(90, 0, 0), hl=[1])
        self.lathe([(r * 1.02, 0), (r * 1.02, 0.34)], 28, "bone", c=c, rot=(90, 0, 0), jitter=0, group="Details")
        self.lathe([(r * 0.93, 0), (r * 0.93, 0.42)], 28, "ink", c=c, rot=(90, 0, 0), jitter=0, group="Details")
        self.lathe([(r * 0.27, 0), (r * 0.27, 0.54)], 18, "red", c=(x, y, z + r * 0.42), rot=(90, 0, 0), jitter=0, group="Details")
        for px, pw, ph, d in ((-0.42, 0.42, 0.62, 0.5), (0.42, 0.42, 0.62, 0.5), (0.0, 0.52, 0.86, 0.58)):
            b = z - r * 0.52
            tri = [(x + r * (px - pw * 0.72), b), (x + r * (px + pw * 0.72), b), (x + r * px, b + r * ph)]
            self.add([(p, y - q * 1.0, v) for q in (0.0, d) for p, v in tri], [[0, 1, 2], [3, 4, 5], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]], "bone",
                     jitter=0, group="Details")
