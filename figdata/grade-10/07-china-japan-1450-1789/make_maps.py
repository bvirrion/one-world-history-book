"""The Qing empire, Korea and Japan in 1760, with the outline of Ming China in 1600."""
from atlas import Map

if __name__ == "__main__":
    m = Map(68, 147, 17, 54, width=14.8).land().lakes()
    m.polity("Qing Dynasty", 1760, "mapB", opacity=0.45)
    m.polity("Tibet", 1760, "mapC").polity("Joseon", 1760, "mapD").polity("Tokugawa Shogunate", 1700, "mapA")
    m.polity("Ming Dynasty", 1600, "omDef", opacity=0.0, dashed=True)
    m.rivers(["Yangtze"])
    m.scalebar(1000, "sw")
    m.save(__file__, "eastasia1760")
