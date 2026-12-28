#!/usr/bin/env python3
"""Base maps for the history books: coast, rivers, lakes and the states of a year, as TikZ paths in degrees.

In figdata/<folder>/NN-<slug>/make_maps.py:

    from atlas import Map
    m = Map(-12, 50, 24, 56, width=15)          # west, east, south, north in degrees; width in cm
    m.land(); m.lakes(); m.rivers(["Danube", "Nile", "Tigris"])   # names: rivers.py; no list = all
    m.polity("Roman Empire", 117, "mapA")       # the borders Cliopatria gives for that year
    m.polity("Parthian Empire", 117, "mapB")
    m.area([(10, 50), (20, 52), (15, 47)], "mapC")   # an area of your own (a people, a trade zone): always hatched
    m.scalebar(500)                             # km, at the map's middle latitude
    m.save(__file__, "empire117")               # -> out/empire117.tex

In the chapter: \\begin{ommap}{Caption, approximate borders}{Source line} \\input{.../out/empire117.tex}
\\place{12.5}{41.9}{right}{Rome} ... \\end{ommap}. NAMES ARE NEVER WRITTEN HERE: they belong to the chapter.

Finding states:
    python3 figdata/lib/atlas.py find ottoman           names, years and areas that match
    python3 figdata/lib/atlas.py at 1200 [w e s n]      every state of a year (inside a box)

A map across the Pacific uses an east beyond 180 (Map(100, 290, -50, 50)); places there are written with lon + 360.
Colours: mapA ... mapH (styles/onehistory.sty). Width 15 is a full-width map; keep height under about 10 cm.

Cliopatria is one version of borders that are often uncertain: compare each map with a second source before printing,
say "approximate borders" in the caption, and never correct a border here: use area(), or leave the state out.
Sources: Natural Earth (coast, rivers, lakes), Cliopatria (Seshat, CC BY 4.0).
"""
import csv
import json
import math
import sqlite3
import sys
import zlib
from functools import lru_cache
from pathlib import Path

from rivers import ALIAS, COURSES

ROOT = Path(__file__).resolve().parent.parent.parent
DERIVED = ROOT / "data" / "derived"


def simplify(pts, tol):
    """Douglas-Peucker on a list of (x, y); keeps the ends. Iterative (long coastlines)."""
    if len(pts) < 5 or tol <= 0:
        return [tuple(p) for p in pts]
    n = len(pts)
    keep = [False] * n
    keep[0] = keep[-1] = True
    closed = tuple(pts[0]) == tuple(pts[-1])
    stack = []
    if closed:       # split a ring at its farthest point, or its base line has no length
        k = max(range(n), key=lambda i: (pts[i][0] - pts[0][0]) ** 2 + (pts[i][1] - pts[0][1]) ** 2)
        keep[k] = True
        stack = [(0, k), (k, n - 1)]
    else:
        stack = [(0, n - 1)]
    t2 = tol * tol
    while stack:
        a, b = stack.pop()
        if b - a < 2:
            continue
        ax, ay = pts[a][0], pts[a][1]
        dx, dy = pts[b][0] - ax, pts[b][1] - ay
        L = dx * dx + dy * dy
        best, bi = -1.0, -1
        for i in range(a + 1, b):
            px, py = pts[i][0] - ax, pts[i][1] - ay
            if L == 0:
                d = px * px + py * py
            else:
                u = max(0.0, min(1.0, (px * dx + py * dy) / L))
                d = (px - u * dx) ** 2 + (py - u * dy) ** 2
            if d > best:
                best, bi = d, i
        if best > t2:
            keep[bi] = True
            stack += [(a, bi), (bi, b)]
    return [tuple(p) for p, k in zip(pts, keep) if k]


def clip_ring(ring, w, e, s, n):
    """Sutherland-Hodgman against a box; [] when nothing is left."""
    def cut(pts, inside, meet):
        out = []
        for i, p in enumerate(pts):
            q = pts[i - 1]
            if inside(p):
                if not inside(q):
                    out.append(meet(q, p))
                out.append(p)
            elif inside(q):
                out.append(meet(q, p))
        return out

    def vx(x):
        return lambda q, p: (x, q[1] + (p[1] - q[1]) * (x - q[0]) / (p[0] - q[0]))

    def hy(y):
        return lambda q, p: (q[0] + (p[0] - q[0]) * (y - q[1]) / (p[1] - q[1]), y)
    pts = list(ring[:-1]) if tuple(ring[0]) == tuple(ring[-1]) else list(ring)
    for inside, meet in ((lambda p: p[0] >= w, vx(w)), (lambda p: p[0] <= e, vx(e)),
                         (lambda p: p[1] >= s, hy(s)), (lambda p: p[1] <= n, hy(n))):
        if not pts:
            return []
        pts = cut(pts, inside, meet)
    return pts


