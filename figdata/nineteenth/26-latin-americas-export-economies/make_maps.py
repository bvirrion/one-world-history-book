"""Chapter 26 of Book 6: South America in 1880 and in 1914.

Cliopatria moves the Atacama coast to Chile only after 1884, so in 1880 it is still drawn as Bolivian and Tarapaca as Peruvian: the two
lands taken in the war of 1879-1883 are hatched by hand on the first map (straight limits, approximate)."""
from atlas import Map

BOX = (-82, -34, -56, 13)
LITORAL = [(-70.05, -21.45), (-68.2, -21.3), (-67.9, -22.8), (-67.0, -24.0), (-70.5, -24.0), (-70.3, -23.0)]
TARAPACA = [(-70.3, -19.2), (-69.5, -18.9), (-68.9, -19.2), (-68.5, -20.4), (-68.2, -21.3), (-70.05, -21.45)]
COUNTRIES = (("Argentine Republic", "mapB"), ("Republic of Chile", "mapD"), ("Bolivia", "mapC"), ("Republic of Peru", "mapA"))


def draw(year, brazil, name):
    m = Map(*BOX, width=7.2).land().lakes()
    m.polity(brazil, year, "mapC", opacity=0.35)
    for polity, colour in COUNTRIES:
        m.polity(polity, year, colour, opacity=0.6)
    for polity in ("Paraguay", "Oriental Republic of Uruguay", "Republic of Colombia", "Venezuela", "Republic of Ecuador"):
        m.polity(polity, year, "mapF", opacity=0.35)
    if year == 1880:
        m.area(LITORAL, "omThm")
        m.area(TARAPACA, "omThm")
    m.scalebar(1000, "se")
    m.save(__file__, name)


if __name__ == "__main__":
    draw(1880, "Empire of Brazil", "south1880")
    draw(1914, "Brazilian Republic", "south1914")
