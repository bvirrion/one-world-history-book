"""Chapter 4: lands and routes of trade in about 900."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-12, 78, 10, 47, width=15.0).land().lakes().rivers(["Nile", "Tigris", "Euphrates", "Indus", "Amu Darya"])
    m.polity("Abbasid Caliphate", 900, "mapA", opacity=0.35)
    m.polity("Samanid Empire", 900, "mapB", opacity=0.35)
    m.polity("Tulunids", 900, "mapE", opacity=0.4)
    m.polity("Emirate of Córdoba", 900, "mapD", opacity=0.35)
    m.scalebar(1000, "sw")
    m.save(__file__, "trade900")
