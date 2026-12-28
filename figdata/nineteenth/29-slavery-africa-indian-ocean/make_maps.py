"""Map of chapter 29 of Book 6: Africa, the Red Sea and the western Indian Ocean about 1850. Routes and places are in the chapter."""
from atlas import Map

# Coast under the ruler of Zanzibar, Mogadishu to Cape Delgado, in outline.
COAST = [(45.3, 2.0), (42.6, -0.4), (40.2, -2.6), (39.7, -4.05), (39.1, -5.1), (38.9, -6.4), (39.5, -8.9), (40.5, -10.6)]

if __name__ == "__main__":
    m = Map(-18, 62, -17, 38, width=11.0).land().lakes().rivers(["Niger", "Nile", "Congo"])
    m.polity("Sokoto Caliphate", 1850, "mapA")
    m.polity("Ottoman Empire", 1850, "mapC", opacity=0.35)
    m.polity("Ottoman Tripolitania", 1850, "mapC", opacity=0.35)
    m.line(COAST, "mapB, line width=2.6pt, opacity=0.75")
    m.scalebar(1000)
    m.save(__file__, "slavery1850")
