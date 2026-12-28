"""East Asia in 1640, and the Qing empire in 1683 and 1760 with the outline of the Dzungar Khanate in 1720."""
from atlas import Map

if __name__ == "__main__":
    m = Map(73, 140, 18, 54, width=14).land().lakes().rivers(["Yangtze"]).rivers(["Yellow River"], cut=3)
    m.polity("Ming Dynasty", 1640, "mapA").polity("Later Jin Dynasty", 1640, "mapB").polity("Joseon", 1640, "mapC")
    m.polity("Dzungar Khanate", 1640, "mapD").polity("Khalkha Mongols", 1640, "mapE")
    m.scalebar(1000)
    m.save(__file__, "east1640")

    m = Map(68, 140, 18, 54, width=14).land().lakes().rivers(["Yangtze"]).rivers(["Yellow River"], cut=3)
    m.polity("Qing Dynasty", 1760, "mapB", opacity=0.35).polity("Qing Dynasty", 1683, "mapA", opacity=0.55)
    m.polity("Tibet", 1760, "mapC").polity("Joseon", 1760, "mapD")
    m.polity("Dzungar Khanate", 1720, "omDef", opacity=0.0, dashed=True)
    m.scalebar(1000)
    m.save(__file__, "qing1760")
