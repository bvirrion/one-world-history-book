"""Chapter 24 of Book 2: central and south-eastern Europe in 1880, new states and the empires between them."""
from atlas import Map

if __name__ == "__main__":
    m = Map(3, 35.5, 36.2, 57.8, width=11).land().lakes()
    m.polity("Kingdom of Italy", 1880, "mapA")
    m.polity("German Empire", 1880, "mapB")
    m.polity("Austria-Hungary", 1880, "mapE")
    m.polity("Russian Empire", 1880, "mapC")
    m.polity("Ottoman Empire", 1880, "mapD")
    for name in ("Kingdom of Romania", "Kingdom of Serbia", "Principality of Montenegro", "Kingdom of Greece", "Principality of Bulgaria"):
        m.polity(name, 1880, "mapH")
    m.scalebar(400, "sw").save(__file__, "europe-1880")
