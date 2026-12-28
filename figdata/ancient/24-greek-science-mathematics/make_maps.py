"""Where Greek science was done, 450 BC to AD 200."""
from atlas import Map

if __name__ == "__main__":
    m = Map(10, 40, 23, 42.5, width=15.4).land().lakes()
    m.scalebar(300)
    m.save(__file__, "places")
