"""Chapter 38: Asia about AD 150 with the great roads (borders of Cliopatria); the sea between Egypt and India (no borders)."""
from atlas import Map


def roads():
    m = Map(8, 128, -8, 52, width=15.5).land().lakes()
    m.polity("Roman Empire", 150, "mapA", 0.4).polity("Parthian Empire", 150, "mapB", 0.4)
    m.polity("Kushan Empire", 150, "mapC", 0.4).polity("Han Dynasty", 150, "mapD", 0.4)
    return m.rivers(["Yellow River", "Indus", "Ganges", "Euphrates", "Nile", "Amu Darya"]).scalebar(1000, "sw")


def sea():
    m = Map(28, 92, -3, 33, width=14).land()
    return m.rivers(["Nile", "Indus", "Ganges"]).scalebar(500, "sw")


if __name__ == "__main__":
    roads().save(__file__, "roads")
    sea().save(__file__, "sea")
