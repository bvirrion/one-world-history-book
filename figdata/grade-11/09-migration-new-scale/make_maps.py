"""Chapter 23 of Book 2: the world of the three great streams and of the lands taken by settlers."""
from atlas import Map

if __name__ == "__main__":
    Map(-130, 182, -48, 66, width=15).land().save(__file__, "streams")
