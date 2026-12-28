"""Chapter 23 of Book 6: the Russian Empire in 1801 and the land it held in 1914.

Cliopatria draws the protected states of Khiva and Bukhara inside the empire after 1876; Circassia is hatched by hand from its coast and
the Kuban, since the dataset has no polygon for it."""
from atlas import Map

BOX = (19, 150, 35, 74)
CIRCASSIA = [(37.4, 45.0), (39.5, 45.1), (41.2, 44.9), (41.6, 44.0), (41.0, 43.5), (40.0, 43.35), (39.3, 43.75), (38.5, 44.35), (37.4, 44.75)]
SIBERIAN = [(61.4, 55.2), (73.4, 55.0), (82.9, 55.0), (92.9, 56.0), (104.3, 52.3), (107.6, 51.8), (113.5, 52.0), (117.7, 52.2)]

if __name__ == "__main__":
    m = Map(*BOX, width=14).land().lakes()
    m.polity("Russian Empire", 1914, "mapE")
    m.polity("Russian Empire", 1801, "mapB", opacity=1)
    m.area(CIRCASSIA, "mapA")
    m.line(SIBERIAN, "omThm, thick")
    m.scalebar(1000, "se")
    m.save(__file__, "empire")
