"""Map of chapter 4: Chilean nitrate and the nitrogen works (coast only)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-116, 32, -58, 60, width=10.4).land()
    m.scalebar(2000)
    m.save(__file__, "nitrate")
