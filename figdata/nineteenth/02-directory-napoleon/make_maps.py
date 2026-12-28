"""Chapter 2 of Book 6: Europe in 1812, and the campaign of 1812 in Russia."""
import atlas
from atlas import Map

# Cliopatria 1812: the First French Empire has a separate polygon along the road to Moscow (the army of September, not a territory):
# left out. Its "Confederation of the Rhine" (1809-1813) covers Berlin, Königsberg and Silesia, that is, the kingdom of Prussia:
# coloured as Prussia. The states of the Confederation are filed one by one.
_polity = atlas.polity


def fixed(name, year):
    """Without the road to Moscow, and without Sicily: the atlas has it in the ring of Naples, but the Bourbons kept the island."""
    qs = [q for q in _polity(name, year) if not (name == "First French Empire" and min(p[0] for p in q[0]) > 22)]
    if name.startswith("Kingdom of Naples"):
        qs = [[[p for p in q[0] if not (p[0] < 15.6 and p[1] < 38.5)]] for q in qs]
    return qs


atlas.polity = fixed

RHINE = ["Kingdom of Bavaria", "Kingdom of Westphalia", "Kingdom of Saxony", "Kingdom of Württemberg",
         "Grand Duchy of Baden", "Duchy of Nassau", "Duchy of Mecklenburg", "Grand Duchy of Würzburg", "Grand Duchy of Hesse",
         "Grand Duchy of Berg", "Principality of Regensberg", "Saxe-Altenburg", "Grand Duchy of Saxe-Weimar-Eisenach"]
CLIENTS = ["Kingdom of Italy (Napoleonic)", "Kingdom of Naples (Napoleonic)", "Duchy of Warsaw", "Helvetic Republic", "Kingdom of Spain"]

if __name__ == "__main__":
    m = Map(-10, 40, 36, 60, width=12.4).land().lakes().rivers(["Rhine", "Danube", "Vistula", "Elbe"])
    m.polity("First French Empire", 1812, "mapA")
    for p in RHINE + CLIENTS:
        m.polity(p, 1812, "mapB")
    m.polity("Austrian Empire", 1812, "mapD")
    m.polity("Confederation of the Rhine", 1812, "mapC")
    m.polity("Russian Empire", 1811, "mapE")          # the 1812 shape has a hole along the road to Moscow
    m.scalebar(500, "se")
    m.save(__file__, "europe-1812")
    r = Map(20, 40, 52, 57.5, width=13.2).land().lakes().rivers(["Dnieper", "Volga"])
    r.scalebar(200)
    r.save(__file__, "russia-1812")
