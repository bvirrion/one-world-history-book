"""Chapter 43 of Book 1: land for the map of the journey of cholera, 1817-1835; the lines are drawn in the chapter."""
from atlas import Map

if __name__ == "__main__":
    Map(-100, 138, -8, 64, width=13).land().scalebar(2000, "sw").save(__file__, "cholera")
