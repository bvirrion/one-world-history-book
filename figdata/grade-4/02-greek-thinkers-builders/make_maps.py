"""Map of chapter 18 of Book 1: where the thinkers and builders of the chapter lived."""
from atlas import Map

if __name__ == "__main__":
    m = Map(13, 35, 22.6, 42, width=11.2).land().lakes().rivers(["Nile"])
    m.scalebar(300)
    m.save(__file__, "thinkers")
