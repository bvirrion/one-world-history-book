"""Maps of chapter 34: the seven famines of the war (land and coasts only), and Bengal in 1942-43 with the strip hit by the cyclone."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-5, 135, -16, 64, width=12.4).land().lakes()
    m.scalebar(2000)
    m.save(__file__, "cases")
    b = Map(85.5, 93.5, 20.5, 27, width=9.6).land().lakes().rivers(["Ganges", "Brahmaputra"])
    b.scalebar(100)
    b.save(__file__, "bengal")
