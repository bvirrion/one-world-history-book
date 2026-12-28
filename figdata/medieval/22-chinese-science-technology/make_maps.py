"""Map of chapter 22: places of the chapter on the states of 1100 (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(92, 128, 20.5, 44, width=11).land().lakes().rivers(["Yellow River", "Yangtze"])
    m.polity("Northern Song", 1100, "mapA").polity("Liao Dynasty", 1100, "mapC").polity("Western Xia", 1100, "mapD")
    m.scalebar(500)
    m.save(__file__, "places1100")
