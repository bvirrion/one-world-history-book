"""Korea and western Japan in 1592; Japan and its neighbours in 1700."""
from atlas import Map

if __name__ == "__main__":
    m = Map(121.5, 134, 32.3, 42.5, width=9.3).land().lakes().rivers()
    m.polity("Joseon", 1590, "mapA")
    m.scalebar(200)
    m.save(__file__, "korea1592")

    m = Map(124, 147, 29.5, 45.8, width=13).land().lakes()
    m.polity("Tokugawa Shogunate", 1700, "mapA").polity("Joseon", 1700, "mapB")
    m.scalebar(300, corner="se")
    m.save(__file__, "japan1700")
