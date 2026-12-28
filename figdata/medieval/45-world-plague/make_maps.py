"""Two maps of the chapter on the world after the plague: Asia about 1405, France and England in 1429. Names are drawn in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(20, 124, 12, 57, width=11.8).land().lakes().rivers(["Volga", "Indus", "Ganges", "Yellow River", "Yangtze", "Amu Darya", "Syr Darya", "Tigris", "Euphrates"])
    m.polity("Timurid Empire", 1405, "mapA")
    m.polity("Ming Dynasty", 1405, "mapB")
    m.polity("Ottoman Empire", 1405, "mapC")
    m.polity("Mamluk Sultanate", 1405, "mapD")
    m.polity("Golden Horde", 1405, "mapE")
    m.scalebar(1000)
    m.save(__file__, "asia1405")

    m = Map(-6.5, 9.5, 42.3, 52.6, width=9.6).land().rivers(["Seine", "Loire", "Rhone", "Rhine"])
    m.polity("Kingdom of England", 1429, "mapA")
    m.polity("Kingdom of France", 1429, "mapB")
    m.polity("Duchy of Burgundy", 1429, "mapC")
    m.polity("Duchy of Brittany", 1428, "mapD")
    m.scalebar(200)
    m.save(__file__, "france1429")
