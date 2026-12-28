import re

import atlas
import pytest


def test_simplify_keeps_ring_closed():
    ring = [(0, 0), (1, 0.001), (2, 0), (2, 2), (0, 2), (0, 0)]
    s = atlas.simplify(ring, 0.01)
    assert s[0] == s[-1] and (1, 0.001) not in s and len(s) == 5


def test_clip():
    sq = [(0, 0), (4, 0), (4, 4), (0, 4), (0, 0)]
    c = atlas.clip_ring(sq, 1, 3, 1, 3)
    xs, ys = [p[0] for p in c], [p[1] for p in c]
    assert (min(xs), max(xs), min(ys), max(ys)) == (1, 3, 1, 3)
    assert atlas.clip_ring(sq, 5, 6, 5, 6) == []


def test_known_places_in_known_states():
    def inside(polys, x, y):
        hit = False
        for poly in polys:
            for r in poly:
                for (x1, y1), (x2, y2) in zip(r, r[1:] + r[:1]):
                    if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                        hit = not hit
        return hit
    rome = atlas.polity("Roman Empire", 117)
    assert inside(rome, 12.6, 42.2) and inside(rome, 31.0, 30.0) and not inside(rome, 13.4, 52.5)
    raj = atlas.polity("British Raj", 1900)
    assert inside(raj, 79, 21)


def test_unknown_name_names_neighbours():
    with pytest.raises(ValueError, match="near names"):
        atlas.polity("Roman Empires", 117)


def test_pacific_shift():
    m = atlas.Map(100, 290, -50, 50).land()
    xs = [float(x) for x in re.findall(r"\((-?[\d.]+),", m.items[0][1])]
    assert max(xs) > 230 and min(xs) >= 99


def test_schematic_rivers_run_inside_known_states():
    m = atlas.Map(30, 60, 25, 42).rivers(["Tigris", "Euphrates"])
    assert len(m.items) == 2
    with pytest.raises(ValueError, match="no river"):
        m.rivers(["Tigre"])
    for nm, pts in atlas.COURSES.items():
        assert len(pts) >= 3 and all(-180 < x < 180 and -60 < y < 72 for x, y in pts), nm
        assert max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:])) < 11, nm


def holds(polys, x, y):
    c = False
    for ring in (r for poly in polys for r in poly):
        for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                c = not c
    return c


def test_soviet_union_never_holds_czechoslovakia_or_afghanistan():
    for year in (1953, 1968, 1969, 1975, 1980, 1985, 1989, 1991):
        su = atlas.polity(atlas.SOVIET, year)
        assert holds(su, 37.6, 55.7) and holds(su, 25.3, 54.7), year
        for lon, lat in ((14.4, 50.1), (18.7, 49.2), (69.2, 34.5), (62.2, 34.3)):
            assert not holds(su, lon, lat), (year, lon, lat)
