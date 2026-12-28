"""Map of chapter 31 of Book 1: the Aztec and Inca empires when the Spaniards came; the routes are drawn in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-107, -58, -16, 26.5, width=9.6).land()
    m.polity("Aztec Triple Alliance", 1519, "mapA")
    m.polity("Inca Empire", 1532, "mapB")
    m.lakes()
    m.scalebar(1000, "sw")
    m.save(__file__, "conquest")
