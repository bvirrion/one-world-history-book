"""Chapter 36: the Nubian kingdoms (1000) and Ethiopia with Ifat (1330)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(26, 46, 6, 26, width=11.4).land()
    m.polity("Makuria", 1000, "mapA", opacity=0.6)
    m.polity("Alodia", 1000, "mapC", opacity=0.6)
    m.polity("Ethiopian Empire", 1330, "mapB", opacity=0.5)
    m.polity("Ifat Sultanate", 1330, "mapD", opacity=0.6)
    m.lakes()
    m.rivers(["Nile"])
    m.area([(38.3, 11.4), (39.6, 11.4), (39.9, 13.0), (38.6, 13.2)], "mapE")
    m.scalebar(500, "se")
    m.save(__file__, "nile_horn")
