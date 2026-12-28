"""Map of chapter 40 of Book 6: north-east Asia in 1899 (Cliopatria outlines)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(114, 146, 21.5, 50.5, width=10.6).land()
    m.polity("Russian Empire", 1899, "mapB", opacity=0.45)
    m.polity("Qing Dynasty", 1899, "mapA", opacity=0.45)
    m.polity("Korean Empire", 1899, "mapC", opacity=0.6)
    m.polity("Empire of Japan", 1899, "mapE", opacity=0.6)
    m.scalebar(500, "se")
    m.save(__file__, "northeast")
