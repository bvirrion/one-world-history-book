"""Europe about 1600: the public Church of each state (what the rulers had decided)."""
from atlas import Map

CATHOLIC = ("Iberian Union", "Papal States", "Republic of Venice", "Grand Duchy of Tuscany", "Republic of Genoa", "House of Savoy",
            "Duchy of Lorraine", "Duchy of Bavaria", "Electorate of Trier", "Habsburg Monarchy", "Comtat Venaissin", "Republic of Ragusa")
LUTHERAN = ("Denmark-Norway", "Kingdom of Sweden", "Duchy of Prussia", "Electorate of Brandenburg", "Electorate of Saxony")
REFORMED = ("Kingdom of Scotland", "Dutch Republic")
TWO = ("Kingdom of France", "Polish-Lithuanian Commonwealth")
MIXED = ("Holy Roman Empire Minor States", "Swiss Confederation")

if __name__ == "__main__":
    m = Map(-11, 32, 37, 61, width=14.6).land().lakes()
    for names, colour in ((CATHOLIC, "mapB"), (LUTHERAN, "mapA"), (REFORMED, "mapD"), (("Kingdom of England",), "mapC"),
                          (TWO, "mapF"), (MIXED, "mapE")):
        for n in names:
            m.polity(n, 1600, colour)
    m.scalebar(500, "nw")
    m.save(__file__, "churches")
