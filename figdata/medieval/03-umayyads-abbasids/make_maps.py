"""Chapter 3: the caliphate's lands in about 900, with the western limit of the Abbasid lands in 780 in the text."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-12, 78, 10, 47, width=15.0).land().lakes().rivers(["Nile", "Tigris", "Euphrates", "Indus", "Amu Darya"])
    m.polity("Abbasid Caliphate", 780, "mapH", opacity=0.22)
    m.polity("Abbasid Caliphate", 900, "mapA", opacity=0.6)
    m.polity("Samanid Empire", 900, "mapB", opacity=0.55)
    m.polity("Tulunids", 900, "mapE", opacity=0.7)
    m.polity("Aghlabid Dynasty", 900, "mapC", opacity=0.6)
    m.polity("Emirate of Córdoba", 900, "mapD", opacity=0.55)
    m.polity("Idrisids", 900, "mapF", opacity=0.6)
    m.polity("Rustamid Dynasty", 900, "mapG", opacity=0.55)
    m.polity("Qarmatians", 900, "mapG", opacity=0.55)
    m.scalebar(1000, "sw")
    m.save(__file__, "states900")
