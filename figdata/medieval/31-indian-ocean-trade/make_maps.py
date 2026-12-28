"""Map of chapter 31: the Indian Ocean and its ports, no states."""
from atlas import Map

if __name__ == "__main__":
    m = Map(33, 124, -13, 40, width=13.2).land().lakes().rivers(["Nile", "Indus", "Ganges"])
    m.scalebar(1000)
    m.save(__file__, "ocean")
