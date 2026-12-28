"""The Ottoman, Safavid and Mughal empires in 1629, the year in which Abbas I died."""
from atlas import Map

if __name__ == "__main__":
    m = Map(8, 95, 10, 50, width=15.5).land().lakes().rivers(["Danube", "Nile", "Tigris", "Euphrates", "Indus", "Ganges"])
    m.polity("Ottoman Empire", 1629, "mapA").polity("Safavid Dynasty", 1629, "mapB").polity("Mughal Empire", 1629, "mapC")
    m.scalebar(1000)
    m.save(__file__, "three1629")
