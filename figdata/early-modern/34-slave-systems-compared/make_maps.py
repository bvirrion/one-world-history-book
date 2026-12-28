"""Map of chapter 34: the societies compared, about 1750. Hatched areas: plantation colonies and Segu, drawn by hand."""
from atlas import Map

m = Map(-98, 134, -38, 62, width=15).land().lakes().rivers(["Volga", "Niger", "Nile", "Mississippi"])
m.polity("Ottoman Empire", 1750, "mapC")
m.polity("Russian Empire", 1750, "mapD")
m.polity("Polish-Lithuanian Commonwealth", 1750, "mapD")
m.polity("Joseon", 1750, "mapA")
m.polity("Qing Dynasty", 1750, "mapB")
m.area([(-85, 24), (-60, 19), (-58, 10), (-64, 10), (-70, 16), (-86, 21)], "mapE")      # Caribbean islands
m.area([(-80, 40), (-75, 39.5), (-76, 35), (-80, 31.5), (-83, 33)], "mapE")             # Virginia to Carolina
m.area([(-50, -15), (-44, -3), (-35, -4), (-34, -10), (-39, -18), (-42, -24), (-50, -24)], "mapE")   # Brazil
m.area([(54, -18.5), (59, -18.5), (59, -22.5), (54, -22.5)], "mapE")                    # Mascarenes
m.area([(-16, 15), (-6, 16), (3, 14), (9, 7), (4, 4.5), (-8, 4), (-14, 9)], "mapF")     # West Africa
m.scalebar(3000, corner="sw")
m.save(__file__, "systems")
