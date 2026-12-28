"""Chapter 39: Southeast Asia about AD 250 (Funan, Wu; borders of Cliopatria); the islands from Taiwan to Tonga (no borders)."""
from atlas import Map


def southeast():
    m = Map(90, 125, -10, 27, width=11.5).land()
    m.polity("Eastern Wu", 250, "mapD", 0.4).polity("Funan", 250, "mapA", 0.4, dashed=True)
    return m.rivers(["Mekong", "Red River", "Irrawaddy"]).scalebar(500, "sw")


def islands():
    return Map(95, 200, -26, 30, width=15.5).land().scalebar(1000, "sw")


if __name__ == "__main__":
    southeast().save(__file__, "southeast")
    islands().save(__file__, "islands")
