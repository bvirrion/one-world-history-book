"""Chapter 18 of Book 2: Saint-Domingue about 1800; the independent states of 1826."""
from atlas import Map

STATES = {"Federated Republic of Mexico": "mapC", "United Provinces of Central America": "mapE", "Gran Colombia": "mapA",
          "Republic of Peru": "mapD", "Bolivia": "mapF", "Empire of Brazil": "mapB", "Río de la Plata": "mapG",
          "Republic of Chile": "mapE", "Paraguay": "mapC", "Spanish Empire": "mapH", "Republic of Haiti": "mapA"}

if __name__ == "__main__":
    h = Map(-75, -68, 17.3, 20.4, width=9.5).land().lakes()
    h.polity("Saint-Domingue", 1800, "mapA")
    h.polity("Spanish Empire", 1800, "mapE")
    h.scalebar(100)
    h.save(__file__, "saintdomingue")
    m = Map(-120, -33, -47, 34, width=9.6).land().lakes().rivers(["Amazon", "Parana"])
    for name, colour in STATES.items():
        m.polity(name, 1826, colour)
    m.scalebar(1000)
    m.save(__file__, "states1826")
