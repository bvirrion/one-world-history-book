"""Chapter 20 of Book 2: the world from New York eastwards to New York, base of Nellie Bly's journey of 1889-90."""
from atlas import Map

if __name__ == "__main__":
    Map(-78, 282, -14, 64, width=15).land().save(__file__, "world")
