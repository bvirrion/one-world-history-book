"""Map of chapter 17 of Book 1: Greece and the places of the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(19, 29.2, 35, 41.2, width=13).land().lakes()
    m.scalebar(100)
    m.save(__file__, "greece")
