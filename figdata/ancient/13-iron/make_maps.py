"""Chapter 13: the early iron sites named in the text (points; no states)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-20, 120, -6, 48, width=15.5).land().lakes().rivers(["Nile", "Niger", "Ganges", "Yellow River", "Euphrates", "Tigris"])
    m.scalebar(1000)
    m.save(__file__, "early_iron")
