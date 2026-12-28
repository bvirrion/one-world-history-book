"""Map of chapter 29: the Roman Empire in AD 117, as a base for the works named in the text."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 41, 24, 56.5, width=15.4).land().lakes()
    m.polity("Roman Empire", 117, "mapA")
    m.rivers(["Rhine", "Danube", "Rhone", "Nile"])
    m.scalebar(500)
    m.save(__file__, "works")
