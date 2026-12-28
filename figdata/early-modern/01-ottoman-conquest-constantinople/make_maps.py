"""Maps of chapter 1: the Ottoman Empire in 1453 and in 1481."""
from atlas import Map

BOX = (18, 42, 35, 46.5)
RIVERS = ["Danube"]


def base():
    return Map(*BOX, width=15).land().lakes().rivers(RIVERS)


m = base()
m.polity("Beylik of Karaman", 1453, "mapC")
m.polity("Serbian Despots", 1453, "mapD")
m.polity("Kingdom of Bosnia", 1453, "mapE")
m.polity("Principality of Wallachia", 1453, "mapF")
m.polity("Empire of Trebizond", 1453, "mapG")
m.polity("Republic of Venice", 1453, "mapB")
m.polity("Ottoman Empire", 1453, "mapA")
m.scalebar(300)
m.save(__file__, "ottoman-1453")

m = base()
m.polity("Principality of Wallachia", 1481, "mapF")
m.polity("Republic of Venice", 1481, "mapB")
m.polity("Ottoman Empire", 1481, "mapA")
m.scalebar(300)
m.save(__file__, "ottoman-1481")
