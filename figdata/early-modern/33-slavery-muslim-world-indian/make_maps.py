"""Maps of chapter 33: (a) the Black Sea and the Mediterranean about 1600; (b) routes across the Sahara and the Indian Ocean (coast only)."""
from atlas import Map

a = Map(-7, 47, 29, 57, width=14.5).land().lakes().rivers(["Dnieper", "Don", "Danube", "Volga", "Nile"])
a.polity("Ottoman Empire", 1600, "mapC")
a.polity("Crimean Khanate", 1600, "mapA")
a.polity("Polish-Lithuanian Commonwealth", 1600, "mapB")
a.polity("Tsardom of Russia", 1600, "mapD")
a.scalebar(500, corner="sw")
a.save(__file__, "blacksea")

b = Map(-14, 126, -36, 42, width=14.5).land().lakes().rivers(["Niger", "Nile", "Zambezi", "Ganges"])
b.scalebar(2000, corner="sw")
b.save(__file__, "indian")
