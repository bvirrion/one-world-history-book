"""Maps of chapter 29: Europe in August 1939 and Europe at the end of 1942 (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(3, 38, 43.5, 61, width=11).land().lakes().rivers(["Vistula", "Danube", "Rhine", "Dnieper"])
    m.polity("Nazi Germany", 1939, "mapB").polity("Second Polish Republic", 1939, "mapC")
    m.polity("Union of Soviet Socialist Republics", 1939, "mapE")
    m.scalebar(300)
    m.save(__file__, "europe1939")
    m = Map(-10, 50, 36, 62, width=12.2).land().lakes()
    m.polity("Nazi Germany", 1942, "mapB").polity("Union of Soviet Socialist Republics", 1942, "mapE")
    m.scalebar(500)
    m.save(__file__, "europe1942")
