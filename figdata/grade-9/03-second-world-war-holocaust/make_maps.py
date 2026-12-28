"""Chapter 50 of Book 1: Europe in the autumn of 1942 by kind of rule, and Asia in 1943 (Cliopatria), after Book 7."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-10, 46, 35, 62, width=12.4).land().lakes()
    m.polity("Nazi Germany", 1942, "mapB")
    for name in ("Independent State of Croatia", "Kingdom of Italy", "Kingdom of Hungary", "Kingdom of Romania", "Kingdom of Bulgaria", "Republic of Finland"):
        m.polity(name, 1942, "mapD")
    m.polity("Nazi Germany", 1938, "mapB", 0.6)
    m.polity("Union of Soviet Socialist Republics", 1942, "mapE")
    m.scalebar(500)
    m.save(__file__, "europe1942")
    m = Map(90, 150, -11, 50, width=7.4).land().lakes()
    m.polity("Empire of Japan", 1943, "mapB").polity("Republic of China", 1943, "mapE")
    m.scalebar(1000)
    m.save(__file__, "asia1943")