@lru_cache(None)
def _rings(name, cols=("ring",)):
    out, last = [], None
    with open(DERIVED / (name + ".csv"), encoding="utf8") as f:
        for r in csv.DictReader(f):
            key = (r["ring"], r.get("name"))
            if key != last:
                out.append((r.get("name"), []))
                last = key
            out[-1][1].append((float(r["lon"]), float(r["lat"])))
    return out


def _db():
    p = DERIVED / "cliopatria.sqlite"
    if not p.exists():
        sys.exit("missing %s (main session: tools/derive_maps.py)" % p)
    return sqlite3.connect("file:%s?mode=ro" % p, uri=True)


# For 1969-1991 Cliopatria gives the Soviet Union the land of Czechoslovakia, and from 1979 a part of Afghanistan. Its real
# borders did not move between 1953 and 1991, so the outline of 1968 is drawn for those years. Czechoslovakia itself has no
# outline after 1968: draw polity("Czechoslovakia", 1968). Lithuania, which declared its independence in March 1990 and was
# recognised in September 1991, stays inside: say so in the caption of a map of 1990 or 1991.
SOVIET = "Union of Soviet Socialist Republics"


def polity(name, year):
    """The polygons of a state in a year (exact name; BC negative); an error lists the near names."""
    db = _db()
    if name == SOVIET and 1968 < year < 1992:
        year = 1968
    rows = db.execute("select geom from polity where name=? and y0<=? and y1>=?", (name, year, year)).fetchall()
    if not rows:
        near = db.execute("select distinct name, min(y0), max(y1) from polity where name like ? group by name limit 12",
                          ("%" + name.strip("()").split()[0] + "%",)).fetchall()
        raise ValueError("no %r in %d; near names: %s" % (name, year, near))
    polys = [poly for (g,) in rows for poly in json.loads(zlib.decompress(g))]
    return [q for q in polys if name not in CRUMBS or _spread(q) > 0.3]


# States drawn with specks of a few kilometres far from their lands (remains of a raster): those under 0.3 square degrees are left out.
CRUMBS = {"Nazi Germany"}


def _spread(poly):
    xs, ys = [p[0] for p in poly[0]], [p[1] for p in poly[0]]
    return (max(xs) - min(xs)) * (max(ys) - min(ys))


