"""Two maps: Siberia and European Russia with the tsar's lands of 1600, 1650 and 1700, and the Commonwealth of 1771 with what
was left of it after 1772 and 1793 (Cliopatria, approximate borders)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(28, 180, 41, 76, width=14).land().lakes()
    m.polity("Tsardom of Russia", 1700, "mapE", opacity=0.45)
    m.polity("Tsardom of Russia", 1650, "mapA", opacity=0.45)
    m.polity("Tsardom of Russia", 1600, "mapD", opacity=0.45)
    m.save(__file__, "siberia")

    m = Map(12, 38, 46.8, 59.6, width=12.6).land().lakes().rivers(["Vistula", "Dnieper"])
    m.polity("Polish-Lithuanian Commonwealth", 1771, "mapA", opacity=0.45)
    m.polity("Polish-Lithuanian Commonwealth", 1773, "mapC", opacity=0.5)
    m.polity("Polish-Lithuanian Commonwealth", 1793, "mapD", opacity=0.6)
    m.scalebar(200, "ne")
    m.save(__file__, "partitions")
