"""Map of chapter 5: the autumn wave of 1918 (coast only)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-180, 180, -50, 70, width=15.0).land()
    m.scalebar(3000)
    m.save(__file__, "wave")
