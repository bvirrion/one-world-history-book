"""Maps and tables of Book 9, chapter 15.

africa1502: true places and where the Cantino chart (1502) puts them, after an affine fit on nine points read by us in the picture
images/book5/emo-ships-maps-navigation-cantino.jpg (1600 x 752 pixels; one pixel is about 18 km).
raw1812:    three states of Cliopatria in 1812 exactly as the file gives them, errors included.
maine:      the disputed land between Maine, New Brunswick and Quebec, a sketch from the descriptions in Moore (1898).
outlines:   Greenland and Australia on Mercator's projection and at their true areas.
asked:      forty-five questions "who held this town in this year?" put to Cliopatria; the list was fixed before the answers were seen.
"""
import csv
import json
import math
import zlib
from pathlib import Path

import numpy as np
import pandas as pd
from atlas import Map, _db, _rings, simplify
from figout import write_table

HERE = Path(__file__).resolve().parent
KM = 111.2                       # one degree of latitude
R = 6371.0

# name, x, y in the picture, longitude, latitude today
POINTS = [("Gibraltar", 549.6, 230.0, -5.6, 36.0), ("CapeBon", 638.0, 209.0, 11.05, 37.1), ("CapeVerde", 490.0, 355.0, -17.5, 14.7),
          ("CapePalmas", 562.0, 424.0, -7.7, 4.4), ("CapeLopez", 692.0, 458.0, 8.7, -0.6), ("CongoMouth", 714.0, 486.0, 12.4, -6.0),
          ("GoodHope", 747.0, 657.0, 18.5, -34.35), ("Mozambique", 879.6, 541.0, 40.7, -15.0), ("Guardafui", 972.0, 387.0, 51.3, 11.8)]
TESTS = [("SouthIndia", 1113.0, 433.0, 77.5, 8.1), ("EastCuba", 155.0, 254.0, -74.1, 20.2)]


def fit(points):
    a = np.array([[x, y, 1.0] for _, x, y, _, _ in points])
    b = np.array([[lon, lat] for *_, lon, lat in points])
    return np.linalg.lstsq(a, b, rcond=None)[0]


def error(p, m):
    """longitude and latitude the chart gives, and the distance in km from the true place"""
    lon, lat = np.array([p[1], p[2], 1.0]) @ m
    dx = (lon - p[3]) * KM * math.cos(math.radians(p[4]))
    return lon, lat, math.hypot(dx, (lat - p[4]) * KM)


def cantino():
    m, rows = fit(POINTS), []
    for p in POINTS + TESTS:
        lon, lat, e = error(p, m)
        left = error(p, fit([q for q in POINTS if q is not p]))[2] if p in POINTS else e
        rows.append((p[0], p[1], p[2], p[3], p[4], round(lon, 1), round(lat, 1), round(e), round(left)))
    return pd.DataFrame(rows, columns=["name", "x", "y", "lon", "lat", "maplon", "maplat", "km", "kmleft"])


def ring_area(ring):
    s = 0.0
    for i in range(len(ring)):
        (x1, y1), (x2, y2) = ring[i - 1][:2], ring[i][:2]
        s += math.radians(x2 - x1) * (2 + math.sin(math.radians(y1)) + math.sin(math.radians(y2)))
    return abs(s) * R * R / 2


def merc(lat):
    return math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


def mercator_area(ring):
    """area of the ring drawn on Mercator's projection, at the scale of the equator, in km2"""
    pts = [(math.radians(x) * R, merc(y) * R) for x, y in ring]
    return abs(sum(pts[i - 1][0] * pts[i][1] - pts[i][0] * pts[i - 1][1] for i in range(len(pts)))) / 2


def island(lon, lat):
    """the ring of ne-land-50m round a point"""
    for _, ring in _rings("ne-land-50m"):
        xs, ys = [p[0] for p in ring], [p[1] for p in ring]
        if min(xs) < lon < max(xs) and min(ys) < lat < max(ys) and inside(ring, lon, lat) and max(xs) - min(xs) < 90:
            return ring
    raise ValueError("no island at %s %s" % (lon, lat))


def outline(ring, how, cx, cy, per_cm):
    """a TikZ path in cm, centred on cx, cy"""
    mid = (min(p[0] for p in ring) + max(p[0] for p in ring)) / 2
    if how == "mercator":
        q = [(math.radians(x - mid) * R, merc(y) * R) for x, y in ring]
    else:                         # sinusoidal: equal areas
        q = [(math.radians(x - mid) * R * math.cos(math.radians(y)), math.radians(y) * R) for x, y in ring]
    ox, oy = (min(p[0] for p in q) + max(p[0] for p in q)) / 2, (min(p[1] for p in q) + max(p[1] for p in q)) / 2
    q = simplify([((x - ox) / per_cm + cx, (y - oy) / per_cm + cy) for x, y in q], 0.012)
    return " -- ".join("(%.3f,%.3f)" % p for p in q[:-1]) + " -- cycle"


