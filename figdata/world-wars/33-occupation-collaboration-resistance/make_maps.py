"""Map of chapter 33: Europe in the autumn of 1942 by kind of rule (Cliopatria, which draws Germany and all it occupied as one)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-10, 42, 35, 66, width=12.4).land().lakes()
    m.polity("Nazi Germany", 1942, "mapB")
    m.polity("Vichy France", 1942, "mapC")
    for name in ("Independent State of Croatia", "Kingdom of Italy", "Kingdom of Hungary", "Kingdom of Romania", "Kingdom of Bulgaria", "Republic of Finland"):
        m.polity(name, 1942, "mapD")
    m.polity("Nazi Germany", 1938, "mapB", 0.6)
    m.polity("Union of Soviet Socialist Republics", 1942, "mapE")
    m.scalebar(500)
    m.save(__file__, "rule1942")
