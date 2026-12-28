"""Laboratories of the chapter: land only, places are set in the chapter."""
from atlas import Map

if __name__ == "__main__":
    Map(-140, 45, 22, 62, width=14.5).land().lakes().save(__file__, "labs")
