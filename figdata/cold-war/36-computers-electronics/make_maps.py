"""The sites of the ARPANET, September 1971: land only, places are set in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-140, -62, 24.5, 50, width=14.5)
    m.land()
    m.lakes()
    m.scalebar(500)
    m.save(__file__, "arpanet")
