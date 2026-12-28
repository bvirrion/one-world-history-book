"""Maps of chapter 29: India in 1335 (the sultanate at its widest) and in 1420 (successor states and Vijayanagara)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(66, 98, 5, 35, width=9.2).land().lakes().rivers(["Indus", "Ganges", "Brahmaputra"])
    m.polity("Tughlaq Dynasty", 1335, "mapB").polity("Eastern Ganga Kingdom", 1335, "mapE").polity("Hoysala Kingdom", 1335, "mapD")
    m.polity("Kashmir", 1335, "mapC")
    m.scalebar(500)
    m.save(__file__, "india1335")
    n = Map(66, 98, 5, 35, width=9.2).land().lakes().rivers(["Indus", "Ganges", "Brahmaputra"])
    n.polity("Sayyid Dynasty", 1420, "mapB").polity("Vijayanagara Empire", 1420, "mapD").polity("Bahmani Sultanate", 1420, "mapE")
    n.polity("Sultanate of Bengal", 1420, "mapC").polity("Jaunpur Sultanate", 1420, "mapG")
    n.scalebar(500)
    n.save(__file__, "india1420")
