"""Maps of chapter 29: the Niger bend about 1580, and the coast from the Volta to Angola about 1750."""
from atlas import Map


def box(cx, cy, rx, ry):
    from math import cos, pi, sin
    return [(cx + rx * cos(k * pi / 8), cy + ry * sin(k * pi / 8)) for k in range(16)]


m = Map(-18, 18, 3, 24, width=14).land().lakes().rivers(["Niger"])
m.polity("Songhai Empire", 1580, "mapA")
m.polity("Mali Empire", 1580, "mapB")
m.polity("Bornu Empire", 1580, "mapC")
m.area(box(5.6, 6.6, 1.0, 0.9), "mapD")
m.scalebar(500)
m.save(__file__, "niger-1580")

m = Map(-5, 25, -13, 14, width=12.6).land().lakes().rivers(["Niger", "Congo"])
m.polity("Ashanti Empire", 1750, "mapA")
m.polity("Oyo Empire", 1750, "mapB")
m.area(box(2.1, 7.1, 0.45, 0.75), "mapD")
m.area(box(5.7, 6.5, 0.9, 0.8), "mapE")
m.area(box(14.6, -6.3, 1.7, 1.3), "mapF")
m.scalebar(500)
m.save(__file__, "guinea-1750")
