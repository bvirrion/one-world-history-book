"""Maps of chapter 41 of Book 6: Egypt and the lands around it in 1839 (Cliopatria); Persia with the lines of 1907 (convention of 31 August 1907)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(20, 58, 12, 42.5, width=10.2).land()
    m.polity("Ottoman Empire", 1839, "mapB", opacity=0.4)
    m.polity("Muhammad Ali Dynasty", 1839, "mapA", opacity=0.55)
    m.polity("Qajar Dynasty", 1839, "mapE", opacity=0.45)
    m.scalebar(500)
    m.save(__file__, "middle")
    n = Map(43, 64.5, 24.2, 40.5, width=8.6).land()
    n.polity("Qajar Dynasty", 1907, "mapE", opacity=0.35)
    n.scalebar(300)
    n.save(__file__, "persia")
