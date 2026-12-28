"""Europe in 1942: lands ruled by Germany and lands of its allies (Cliopatria), for the map of deportations and flight."""
import atlas
from atlas import Map

_polity = atlas.polity


def without_crumbs(name, year):
    """Cliopatria's states of these years have specks of a few kilometres far from their lands (raster remains): left out."""
    keep = []
    for poly in _polity(name, year):
        xs, ys = [p[0] for p in poly[0]], [p[1] for p in poly[0]]
        if (max(xs) - min(xs)) * (max(ys) - min(ys)) > 0.3:
            keep.append(poly)
    return keep


atlas.polity = without_crumbs

if __name__ == "__main__":
    m = Map(-5, 36, 38.5, 61.5, width=12.4).land().lakes()
    m.polity("Nazi Germany", 1942, "mapB", opacity=0.45)
    for ally in ("Kingdom of Italy", "Kingdom of Hungary", "Kingdom of Romania", "Kingdom of Bulgaria", "Independent State of Croatia"):
        m.polity(ally, 1942, "mapB", opacity=0.18)
    m.scalebar(500, corner="nw")
    m.save(__file__, "europe1942")
