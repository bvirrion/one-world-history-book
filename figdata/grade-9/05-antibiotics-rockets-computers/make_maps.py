"""Chapter 52 of Book 1: launch sites, land only; the places are set in the chapter."""
from atlas import Map

if __name__ == "__main__":
    Map(-140, 166, -12, 66, width=12.6).land().save(__file__, "sites")
