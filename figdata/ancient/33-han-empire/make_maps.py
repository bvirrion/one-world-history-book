"""Chapter 33: Han and Xiongnu in 120 BC; the border of the Han empire in AD 2 as a dashed line."""
from atlas import Map

if __name__ == "__main__":
    m = Map(72, 130, 16, 52, width=15).land()
    m.polity("Han Dynasty", -120, "mapA").polity("Xiongnu", -120, "mapB")
    m.polity("Han Dynasty", 2, "mapH", 0.0, True)
    m.lakes().rivers(["Yellow River", "Yangtze"]).scalebar(500, "sw").save(__file__, "empire")
