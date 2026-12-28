"""Map of chapter 21 of Book 1: Ashoka's realm (about 250 BC) and the empire of the First Emperor (about 212 BC),
to carry the later roads of silk and spices."""
from atlas import Map

if __name__ == "__main__":
    m = Map(8, 128, -8, 52, width=15.5).land().lakes()
    m.polity("Maurya Empire", -250, "mapC", 0.45).polity("Qin Dynasty", -212, "mapA", 0.45)
    m.rivers(["Yellow River", "Yangtze", "Indus", "Ganges"]).scalebar(1000, "sw")
    m.save(__file__, "empires")
