"""Northern Europe about 1650: the grain ships from the Baltic."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-7, 31, 47, 61, width=13.5).land().lakes().rivers(["Rhine", "Vistula", "Elbe", "Seine"])
    m.polity("Dutch Republic", 1650, "mapA").polity("Polish-Lithuanian Commonwealth", 1650, "mapC")
    m.scalebar(300, "sw")
    m.save(__file__, "baltic1650")
