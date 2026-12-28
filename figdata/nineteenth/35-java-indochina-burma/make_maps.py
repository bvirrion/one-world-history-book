"""Maps of chapter 35 of Book 6: South-East Asia in 1825 and in 1910 (Cliopatria). Places are in the chapter."""
from atlas import Map

BOX = (92, 128, -11, 28)

if __name__ == "__main__":
    m = Map(*BOX, width=7.4).land()
    m.polity("Dutch East Indies", 1825, "mapA")
    m.polity("British East India Company", 1825, "mapB", opacity=0.4)
    m.polity("Burma", 1825, "mapC", opacity=0.45)
    m.polity("Rattanakosin Kingdom", 1825, "mapE")
    m.polity("Nguyễn Dynasty", 1825, "mapD", opacity=0.45)
    m.polity("Cambodia", 1825, "mapG", opacity=0.5)
    m.polity("Sultanate of Aceh", 1825, "mapF")
    m.scalebar(500)
    m.save(__file__, "sea1825")
    n = Map(*BOX, width=7.4).land()
    n.polity("Dutch East Indies", 1910, "mapA")
    n.polity("Sultanate of Aceh", 1910, "mapA")
    n.polity("British Raj", 1910, "mapB", opacity=0.4)
    n.polity("British Colonial Empire", 1910, "mapB", opacity=0.4)
    n.polity("French Indochina", 1910, "mapD", opacity=0.45)
    n.polity("Rattanakosin Kingdom", 1910, "mapE")
    n.polity("United States of America", 1910, "mapF", opacity=0.45)
    n.scalebar(500)
    n.save(__file__, "sea1910")
