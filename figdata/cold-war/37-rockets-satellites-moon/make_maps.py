"""Launch sites named in the chapter: land only, places are set in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-140, 166, -12, 66, width=15.0)
    m.land()
    m.save(__file__, "sites")
