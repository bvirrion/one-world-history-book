"""Map of chapter 38: banks and money markets, 1557-1783, on the borders of 1720."""
from atlas import Map

m = Map(-10, 24, 36, 60.5, width=12).land().lakes().rivers(["Rhine", "Seine", "Rhone", "Danube", "Elbe"])
m.polity("Kingdom of Great Britain", 1720, "mapB")
m.polity("Kingdom of France", 1720, "mapA")
m.polity("Dutch Republic", 1720, "mapC")
m.polity("Kingdom of Spain", 1720, "mapE")
m.polity("Swedish Empire", 1720, "mapD")
m.polity("Republic of Genoa", 1720, "mapF")
m.scalebar(500, corner="sw")
m.save(__file__, "markets")
