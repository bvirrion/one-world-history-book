"""World map: where writing first appears, with rounded dates (after Woods 2010)."""
from atlas import Map

if __name__ == "__main__":
    Map(-118, 140, -4, 58, width=15.5).land().rivers().save(__file__, "world")
