"""Chapter 5: places of work and the roads of texts, 750-1450 (points and routes only, no states)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 81, 19, 52, width=15.0).land().lakes().rivers(["Nile", "Tigris", "Euphrates", "Indus", "Amu Darya"])
    m.scalebar(1000, "sw")
    m.save(__file__, "texts")
