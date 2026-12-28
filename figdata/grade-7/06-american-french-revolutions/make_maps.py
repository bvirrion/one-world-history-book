"""Chapter 40 of Book 1: eastern North America after the peace of 1783, and Europe in 1812 before the war in Russia."""
import atlas
from atlas import Map

# As in chapter 2 of Book 6: the second polygon of the French Empire in 1812 follows the road to Moscow and is no territory.
_polity = atlas.polity


def fixed(name, year):
    """Without the road to Moscow, and without Sicily: the atlas has it in the ring of Naples, but the Bourbons kept the island."""
    qs = [q for q in _polity(name, year) if not (name == "First French Empire" and min(p[0] for p in q[0]) > 22)]
    if name.startswith("Kingdom of Naples"):
        qs = [[[p for p in q[0] if not (p[0] < 15.6 and p[1] < 38.5)]] for q in qs]
    return qs


atlas.polity = fixed

DEPENDENT = ["Kingdom of Bavaria", "Kingdom of Westphalia", "Kingdom of Saxony", "Kingdom of Württemberg",
             "Grand Duchy of Baden", "Duchy of Nassau", "Duchy of Mecklenburg", "Grand Duchy of Würzburg", "Grand Duchy of Hesse",
             "Grand Duchy of Berg", "Principality of Regensberg", "Saxe-Altenburg", "Grand Duchy of Saxe-Weimar-Eisenach",
             "Kingdom of Italy (Napoleonic)", "Kingdom of Naples (Napoleonic)", "Duchy of Warsaw", "Helvetic Republic",
             "Kingdom of Spain"]

if __name__ == "__main__":
    a = Map(-93, -60, 28.5, 49.5, width=11.6).land().lakes().rivers(["Mississippi", "Ohio"])
    for name, c in [("United States of America", "mapA"), ("British Colonial Empire", "mapB"), ("Spanish Empire", "mapD"),
                    ("Vermont Republic", "mapC")]:
        a.polity(name, 1784, c)
    a.scalebar(400, "se")
    a.save(__file__, "america1783")
    m = Map(-10, 40, 36, 60, width=12.4).land().lakes().rivers(["Rhine", "Danube", "Vistula", "Elbe"])
    m.polity("First French Empire", 1812, "mapA")
    for p in DEPENDENT:
        m.polity(p, 1812, "mapB")
    m.polity("Austrian Empire", 1812, "mapD")
    m.polity("Confederation of the Rhine", 1812, "mapC")
    m.polity("Russian Empire", 1811, "mapE")
    m.scalebar(500, "se")
    m.save(__file__, "europe1812")
