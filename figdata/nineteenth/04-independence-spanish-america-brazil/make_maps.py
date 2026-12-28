"""Chapter 4 of Book 6: the independent states of 1826; Venezuela and New Granada during the wars."""
from atlas import Map

STATES = {"Federated Republic of Mexico": "mapC", "United Provinces of Central America": "mapE", "Gran Colombia": "mapA",
          "Republic of Peru": "mapD", "Bolivia": "mapF", "Empire of Brazil": "mapB", "Río de la Plata": "mapG",
          "Republic of Chile": "mapE", "Paraguay": "mapC", "Spanish Empire": "mapH", "Republic of Haiti": "mapH"}

if __name__ == "__main__":
    m = Map(-120, -33, -47, 34, width=11.2).land().lakes().rivers(["Amazon", "Parana"])
    for name, colour in STATES.items():
        m.polity(name, 1826, colour)
    m.scalebar(1000)
    m.save(__file__, "states-1826")
    v = Map(-81, -60, -1, 13, width=12.4).land().lakes()
    v.scalebar(200, "se")
    v.save(__file__, "colombia-war")