class Map:
    def __init__(self, west, east, south, north, width=15.0):
        if not (west < east and south < north and east - west <= 361):
            raise ValueError("bad box")
        self.box = (west, east, south, north)
        mid = math.radians((south + north) / 2)
        if east - west >= 300:
            mid = math.radians(35)          # a world map: compromise parallel
        self.sx = width / (east - west)
        self.sy = self.sx / math.cos(mid)
        self.mid = mid
        self.height = self.sy * (north - south)
        self.tol = 0.018 / self.sx          # 0.18 mm on paper
        self.dec = 2 if self.sx > 0.12 else 1
        self.items, self.sources, self.has_borders = [], ["Natural Earth"], False

    def _ringpaths(self, rings, minsize=0.05):
        w, e, s, n = self.box
        out = []
        for ring in rings:
            for shift in (-360, 0, 360):
                r = [(x + shift, y) for x, y in ring]
                xs, ys = [p[0] for p in r], [p[1] for p in r]
                if max(xs) < w or min(xs) > e or max(ys) < s or min(ys) > n:
                    continue
                if (max(xs) - min(xs)) * self.sx < minsize and (max(ys) - min(ys)) * self.sy < minsize:
                    continue
                pad = 0.5 / self.sx * 0.1
                c = clip_ring(r, w - pad, e + pad, s - pad, n + pad)
                if len(c) < 3:
                    continue
                c = simplify(c + [c[0]], self.tol)
                if len(c) >= 4:
                    out.append(" -- ".join(self._p(p) for p in c[:-1]) + " -- cycle")
        return out

    def _p(self, p):
        return "(%.*f,%.*f)" % (self.dec, p[0], self.dec, p[1])

    def land(self):
        src = "ne-land-110m" if (self.box[1] - self.box[0]) > 200 else "ne-land-50m"
        paths = self._ringpaths([r for _, r in _rings(src)])
        self.items.append(("land", "\\filldraw[fill=mapLand, draw=mapCoast, line width=0.25pt, even odd rule] %s;"
                           % "\n  ".join(paths)))
        return self

    def lakes(self):
        paths = self._ringpaths([r for _, r in _rings("grade-4-ne-lakes")], 0.12)
        if paths:
            self.items.append(("lakes", "\\filldraw[fill=mapSea, draw=mapCoast, line width=0.2pt] %s;" % "\n  ".join(paths)))
        return self

    def rivers(self, names=None, cut=0):
        """Natural Earth's rivers, plus the schematic courses of rivers.py; all of them, or those named. cut: leave out
        the last points of the schematic courses (the Yellow River's old mouth)."""
        w, e, s, n = self.box
        want = None if names is None else {ALIAS.get(x, x) for x in names}
        lines = _rings("grade-4-ne-rivers") + [(k, v[:len(v) - cut]) for k, v in COURSES.items()]
        have = {nm for nm, _ in lines}
        for nm in want or ():
            if nm not in have:
                raise ValueError("no river %r; there are: %s" % (nm, ", ".join(sorted(have | set(ALIAS)))))
        for nm, line in lines:
            if want is not None and nm not in want:
                continue
            for shift in (0, 360):
                r = [(x + shift, y) for x, y in line]
                if any(w <= x <= e and s <= y <= n for x, y in r):
                    self.items.append(("river", "\\draw[mapRiver, line width=0.5pt] %s;" %
                                       " -- ".join(self._p(p) for p in simplify(r, self.tol))))
        return self

    def polity(self, name, year, color, opacity=0.5, dashed=False):
        paths = [q for poly in polity(name, year) for q in self._ringpaths(poly)]
        if not paths:
            raise ValueError("%r in %d is outside the map" % (name, year))
        self.items.append(("polity", "\\filldraw[fill=%s, fill opacity=%.2f, draw=%s!80!black, line width=0.45pt%s, "
                           "even odd rule] %s;" % (color, opacity, color, ", densely dashed" if dashed else "",
                                                   "\n  ".join(paths))))
        self.has_borders = True
        if "Cliopatria" not in self.sources:
            self.sources.append("Cliopatria")
        return self

    def area(self, points, color):
        """An area drawn by the author from a cited description or map: hatched, no border line."""
        paths = self._ringpaths([list(points) + [points[0]]], 0)
        self.items.append(("area", "\\fill[pattern={Lines[angle=45, distance=3.2pt, line width=0.7pt]}, pattern color=%s] %s;"
                           % (color, "\n  ".join(paths))))
        self.has_borders = True
        return self

    def line(self, points, style="black!70, line width=0.6pt"):
        """A road, wall, front or frontier through lon, lat points."""
        self.items.append(("line", "\\draw[%s] %s;" % (style, " -- ".join(self._p(p) for p in points))))
        return self

    def scalebar(self, km, corner="sw"):
        w, e, s, n = self.box
        deg = km / (111.32 * math.cos(self.mid))
        x = w + 0.4 / self.sx if "w" in corner else e - 0.4 / self.sx - deg
        y = s + 0.35 / self.sy if "s" in corner else n - 0.6 / self.sy
        self.items.append(("scale", "\\draw[line width=1pt] (%.3f,%.3f) -- (%.3f,%.3f);\n"
                           "\\node[anchor=south, inner sep=1.5pt, font=\\scriptsize] at (%.3f,%.3f) {\\num{%d}~km};"
                           % (x, y, x + deg, y, x + deg / 2, y, km)))
        return self

    def tex(self):
        w, e, s, n = self.box
        order = {"land": 0, "area": 1, "polity": 1, "lakes": 2, "river": 3, "line": 4, "scale": 5}
        items = sorted(self.items, key=lambda i: order[i[0]])
        frame = "(%g,%g) rectangle (%g,%g)" % (w, s, e, n)
        body = "\n".join(t for k, t in items if k != "scale")
        scale = "\n".join(t for k, t in items if k == "scale")
        return ("%% atlas: %s%s\n"
                "\\pgfsetxvec{\\pgfpoint{%.5fcm}{0cm}}\\pgfsetyvec{\\pgfpoint{0cm}{%.5fcm}}%%\n"
                "\\fill[mapSea] %s;\n\\begin{scope}\n\\clip %s;\n%s\n\\end{scope}\n\\draw[black!50, line width=0.4pt] %s;\n%s\n"
                % (", ".join(self.sources), "; borders" if self.has_borders else "", self.sx, self.sy, frame, frame,
                   body, frame, scale))

    def save(self, script, name):
        if self.height > 13:
            raise ValueError("the map is %.1f cm high: make it narrower" % self.height)
        out = Path(script).resolve().parent / "out"
        out.mkdir(exist_ok=True)
        p = out / (name + ".tex")
        p.write_text(self.tex(), encoding="utf8")
        return p


def main(argv):
    if len(argv) >= 3 and argv[1] == "find":
        q = "select name, min(y0), max(y1), count(*), max(area) from polity where name like ? group by name order by 2"
        for r in _db().execute(q, ("%" + " ".join(argv[2:]) + "%",)):
            print("%-60s %6d to %5d  %3d maps, up to %11.0f km2" % r)
        return 0
    if len(argv) in (3, 7) and argv[1] == "at":
        y = int(argv[2])
        w, e, s, n = (float(x) for x in argv[3:7]) if len(argv) == 7 else (-180, 180, -90, 90)
        q = ("select name, type, y0, y1, area from polity where y0<=? and y1>=? and e>=? and w<=? and n>=? and s<=? "
             "order by area desc")
        for r in _db().execute(q, (y, y, w, e, s, n)):
            print("%-60s %-8s map of %6d to %5d  %11.0f km2" % r)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
