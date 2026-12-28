"""World map for years of hunger and new crops; places are set in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-122, 150, -36, 70, width=14.6).land()
    m.save(__file__, "hunger")
