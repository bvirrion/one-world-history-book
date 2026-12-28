"""Chapter 17 of Book 2: Europe in 1812 and in 1815 (same corrections of Cliopatria as in Book 6, chapters 2 and 5)."""
import atlas
from atlas import Map

_polity = atlas.polity


def fixed(name, year):
    """Leave out the French army on the road to Moscow and Sicily (1812), and Tuscany filed under Austria (1816)."""
    keep = []
    for q in _polity(name, year):
        xs = [p[0] for p in q[0]]
        if name == "First French Empire" and min(xs) > 22:
            continue
        if name == "Austrian Empire" and year > 1814 and max(xs) < 13:
            continue
        if name.startswith("Kingdom of Naples"):
            # Sicily is part of the same ring in the atlas; the French never held it (the Bourbons kept it, with a British garrison)
            q = [[p for p in q[0] if not (p[0] < 15.6 and p[1] < 38.5)]]
        keep.append(q)
    return keep


atlas.polity = fixed
# "Confederation of the Rhine" (1812) and "German Confederation" (1816) are in fact the kingdom of Prussia in the atlas.
RHINE = ["Kingdom of Bavaria", "Kingdom of Westphalia", "Kingdom of Saxony", "Kingdom of Württemberg",
         "Grand Duchy of Baden", "Duchy of Nassau", "Duchy of Mecklenburg", "Grand Duchy of Würzburg", "Grand Duchy of Hesse",
         "Grand Duchy of Berg", "Principality of Regensberg", "Saxe-Altenburg", "Grand Duchy of Saxe-Weimar-Eisenach"]
CLIENTS = ["Kingdom of Italy (Napoleonic)", "Kingdom of Naples (Napoleonic)", "Duchy of Warsaw", "Helvetic Republic", "Kingdom of Spain"]
Y1815 = {"Bourbon Kingdom of France": "mapA", "Austrian Empire": "mapD", "German Confederation": "mapC", "Russian Empire": "mapE",
         "Netherlands": "mapB", "Kingdom of Sardinia": "mapB"}
BORDER = [(10.0, 54.9), (8.7, 54.9), (8.6, 53.9), (7.1, 53.4), (7.1, 52.3), (6.7, 51.9), (6.0, 51.6), (6.1, 50.7), (5.5, 49.6), (6.4, 49.4),
          (8.1, 49.0), (7.6, 47.6), (9.5, 47.5), (9.6, 47.0), (10.5, 46.8), (10.6, 45.8), (11.7, 46.4), (13.4, 46.5), (13.5, 45.6), (14.4, 45.3),
          (15.6, 45.8), (16.1, 46.7), (17.1, 47.9), (17.2, 48.8), (18.6, 49.5), (19.4, 50.0), (18.3, 50.9), (17.6, 51.6), (16.1, 51.8), (15.7, 52.4),
          (16.5, 53.2), (17.6, 54.7)]

if __name__ == "__main__":
    m = Map(-10, 40, 36, 60, width=9.8).land().lakes().rivers(["Rhine", "Danube", "Vistula", "Elbe"])
    m.polity("First French Empire", 1812, "mapA")
    for p in RHINE + CLIENTS:
        m.polity(p, 1812, "mapB")
    m.polity("Austrian Empire", 1812, "mapD")
    m.polity("Confederation of the Rhine", 1812, "mapC")
    m.polity("Russian Empire", 1811, "mapE")
    m.scalebar(500, "se")
    m.save(__file__, "europe1812")
    n = Map(-6, 28, 40, 57, width=7.4).land().lakes()
    for name, colour in Y1815.items():
        n.polity(name, 1816, colour)
    n.line(BORDER)
    n.scalebar(300)
    n.save(__file__, "europe1815")
