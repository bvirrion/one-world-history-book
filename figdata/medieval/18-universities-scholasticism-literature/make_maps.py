"""Europe from Portugal to Poland: base map for the universities (places are drawn in the chapter)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-10.0, 24.0, 36.6, 57.6, width=12.8).land().lakes()
    m.scalebar(500)
    m.save(__file__, "universities")
