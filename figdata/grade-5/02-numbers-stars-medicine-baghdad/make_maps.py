"""Map of chapter 24 of Book 1: the way of Ptolemy's great book and the way of the nine signs (points and routes only)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-14, 86, 14, 50, width=15.0).land().lakes().rivers(["Nile", "Tigris", "Euphrates", "Indus", "Ganges"])
    m.scalebar(1000, "sw")
    m.save(__file__, "roads")
