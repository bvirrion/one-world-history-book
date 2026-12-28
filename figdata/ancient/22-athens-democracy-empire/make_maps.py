"""Map of chapter 22: Athens, its allies and the Peloponnesian League in 431 BC, with the route of 415 BC."""
from atlas import Map

if __name__ == "__main__":
    m = Map(14.6, 30.2, 34.8, 41.8, width=15.4).land().lakes()
    m.polity("Peloponnesian League", -431, "mapA")
    m.scalebar(200)
    m.save(__file__, "war431")
