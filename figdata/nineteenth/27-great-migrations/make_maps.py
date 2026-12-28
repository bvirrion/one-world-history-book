"""Map of chapter 27: the land and seas of the great migrations; the routes are drawn in the chapter."""
from atlas import Map

if __name__ == "__main__":
    Map(-128, 180, -45, 62, width=15.5).land().save(__file__, "world")
