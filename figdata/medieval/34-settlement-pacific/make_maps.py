"""Map of chapter 34: the Pacific, places only; no borders. Longitudes run past 180 (east + 360)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(130, 292, -48, 30, width=15.0).land()
    m.scalebar(2000, "se")
    m.save(__file__, "pacific")
