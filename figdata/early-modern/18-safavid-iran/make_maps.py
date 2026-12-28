"""Safavid Iran and its neighbours in 1629."""
from atlas import Map

if __name__ == "__main__":
    m = Map(38, 72, 23, 45, width=14).land().lakes().rivers(["Tigris", "Euphrates", "Amu Darya", "Indus"])
    m.polity("Safavid Dynasty", 1629, "mapA").polity("Ottoman Empire", 1629, "mapB")
    m.polity("Mughal Empire", 1629, "mapC").polity("Khanate of Bukhara", 1629, "mapD")
    m.scalebar(500)
    m.save(__file__, "safavid1629")
