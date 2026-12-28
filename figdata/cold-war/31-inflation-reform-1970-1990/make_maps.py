"""Britain: towns of the coalfields named in the chapter's table (no borders)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-8.5, 2.5, 50.4, 56.8, width=6.0).land()
    m.scalebar(200, corner="ne")
    m.save(__file__, "coalfields")
