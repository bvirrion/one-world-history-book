"""World map of chapter 32 of Book 1, from the eastern Atlantic round to the Americas; the routes of silver are drawn in the chapter, after Book 5, chapter 8."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-20, 340, -46, 64, width=15.0).land()
    m.save(__file__, "silver")
