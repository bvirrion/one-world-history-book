"""Chapter 3 of Book 6: Saint-Domingue in 1800 (Cliopatria files the French colony by itself from 1792)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-75, -68, 17.3, 20.4, width=13)
    m.land().lakes()
    m.polity("Saint-Domingue", 1800, "mapA")
    m.polity("Spanish Empire", 1800, "mapE")
    m.scalebar(100)
    m.save(__file__, "saint-domingue-1800")
