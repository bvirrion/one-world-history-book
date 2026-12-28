"""Chapter 36: northern India at AD 150 (Kushans) and AD 400 (Guptas), borders of Cliopatria."""
from atlas import Map

BOX = (60, 95, 5, 42)


def kushans():
    m = Map(*BOX, width=10.4).land()
    m.polity("Kushan Empire", 150, "mapA", 0.4).polity("Western Satraps", 150, "mapC", 0.45)
    m.polity("Satavahana Dynasty", 150, "mapB", 0.4).polity("Parthian Empire", 150, "mapD", 0.3)
    return m.rivers(["Indus", "Ganges"]).scalebar(500, "se")


def guptas():
    m = Map(*BOX, width=10.4).land()
    m.polity("Gupta Empire", 400, "mapA", 0.4).polity("Vakataka Kingdom", 400, "mapB", 0.4)
    m.polity("Western Satraps", 400, "mapC", 0.45).polity("Sasanian Empire", 400, "mapD", 0.3)
    return m.rivers(["Indus", "Ganges"]).scalebar(500, "se")


if __name__ == "__main__":
    kushans().save(__file__, "kushans")
    guptas().save(__file__, "guptas")
