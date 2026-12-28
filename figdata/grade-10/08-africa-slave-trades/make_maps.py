"""Base map of the slave trades, 1500-1800 (coast only; the routes are drawn in the chapter)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-88, 118, -36, 57, width=14.8).land().lakes()
    m.scalebar(3000, "sw")
    m.save(__file__, "trades")
