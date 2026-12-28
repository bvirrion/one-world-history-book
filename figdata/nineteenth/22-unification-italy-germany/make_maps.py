"""Chapter 22 of Book 6: Italy and Germany in 1858 and in 1872, two panels.

Cliopatria, 1858: the polygon filed as "German Confederation" is in fact the kingdom of Prussia; the Grand Duchy of Tuscany is held by a
polygon of the "Austrian Empire", coloured here with the small states."""
import atlas
from atlas import Map

SMALL = ["Kingdom of Hanover", "Kingdom of Saxony", "Kingdom of Württemberg", "Grand Duchy of Baden", "Electorate of Hesse",
         "Duchy of Mecklenburg", "Grand Duchy of Hesse", "Duchy of Parma and Piacenza", "Duchy of Modena and Reggio", "Duchy of Nassau",
         "Duchy of Brunswick", "Duchy of Oldenburg", "Grand Duchy of Saxe-Weimar-Eisenach", "Saxe-Coburg and Gotha", "Kingdom of Bavaria",
         "Free City of Lübeck", "Principality of Reuss-Gera", "Saxe-Altenburg", "Duchy of Anhalt", "Free City of Hamburg",
         "Schwarzburg-Rudolstadt", "Principality of Waldeck and Pyrmont", "Principality of Lippe", "Free City of Bremen",
         "Free City of Frankfurt"]
_polity = atlas.polity


def west(polygon):
    return max(p[0] for p in polygon[0]) < 13


def split(name, year):
    """The Austrian polygon west of 13 degrees is Tuscany."""
    if name == "Tuscany":
        return [q for q in _polity("Austrian Empire", year) if west(q)]
    if name == "Austrian Empire":
        return [q for q in _polity(name, year) if not west(q)]
    return _polity(name, year)


atlas.polity = split
BOX = (5, 20.5, 36.3, 55.5)

if __name__ == "__main__":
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