def inside(ring, x, y):
    c = False
    for i in range(len(ring)):
        (x1, y1), (x2, y2) = ring[i - 1][:2], ring[i][:2]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def who(lon, lat, year):
    q = ("select name, geom, y0, y1 from polity where type='POLITY' and name not like '(%' and y0<=? and y1>=? and w<=? and e>=? and s<=? "
         "and n>=? order by name")
    return [(n, y0, y1) for n, g, y0, y1 in _db().execute(q, (year, year, lon, lon, lat, lat))
            if any(sum(inside(r, lon, lat) for r in poly) % 2 for poly in json.loads(zlib.decompress(g)))]


def asked():
    rows = []
    with open(HERE / "src" / "towns.csv", encoding="utf8") as f:
        for r in csv.DictReader(f):
            got = who(float(r["lon"]), float(r["lat"]), int(r["year"]))
            rows.append((r["town"], int(r["year"]), r["expected"], "; ".join(n for n, _, _ in got) or "none", r["verdict"]))
    return pd.DataFrame(rows, columns=["town", "year", "expected", "answer", "verdict"])


def arrow(m, p, lon, lat):
    m.line([(p[3], p[4]), (lon, lat)], "omThm, line width=1pt, -{Stealth[length=4pt]}")


if __name__ == "__main__":
    t = cantino()
    write_table(t, __file__, "cantino")
    m = Map(-24, 84, -38, 42, width=9.2)
    m.land()
    mat = fit(POINTS)
    for p in POINTS + TESTS[:1]:
        lon, lat, _ = error(p, mat)
        arrow(m, p, lon, lat)
    m.save(__file__, "africa1502")

    m = Map(-6, 42, 36, 60, width=12.5)
    m.land()
    m.polity("First French Empire", 1812, "mapA")
    m.polity("Kingdom of Naples (Napoleonic)", 1812, "mapB")
    m.polity("Confederation of the Rhine", 1812, "mapC")
    m.scalebar(500)
    m.save(__file__, "raw1812")

    m = Map(-71.6, -65.2, 44.9, 48.9, width=9.6)
    m.land()
    north = [(-67.78, 45.94), (-67.79, 48.01)]
    watershed = [(-67.79, 48.01), (-68.3, 47.95), (-69.0, 47.75), (-69.5, 47.4), (-69.9, 47.0), (-70.2, 46.6), (-70.3, 46.15), (-70.25, 45.95)]
    common = [(-70.25, 45.95), (-70.45, 45.7), (-70.85, 45.3), (-71.3, 45.3), (-71.5, 45.01)]
    stjohn = [(-69.05, 47.18), (-68.6, 47.25), (-68.3, 47.36), (-67.95, 47.2), (-67.79, 47.06)]
    m.line([(-70.0, 46.7), (-69.5, 47.0)] + stjohn + [(-67.7, 46.8), (-67.55, 46.15), (-66.9, 45.85), (-66.1, 45.3)], "mapRiver, line width=0.9pt")
    m.line(north + watershed[1:], "omThm, line width=1.1pt, densely dashed")
    m.line([(-67.79, 46.52), (-68.6, 46.4), (-69.4, 46.2), (-70.25, 45.95)], "omDef, line width=1.1pt, densely dashed")
    m.line([(-67.79, 47.06)] + stjohn[-2::-1] + [(-69.22, 47.46), (-69.99, 46.7), (-70.06, 46.42), (-70.25, 45.95)], "black, line width=1.2pt")
    m.line(common, "black, line width=1.2pt")
    m.line([(-67.78, 45.94), (-67.79, 47.06)], "black, line width=1.2pt")
    m.line([(-67.78, 45.94), (-67.45, 45.6), (-67.3, 45.15)], "black, line width=1.2pt")
    m.scalebar(100, "se")
    m.save(__file__, "maine")

    g, a = island(-40, 72), island(134, -25)
    out = ["%% Natural Earth coasts; left Mercator, right equal areas (sinusoidal); 1 cm = 1800 km at the equator"]
    for how, dx in (("mercator", 0.0), ("equal", 8.0)):
        out.append("\\filldraw[fill=mapD!60, draw=mapD!80!black, line width=0.4pt] %s;" % outline(g, how, dx, 0, 1800))
        out.append("\\filldraw[fill=mapB!60, draw=mapB!80!black, line width=0.4pt] %s;" % outline(a, how, dx + (3.6 if how == "mercator" else 3.0), 0, 1800))
    (HERE / "out" / "outlines.tex").write_text("\n".join(out) + "\n", encoding="utf8")
    write_table(pd.DataFrame([(n, round(ring_area(r) / 1e6, 2), round(mercator_area(r) / 1e6, 2)) for n, r in (("Greenland", g), ("Australia", a))],
                             columns=["island", "area", "mercator"]), __file__, "areas")
    write_table(asked(), __file__, "asked")
    print(t.to_string()); print("root mean square", (t.km[:9] ** 2).mean() ** 0.5, (t.kmleft[:9] ** 2).mean() ** 0.5)
    print(asked().to_string()); print((HERE / "out" / "areas.csv").read_text())
