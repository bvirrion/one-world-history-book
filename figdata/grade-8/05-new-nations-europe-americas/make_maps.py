"""Chapter 45 of Book 1: Latin America in 1830; Italy and Germany in 1858 and 1872 (as chapter 22 of Book 6 draws them)."""
import atlas
from atlas import Map

LATIN = {"Federated Republic of Mexico": "mapC", "United Provinces of Central America": "mapE", "Gran Colombia": "mapA",
         "Republic of Peru": "mapD", "Bolivia": "mapF", "Empire of Brazil": "mapB", "Río de la Plata": "mapG",
         "Republic of Chile": "mapE", "Paraguay": "mapC", "Spanish Empire": "mapH", "Republic of Haiti": "mapH"}
SMALL = ["Kingdom of Hanover", "Kingdom of Saxony", "Kingdom of Württemberg", "Grand Duchy of Baden", "Electorate of Hesse",
         "Duchy of Mecklenburg", "Grand Duchy of Hesse", "Duchy of Parma and Piacenza", "Duchy of Modena and Reggio", "Duchy of Nassau",
         "Duchy of Brunswick", "Duchy of Oldenburg", "Grand Duchy of Saxe-Weimar-Eisenach", "Saxe-Coburg and Gotha", "Kingdom of Bavaria",
         "Free City of Lübeck", "Principality of Reuss-Gera", "Saxe-Altenburg", "Duchy of Anhalt", "Free City of Hamburg",
         "Schwarzburg-Rudolstadt", "Principality of Waldeck and Pyrmont", "Principality of Lippe", "Free City of Bremen",
         "Free City of Frankfurt"]
_polity = atlas.polity


def split(name, year):
    """The polygon of the "Austrian Empire" west of 13 degrees is Tuscany (note in the script of Book 6)."""
    if name not in ("Tuscany", "Austrian Empire"):
        return _polity(name, year)
    west = name == "Tuscany"
    return [q for q in _polity("Austrian Empire", year) if (max(p[0] for p in q[0]) < 13) == west]


atlas.polity = split
BOX = (5, 20.5, 36.3, 55.5)

if __name__ == "__main__":
    m = Map(-120, -33, -47, 34, width=10.4).land().lakes().rivers(["Amazon", "Parana"])
    for name, colour in LATIN.items():
        m.polity(name, 1826, colour)
    m.scalebar(1000)
    m.save(__file__, "latin-1826")
    m = Map(*BOX, width=6.9).land().lakes()
    m.polity("Austrian Empire", 1858, "mapE")
    m.polity("German Confederation", 1858, "mapB")
    m.polity("Kingdom of Sardinia", 1858, "mapA")
    m.polity("Papal States", 1858, "mapC")
    m.polity("Kingdom of the Two Sicilies", 1858, "mapD")
    for name in ["Tuscany"] + SMALL:
        m.polity(name, 1858, "mapH", opacity=0.3)
    m.scalebar(400, "sw")
    m.save(__file__, "states-1858")
    m = Map(*BOX, width=6.9).land().lakes()
    m.polity("Austria-Hungary", 1872, "mapE")
    m.polity("German Empire", 1872, "mapB")
    m.polity("Kingdom of Italy", 1872, "mapA")
    m.save(__file__, "states-1872")
