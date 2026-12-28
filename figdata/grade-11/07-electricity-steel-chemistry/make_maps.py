"""Chapter 21 of Book 2: the Rhine and its neighbours in 1907: ore, coal, dyes, engines."""
from atlas import Map

if __name__ == "__main__":
    m = Map(2.0, 12.0, 47.3, 52.1, width=11.5).land()
    m.polity("German Empire", 1907, "mapB").polity("French Third Republic", 1907, "mapA").polity("Swiss Confederation", 1907, "mapD")
    m.polity("Kingdom of Belgium", 1907, "mapE").polity("Netherlands", 1907, "mapC").polity("Luxembourg", 1907, "mapF")
    m.scalebar(100, "se").save(__file__, "rhine")
