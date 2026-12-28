"""The three empires in 1600."""
from atlas import Map

if __name__ == "__main__":
    m = Map(12, 93, 10, 50, width=14.8).land().lakes()
    for n, c in (("Ottoman Empire", "mapB"), ("Safavid Dynasty", "mapC"), ("Mughal Empire", "mapA")):
        m.polity(n, 1600, c)
    m.rivers(["Danube", "Nile", "Tigris", "Euphrates", "Indus", "Ganges"])
    m.scalebar(1000, "sw")
    m.save(__file__, "empires1600")
