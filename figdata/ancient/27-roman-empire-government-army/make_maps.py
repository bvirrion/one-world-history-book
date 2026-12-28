"""Map of chapter 27: the Roman Empire in AD 14, with what it held at its widest in AD 117."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 50, 22.5, 57.5, width=15.4).land().lakes()
    m.polity("Roman Empire", 117, "mapC")
    m.polity("Roman Empire", 14, "mapA")
    m.rivers(["Rhine", "Danube", "Euphrates", "Tigris", "Nile"])
    m.scalebar(500)
    m.save(__file__, "empire")
