"""Maps of chapter 37 of Book 6: Australia and New Zealand, and the Pacific; coastlines only, places and dates are set in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(111, 180, -48, -9, width=12.6).land()
    m.scalebar(1000)
    m.save(__file__, "austral")
    n = Map(138, 212, -30, 26, width=10.8).land()
    n.scalebar(2000)
    n.save(__file__, "pacific")
