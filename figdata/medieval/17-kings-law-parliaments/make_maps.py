"""France and England in 1180 and in 1260: the lands held by the two kings, and by the vassals of the king of France."""
from atlas import Map

WIN = (-9.6, 8.6, 42.0, 56.6)

if __name__ == "__main__":
    for year, angevin in ((1180, "Angevin Empire"), (1260, "Kingdom of England")):
        m = Map(*WIN, width=7.3).land().lakes().rivers(["Seine", "Loire", "Rhone"])
        m.polity("(Kingdom of France)", year, "mapE")
        m.polity(angevin, year, "mapA")
        m.polity("Kingdom of France", year, "mapB")
        m.scalebar(200)
        m.save(__file__, f"kings{year}")
