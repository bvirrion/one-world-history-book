"""Map of chapter 33 of Book 1: the public Church of some states about 1600, after the rows of Book 5 named in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 25, 41.4, 57.8, width=9.2).land()
    for name in ("Iberian Union", "Kingdom of France", "Duchy of Bavaria", "Papal States"):
        m.polity(name, 1600, "mapE")
    for name in ("Denmark-Norway", "Kingdom of Sweden", "Electorate of Saxony", "Electorate of Brandenburg", "Duchy of Prussia"):
        m.polity(name, 1600, "mapA")
    for name in ("Dutch Republic", "Kingdom of Scotland"):
        m.polity(name, 1600, "mapB")
    m.polity("Kingdom of England", 1600, "mapD")
    m.lakes()
    m.scalebar(500, "se")
    m.save(__file__, "churches")
