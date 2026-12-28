"""The first long submarine cables, 1866-1872; the routes are drawn in the chapter."""
from atlas import Map

if __name__ == "__main__":
    Map(-102, 162, -22, 62, width=15).land().scalebar(2000, "sw").save(__file__, "cables")
