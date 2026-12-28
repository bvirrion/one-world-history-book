"""Germany in 1936, at the end of 1938 and in 1939, and Italy in 1939 (Cliopatria)."""
import atlas
from atlas import Map

_polity = atlas.polity


def without_crumbs(name, year):
    """Cliopatria's Germany of these years has specks of a few kilometres all over Europe (raster remains): left out."""
    keep = []
    for poly in _polity(name, year):
        xs, ys = [p[0] for p in poly[0]], [p[1] for p in poly[0]]
        if (max(xs) - min(xs)) * (max(ys) - min(ys)) > 0.12:
            keep.append(poly)
    return keep


atlas.polity = without_crumbs


def expansion():
    m = Map(4, 26, 39, 56, width=9.0).land().lakes()
    m.polity("Nazi Germany", 1939, "mapA", opacity=0.28)
    m.polity("Nazi Germany", 1938, "mapA", opacity=0.30)
    m.polity("Nazi Germany", 1936, "mapA", opacity=0.45)
    m.polity("Kingdom of Italy", 1938, "mapB", opacity=0.55)
    m.rivers(["Rhine", "Danube", "Vistula", "Elbe", "Po"])
    m.scalebar(200, corner="ne")
    m.save(__file__, "expansion3639")


if __name__ == "__main__":
    expansion()
