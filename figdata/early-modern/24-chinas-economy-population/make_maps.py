"""China proper about 1760 with the pre-1855 course of the Yellow River, for the flows of goods."""
from atlas import Map

if __name__ == "__main__":
    m = Map(97, 126, 19, 43, width=12.5).land().lakes().rivers(["Yangtze"]).rivers(["Yellow River"], cut=3)
    m.polity("Qing Dynasty", 1760, "mapA", opacity=0.22)
    m.scalebar(500)
    m.save(__file__, "china1760")
