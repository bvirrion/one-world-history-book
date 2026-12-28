"""Europe from the Channel to the Vistula: the journeys of books and letters are drawn in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-7, 24, 41, 57.5, width=13.6).land().lakes().rivers(["Rhine", "Danube", "Vistula", "Loire", "Po"])
    m.scalebar(300, "sw")
    m.save(__file__, "journeys")
