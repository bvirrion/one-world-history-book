"""Map of chapter 22: the Japanese empire in 1930 and what was added by 1935 (Cliopatria). Railway lines are schematic routes in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(115, 147, 21, 53, width=9.6).land().lakes().rivers(["Yellow River", "Yangtze"])
    m.polity("Empire of Japan", 1935, "mapE").polity("Empire of Japan", 1930, "mapB")
    m.scalebar(500)
    m.save(__file__, "japan1935")
