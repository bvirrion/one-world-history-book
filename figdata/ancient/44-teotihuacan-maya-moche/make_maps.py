"""Chapter 44: Mesoamerica in AD 450 (borders of Cliopatria); the north coast of Peru (river valleys, no borders)."""
from atlas import Map


def mesoamerica():
    m = Map(-104, -86, 13, 22.5, width=13.2).land().lakes()
    m.polity("Mayan City-States", 450, "mapB", 0.35).polity("Zapotec Civilization", 450, "mapE", 0.35).polity("Teotihuacan", 450, "mapA", 0.6)
    return m.scalebar(200, "sw")


def peru():
    return Map(-81.8, -76.0, -9.4, -4.8, width=8.2).land().lakes().scalebar(100, "sw")


if __name__ == "__main__":
    mesoamerica().save(__file__, "mesoamerica")
    peru().save(__file__, "peru")
