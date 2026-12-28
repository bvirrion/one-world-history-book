"""Maps of chapter 21: Greek settlement overseas (routes from mother cities) and the Greece of 480 BC."""
from atlas import Map

if __name__ == "__main__":
    m = Map(3, 38.5, 30, 46.3, width=15.4).land().lakes().rivers(["Danube", "Nile", "Rhone"])
    m.scalebar(500)
    m.save(__file__, "colonies")
    m = Map(19, 29.2, 34.7, 41.4, width=12.6).land().lakes()
    m.polity("Peloponnesian League", -481, "mapA")
    m.scalebar(100)
    m.save(__file__, "greece480")
