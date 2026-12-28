"""Maps of chapter 28: India about 900 (three great kingdoms) and about 1030 (Cholas, Western Chalukyas, Palas, Paramaras, Ghaznavids)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(66, 98, 5, 35, width=9.2).land().lakes().rivers(["Indus", "Ganges", "Brahmaputra"])
    m.polity("Gurjara-Pratihara Dynasty", 900, "mapA").polity("Pala Empire", 900, "mapC").polity("Rashtrakuta Dynasty", 900, "mapF")
    m.polity("Chola Empire", 900, "mapD")
    m.scalebar(500)
    m.save(__file__, "india900")
    n = Map(66, 98, 5, 35, width=9.2).land().lakes().rivers(["Indus", "Ganges", "Brahmaputra"])
    n.polity("Ghaznavid Empire", 1030, "mapB").polity("Chola Empire", 1030, "mapD").polity("Western Chalukya Empire", 1030, "mapE")
    n.polity("Pala Empire", 1030, "mapC").polity("Paramara Dynasty", 1030, "mapG")
    n.scalebar(500)
    n.save(__file__, "india1030")
