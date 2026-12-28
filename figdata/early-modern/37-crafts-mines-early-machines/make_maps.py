"""Mines, workshops and early engines of the chapter: coasts and rivers only, no borders."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 23, 45, 62, width=13)
    m.land().lakes().rivers(["Rhine", "Danube", "Elbe"])
    m.scalebar(400, "nw")
    m.save(__file__, "europe")
