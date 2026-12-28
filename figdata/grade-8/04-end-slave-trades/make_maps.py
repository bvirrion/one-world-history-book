"""Chapter 44 of Book 1: land for the map of the years in which slavery ended by law; the years are placed in the chapter."""
from atlas import Map

if __name__ == "__main__":
    Map(-112, 118, -36, 60, width=16.2).land().save(__file__, "ends")
