"""Chapter 8 of Book 6: Europe in 1842, with the German Customs Union (members: ledger nin:zollverein)."""
from atlas import Map

UNION = ["German Confederation",  # the name under which the data hold the Prussian lands
         "Kingdom of Bavaria", "Kingdom of Saxony", "Kingdom of Württemberg", "Grand Duchy of Baden", "Electorate of Hesse",
         "Grand Duchy of Hesse", "Duchy of Nassau", "Duchy of Brunswick", "Grand Duchy of Saxe-Weimar-Eisenach", "Saxe-Coburg and Gotha",
         "Principality of Reuss-Gera", "Saxe-Altenburg", "Duchy of Anhalt", "Schwarzburg-Rudolstadt", "Free City of Frankfurt"]

if __name__ == "__main__":
    m = Map(-5.5, 23, 43, 57, width=12.6).land().lakes().rivers(["Rhine", "Elbe", "Seine", "Danube", "Rhone", "Vistula"])
    m.polity("Bourbon Kingdom of France", 1842, "mapC", opacity=0.35)
    m.polity("Kingdom of Belgium", 1842, "mapB")
    m.polity("Austrian Empire", 1842, "mapD", opacity=0.3)
    for p in UNION:
        m.polity(p, 1842, "mapA")
    m.scalebar(300, "se").save(__file__, "europe-1842")
