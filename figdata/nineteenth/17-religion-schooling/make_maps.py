"""Chapter 17 of Book 6: the world, for the places of religious and school history named in the chapter."""
from atlas import Map

if __name__ == "__main__":
    Map(-125, 150, -36, 66, width=15).land().lakes().save(__file__, "places")
