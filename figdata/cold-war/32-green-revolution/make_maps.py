"""India and Pakistan in 1968, with the main region of the new wheat (own area, after the sources of the chapter)."""
from atlas import Map, polity


def outline(name, year):
    return max((ring for poly in polity(name, year) for ring in poly), key=len)[:-1]


WHEAT = [(71.2, 29.9), (72.2, 32.2), (74.3, 32.5), (76.3, 31.3), (77.9, 29.9), (78.6, 28.0), (77.3, 27.4), (75.0, 29.2), (73.0, 29.3)]

if __name__ == "__main__":
    m = Map(60, 98, 5, 38, width=10.5).land().rivers(["Indus", "Ganges", "Brahmaputra"])
    m.polity("Republic of India", 1968, "mapA", 0.4).polity("Islamic Republic of Pakistan", 1968, "mapC", 0.55)
    m.area(outline("Kashmir and Jammu", 1947), "mapD").area(WHEAT, "mapB")
    m.scalebar(500).save(__file__, "southasia1968")
