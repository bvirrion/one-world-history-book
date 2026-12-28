"""Map of chapter 26 of Book 1: East Asia in 1100 (Cliopatria), with the canals of 605-610 drawn schematically."""
from atlas import Map

if __name__ == "__main__":
    m = Map(84, 134, 17, 49, width=13.5).land().lakes().rivers(["Yellow River", "Yangtze"])
    m.polity("Northern Song", 1100, "mapA").polity("Liao Dynasty", 1100, "mapC").polity("Western Xia", 1100, "mapD")
    m.line([(112.45, 34.65), (113.4, 34.9), (114.35, 34.8), (116.4, 33.7), (118.5, 33.0), (119.4, 32.4)], "omDef, line width=1.3pt")
    m.line([(119.45, 32.2), (120.6, 31.3), (120.2, 30.25)], "omDef, line width=1.3pt")
    m.line([(113.6, 35.0), (114.9, 36.0), (116.3, 37.4), (116.9, 38.9), (116.4, 39.9)], "omDef, line width=1.3pt")
    m.scalebar(1000, "sw")
    m.save(__file__, "song")
