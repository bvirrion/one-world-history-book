"""Chapter 25 of Book 6: the Ottoman Empire in 1830, 1880 and 1914 on one map; the roads of Muslim refugees 1860-1914.

Cliopatria draws Egypt (with Sudan) and Tripolitania apart from the Ottoman polygon: Tripolitania is added as Ottoman in 1880, Egypt in 1880 is
dashed, a province by law only. The arrows join regions and
ports named in the sources (Musasasmaz 1998, Popek 2016, Macar 2012); they are directions, not routes."""
from atlas import Map

BOX = (11, 51, 20.5, 47.8)
ROADS = (17, 48, 33, 48.5)
ARROW = "omThm, line width=1.1pt, -{Stealth[length=2mm]}"

if __name__ == "__main__":
    m = Map(*BOX, width=11).land().lakes()
    m.polity("Ottoman Empire", 1830, "mapC", opacity=0.45)
    m.polity("Ottoman Empire", 1880, "mapB", opacity=0.55)
    m.polity("Ottoman Tripolitania", 1880, "mapB", opacity=0.55)
    m.polity("Khedivate of Egypt", 1880, "mapA", opacity=0.35, dashed=True)
    m.polity("Ottoman Empire", 1914, "mapD", opacity=0.8)
    m.scalebar(500, "sw")
    m.save(__file__, "empire")
    m = Map(*ROADS, width=13).land().lakes()
    m.polity("Ottoman Empire", 1914, "mapD", opacity=0.5)
    m.line([(38.5, 44.0), (38.6, 42.8), (39.4, 41.2)], ARROW)
    m.line([(37.6, 44.6), (36.9, 43.2), (36.4, 41.5)], ARROW)
    m.line([(37.0, 44.9), (33.0, 44.0), (28.8, 43.4)], ARROW)
    m.line([(25.6, 42.6), (27.4, 41.8), (28.7, 41.2)], ARROW)
    m.line([(19.6, 43.9), (20.8, 43.0), (21.6, 42.2)], ARROW)
    m.line([(22.9, 40.4), (24.4, 39.5), (26.8, 38.5)], ARROW)
    m.scalebar(200, "se")
    m.save(__file__, "roads")
