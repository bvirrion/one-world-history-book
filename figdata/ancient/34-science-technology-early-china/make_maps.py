"""Chapter 34: places of the chapter in the Han empire of AD 2; the two canals are sketched from the ends named by Sima Qian."""
from atlas import Map

if __name__ == "__main__":
    m = Map(97, 123, 24, 42, width=13.5).land().polity("Han Dynasty", 2, "mapA", 0.35)
    m.lakes().rivers(["Yellow River", "Yangtze"])
    m.line([(108.6, 34.65), (109.2, 34.75), (109.9, 34.95)], "omDef!80!black, line width=1.4pt")
    m.scalebar(500, "se").save(__file__, "places")
