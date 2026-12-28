"""Maps of chapter 33: the mainland and Java about 1200; the lands of Majapahit in 1350, with places named in the poem of 1365."""
from atlas import Map

if __name__ == "__main__":
    m = Map(91, 116, -9.5, 26, width=8.6).land().lakes().rivers(["Mekong", "Irrawaddy"])
    m.polity("Pagan Kingdom", 1200, "mapB").polity("Khmer Empire", 1200, "mapD").polity("Đại Việt", 1200, "mapE")
    m.polity("Kediri Kingdom", 1200, "mapC")
    m.scalebar(500)
    m.save(__file__, "sea1200")
    n = Map(94, 122, -10, 18, width=11.0).land().lakes().rivers(["Mekong"])
    n.polity("Majapahit", 1350, "mapC").polity("Khmer Empire", 1350, "mapD").polity("Sukhothai Kingdom", 1350, "mapB")
    n.scalebar(500)
    n.save(__file__, "java1350")
