"""Europe at the end of 1942; East Asia and the Pacific in 1942 (Cliopatria)."""
import atlas
from atlas import Map

_polity = atlas.polity


def without_crumbs(name, year):
    """Cliopatria's states of these years have specks of a few kilometres far from their lands (raster remains): left out."""
    keep = []
    for poly in _polity(name, year):
        xs, ys = [p[0] for p in poly[0]], [p[1] for p in poly[0]]
        if name == "Empire of Japan" or (max(xs) - min(xs)) * (max(ys) - min(ys)) > 0.3:
            keep.append(poly)
    return keep


atlas.polity = without_crumbs


def europe():
    m = Map(-11, 52, 30, 66, width=11.6).land().lakes()
    m.polity("Nazi Germany", 1942, "mapB", opacity=0.6)
    for ally in ("Kingdom of Italy", "Kingdom of Hungary", "Kingdom of Romania", "Kingdom of Bulgaria", "Republic of Finland",
                 "Independent State of Croatia"):
        m.polity(ally, 1942, "mapB", opacity=0.25)
    m.polity("Union of Soviet Socialist Republics", 1942, "mapE", opacity=0.6)
    m.scalebar(500, corner="ne")
    m.save(__file__, "europe1942")


def pacific():
    m = Map(92, 206, -14, 54, width=12.2).land()
    m.polity("Empire of Japan", 1942, "mapB", opacity=0.6)
    m.polity("Republic of China", 1942, "mapE", opacity=0.6)
    m.scalebar(1000, corner="ne")
    m.save(__file__, "pacific1942")


if __name__ == "__main__":
    europe()
    pacific()
