"""Map of the chapter on lords, vassals and peasants: France, England and their neighbours in 1100."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-6.5, 9.5, 41.6, 54.4, width=9).land().rivers(["Seine", "Loire", "Rhone", "Rhine"])
    m.polity("Kingdom of France", 1100, "mapA").polity("Norman England", 1100, "mapE")
    m.polity("County of Flanders", 1100, "mapB").polity("County of Champagne", 1100, "mapC")
    m.polity("County of Anjou", 1100, "mapD").polity("County of Blôis", 1100, "mapF")
    m.polity("Duchy of Brittany", 1100, "mapC").polity("Duchy of Aquitaine", 1100, "mapB")
    m.polity("County of Toulouse", 1100, "mapD").polity("County of Barcelona", 1100, "mapF")
    m.scalebar(200)
    m.save(__file__, "lords1100")
