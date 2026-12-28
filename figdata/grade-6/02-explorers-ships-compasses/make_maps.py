"""World map of chapter 30 of Book 1; the four routes are drawn in the chapter, after those of Book 5, chapters 2 and 3."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-128, 178, -57, 58, width=15).land()
    m.save(__file__, "world")
