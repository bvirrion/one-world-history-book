"""The lands of the Spanish and Portuguese crowns about 1575, before the union of 1580."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-118, 142, -46, 50, width=15.2).land().lakes()
    m.polity("Spanish Empire", 1575, "mapA")
    m.polity("Portuguese Empire", 1575, "mapB")
    m.save(__file__, "empires")
