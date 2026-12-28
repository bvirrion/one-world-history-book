"""Maps of the partition of India: the two dominions (borders of 1950, former Kashmir and Hyderabad hatched) and the Punjab.

Kashmir and Hyderabad are hatched from Cliopatria's outlines of the princely states in 1947. The Punjab rivers are schematic
lines through the towns and headworks on their banks."""
from atlas import Map, polity


def outline(name, year):
    """The largest ring of a state, as points for Map.area()."""
    return max((ring for poly in polity(name, year) for ring in poly), key=len)[:-1]


RIVERS = {
    "Sutlej": [(76.43, 31.41), (76.53, 30.97), (75.8, 31.02), (74.55, 31.0), (73.87, 30.38), (71.75, 29.47), (71.03, 29.35)],
    "Beas": [(75.95, 32.0), (75.45, 31.5), (74.96, 31.15)],
    "Ravi": [(75.6, 32.38), (75.05, 32.05), (74.3, 31.62), (73.86, 31.22), (72.6, 30.7), (71.85, 30.6)],
    "Chenab": [(74.75, 32.8), (74.1, 32.5), (73.0, 31.75), (71.85, 30.6), (71.35, 30.15), (71.03, 29.35)],
    "Jhelum": [(73.64, 33.15), (73.73, 32.93), (72.4, 32.3), (72.15, 31.2)],
}

if __name__ == "__main__":
    m = Map(60, 98, 5, 38, width=13.5).land().lakes().rivers(["Indus", "Ganges"])
    m.polity("Republic of India", 1950, "mapA", 0.4).polity("Islamic Republic of Pakistan", 1950, "mapC", 0.55)
    m.area(outline("Kashmir and Jammu", 1947), "mapD").area(outline("Hyderabad State", 1947), "mapB")
    m.scalebar(500).save(__file__, "dominions")

    p = Map(70, 79, 28.4, 34.6, width=13.5).land()
    p.polity("Republic of India", 1950, "mapA", 0.4).polity("Islamic Republic of Pakistan", 1950, "mapC", 0.55)
    for pts in RIVERS.values():
        p.line(pts, "mapRiver!80!black, line width=0.8pt")
    p.line([(70.9, 31.83), (70.75, 30.5), (70.6, 29.0), (70.4, 28.4)], "mapRiver!80!black, line width=1pt")
    p.area(outline("Kashmir and Jammu", 1947), "mapD")
    p.scalebar(100).save(__file__, "punjab")
