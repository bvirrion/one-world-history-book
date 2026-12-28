"""South Asia after 1971: India, Pakistan, Bangladesh (the former East Pakistan), Sri Lanka.

Kashmir is hatched from Cliopatria's outline of the princely state in 1947; the two areas disputed with China are not drawn."""
from atlas import Map, polity


def outline(name, year):
    return max((ring for poly in polity(name, year) for ring in poly), key=len)[:-1]


if __name__ == "__main__":
    m = Map(60, 98, 5, 38, width=13.5).land().lakes().rivers(["Indus", "Ganges", "Brahmaputra"])
    m.polity("Republic of India", 1975, "mapA", 0.4).polity("Islamic Republic of Pakistan", 1975, "mapC", 0.55)
    m.polity("Sri Lanka", 1972, "mapE", 0.5)
    m.polity("People's Republic of Bangladesh", 1975, "mapB", 0.55).area(outline("Kashmir and Jammu", 1947), "mapD")
    m.scalebar(500).save(__file__, "south_asia")
