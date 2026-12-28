"""Maps of chapter 6: the Ottoman Empire in 1914 and Turkey in the borders of Lausanne (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(25.5, 49, 29, 42.8, width=14.6).land().lakes().rivers(["Tigris", "Euphrates"])
    m.polity("Ottoman Empire", 1914, "mapC", opacity=0.45)
    m.scalebar(300)
    m.save(__file__, "ottoman1914")
    m = Map(22, 46, 35, 42.8, width=14.6).land().lakes()
    m.polity("Republic of Turkey", 1924, "mapC", opacity=0.45)
    m.polity("Second Hellenic Republic", 1924, "mapB", opacity=0.4)
    m.scalebar(300)
    m.save(__file__, "turkey1923")
