"""Maps of the chapter on Vikings, Magyars and Rus: Europe about 950 for the routes, England about 886."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-12, 54, 37, 65, width=15).land().lakes().rivers(["Rhine", "Loire", "Seine", "Danube", "Volga", "Dnieper", "Don"])
    m.polity("Kievan Rus'", 950, "mapA").polity("Principality of Hungary", 950, "mapB")
    m.polity("Kingdom of Germany", 950, "mapC").polity("Khazaria", 950, "mapF")
    m.polity("Byzantine Empire", 950, "mapD").polity("Kingdom of England", 950, "mapE")
    m.scalebar(500)
    m.save(__file__, "routes950")
    m = Map(-6.5, 2.6, 49.8, 56, width=7.5).land()
    m.polity("Danelaw", 886, "mapA").polity("Kingdom of Wessex", 886, "mapB")
    m.scalebar(100)
    m.save(__file__, "danelaw886")
