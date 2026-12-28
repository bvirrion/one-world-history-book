"""Maps of chapter 23: Silla and Balhae in 800, Goryeo in 1225 with the Mongol attacks (Cliopatria; main road drawn by us)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(116, 142, 31, 49.5, width=10.5).land().lakes().rivers(["Amur"])
    m.polity("Tang Dynasty", 800, "mapA").polity("Balhae", 800, "mapC").polity("Unified Silla", 800, "mapE")
    m.polity("Heian Japan", 800, "mapG")
    m.scalebar(500)
    m.save(__file__, "silla800")
    m = Map(122.5, 131.5, 33, 42.5, width=8).land().lakes()
    m.polity("Goryeo", 1225, "mapE").polity("Mongol Empire", 1225, "mapB")
    m.scalebar(200)
    m.save(__file__, "goryeo1225")
