"""Northern India: rivers of the hymns and cities of the Ganges, points and names only."""
from atlas import Map

if __name__ == "__main__":
    g = Map(65, 92, 20, 37, width=13.6).land().lakes().rivers()
    g.scalebar(500).save(__file__, "north")
