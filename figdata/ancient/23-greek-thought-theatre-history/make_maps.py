"""Map of chapter 23: birthplaces of Greek thinkers and writers."""
from atlas import Map

if __name__ == "__main__":
    m = Map(12, 35, 34, 42.6, width=15.4).land().lakes()
    m.scalebar(200)
    m.save(__file__, "origins")
