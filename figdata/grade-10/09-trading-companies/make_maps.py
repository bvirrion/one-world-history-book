"""Coasts of Asia from Arabia to Japan; the companies' places are marked in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(66, 135, -12, 36, width=14.8).land().lakes().rivers(["Ganges", "Brahmaputra"])
    m.scalebar(1000, "sw")
    m.save(__file__, "asia")
