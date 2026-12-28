"""Places named in the chapter; coasts and rivers only, no border and no area is claimed for a confession."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 26, 40, 61.5, width=14.0).land().lakes().rivers(["Rhine", "Danube", "Elbe"])
    m.scalebar(500, "nw")
    m.save(__file__, "places")
