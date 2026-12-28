"""The Ottoman Empire in 1566, with its outline of 1700, and the powers around it."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-10, 60, 13, 52, width=14).land().lakes().rivers(["Danube", "Nile", "Tigris", "Euphrates"])
    m.polity("Ottoman Empire", 1566, "mapA").polity("Safavid Dynasty", 1566, "mapB")
    m.polity("Habsburg Monarchy", 1566, "mapC").polity("Kingdom of Spain", 1566, "mapD")
    m.polity("Ottoman Empire", 1700, "omDef", opacity=0.0, dashed=True)
    m.scalebar(1000)
    m.save(__file__, "ottoman1566")
