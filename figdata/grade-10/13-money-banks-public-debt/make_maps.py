"""India about 1666: the towns whose bills on Surat Tavernier prices."""
from atlas import Map

if __name__ == "__main__":
    m = Map(66, 95, 13.2, 33.5, width=11.2).land()
    for n, c in (("Mughal Empire", "mapA"), ("Bijapur Sultanate", "mapB"), ("Golconda Sultanate", "mapC")):
        m.polity(n, 1666, c)
    m.rivers(["Indus", "Ganges"])
    m.scalebar(500, "se")
    m.save(__file__, "bills1666")
