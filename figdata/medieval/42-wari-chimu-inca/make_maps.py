"""Chapter 42: the Inca Empire in 1450, 1481 and 1525, and the Chimu coast before it (Cliopatria; dates after the traditional chronology)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-82.5, -61.0, -37.0, 3.5, width=6.6)
    m.land().lakes()
    m.polity("Inca Empire", 1525, "mapA", opacity=0.28)
    m.polity("Inca Empire", 1481, "mapA", opacity=0.30)
    m.polity("Inca Empire", 1450, "mapA", opacity=0.45)
    m.polity("Chimu Empire", 1450, "mapB", opacity=0.55)
    m.scalebar(500, "sw")
    m.save(__file__, "inca")
