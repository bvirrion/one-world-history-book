"""World map of chapter 34 of Book 1 (coast only); the directions of the slave trades are drawn in the chapter, after Book 5, chapters 31 and 33."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-100, 142, -37, 60, width=15.0).land()
    m.save(__file__, "trades")
