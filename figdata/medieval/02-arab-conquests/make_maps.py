"""Chapter 2: the caliphate in 634, 650 and about 740 (three drawings laid one over the other)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-12, 78, 10, 47, width=15.0).land().lakes().rivers(["Nile", "Tigris", "Euphrates", "Indus", "Amu Darya"])
    m.polity("Umayyad Caliphate", 740, "mapC", opacity=0.35)
    m.polity("Rashidun Caliphate", 650, "mapE", opacity=0.6)
    m.polity("Rashidun Caliphate", 633, "mapA", opacity=0.75)
    m.scalebar(1000, "sw")
    m.save(__file__, "conquests")
