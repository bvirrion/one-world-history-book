"""The Dutch Republic in 1648 (Cliopatria) with three lakes of North Holland drained in 1612-1635 (our rough outlines)."""
from atlas import Map

LAKES = {
    "Beemster": [(4.85, 52.56), (4.87, 52.59), (4.93, 52.60), (4.98, 52.57), (4.98, 52.52), (4.93, 52.50), (4.87, 52.51)],
    "Purmer": [(4.98, 52.51), (5.02, 52.51), (5.05, 52.47), (5.01, 52.45), (4.97, 52.47)],
    "Schermer": [(4.77, 52.60), (4.80, 52.63), (4.84, 52.61), (4.84, 52.56), (4.80, 52.55), (4.77, 52.57)],
}

if __name__ == "__main__":
    m = Map(2.4, 8.0, 50.6, 53.7, width=10.2).land().lakes().rivers(["Rhine"])
    m.polity("Dutch Republic", 1648, "mapA")
    m.polity("Kingdom of Spain", 1648, "mapD")
    for ring in LAKES.values():
        m.area(ring, "mapC")
    m.scalebar(50, "se")
    m.save(__file__, "republic1648")
