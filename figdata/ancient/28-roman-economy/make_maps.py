"""Map of chapter 28: the Roman Empire about AD 150, as a base for the places and sea routes of trade."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 41, 24, 56.5, width=15.4).land().lakes()
    m.polity("Roman Empire", 150, "mapA")
    m.rivers(["Rhine", "Danube", "Rhone", "Nile"])
    m.scalebar(500)
    m.save(__file__, "economy")
