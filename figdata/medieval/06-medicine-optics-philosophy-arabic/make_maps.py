"""Chapter 6: hospitals and places of work of physicians and philosophers, 800-1300 (points and routes only, no states)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-12, 75, 24, 51, width=15.0).land().lakes().rivers(["Nile", "Tigris", "Euphrates", "Amu Darya"])
    m.scalebar(1000, "sw")
    m.save(__file__, "medicine")
