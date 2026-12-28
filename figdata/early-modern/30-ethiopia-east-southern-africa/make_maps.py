"""Maps of chapter 30: the Horn of Africa in 1540, and southern and eastern Africa in the eighteenth century."""
from math import cos, pi, sin

from atlas import Map


def box(cx, cy, rx, ry):
    return [(cx + rx * cos(k * pi / 8), cy + ry * sin(k * pi / 8)) for k in range(16)]


m = Map(31, 50, 3, 19, width=11.5).land().lakes().rivers(["Nile"])
m.polity("Ethiopian Empire", 1540, "mapA")
m.polity("Adal Sultanate", 1540, "mapB")
m.polity("Funj Sultanate", 1540, "mapC")
m.scalebar(300)
m.save(__file__, "horn-1540")

m = Map(12, 52, -36, 3, width=11.3).land().lakes().rivers(["Zambezi", "Nile"])
m.polity("Dutch Cape Colony", 1770, "mapA")
m.polity("Dutch Cape Colony", 1700, "mapB")
m.area(box(31.0, -16.6, 1.9, 0.9), "mapC")
m.area(box(29.3, -19.6, 2.4, 1.5), "mapD")
m.area(box(28.2, -32.2, 1.3, 0.9), "mapE")
m.scalebar(500, corner="se")
m.save(__file__, "south-1770")
