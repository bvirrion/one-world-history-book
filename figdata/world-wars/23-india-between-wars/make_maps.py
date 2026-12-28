"""British India about 1935, with a line from the beginning to the end of the salt march.

The two largest princely states, Kashmir and Hyderabad, are hatched from Cliopatria's outlines of 1947. Ceylon was a colony apart: the set of
borders counts it with India, so its coast is drawn again without colour."""
from atlas import Map, _rings, polity


def outline(name, year):
    return max((poly[0] for poly in polity(name, year)), key=len)


if __name__ == "__main__":
    m = Map(59, 99, 5, 38, width=11.5).land().polity("British Raj", 1935, "mapA", 0.4)
    m.area(outline("Kashmir and Jammu", 1947), "mapB").area(outline("Hyderabad State", 1947), "mapB")
    ceylon = [r for _, r in _rings("ne-land-50m") if all(79 < x < 82.5 and 5.5 < y < 10.2 for x, y in r)]
    assert ceylon
    m.items.append(("polity", "\\filldraw[fill=white, draw=mapCoast, line width=0.4pt] %s;" % "\n  ".join(m._ringpaths(ceylon))))
    m.items.append(("polity", "\\filldraw[fill=mapLand, draw=mapCoast, line width=0.25pt] %s;" % "\n  ".join(m._ringpaths(ceylon))))
    m.line([(72.58, 23.06), (72.8, 20.89)], "omDef, line width=1.3pt")
    m.save(__file__, "india")
