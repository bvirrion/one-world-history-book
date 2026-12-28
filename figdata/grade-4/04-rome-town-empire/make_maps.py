"""Map of chapter 20 of Book 1: how the land under Rome grew (264 BC, 44 BC, AD 117)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 46, 24, 57, width=15).land().lakes()
    m.polity("Roman Empire", 117, "omDef", 0.18)
    m.polity("Roman Republic", -44, "omMeth", 0.38)
    m.polity("Roman Republic", -264, "omThm", 0.45)
    m.scalebar(500)
    m.save(__file__, "growth")
