"""Chapter 10 of Book 6: Europe in 1900, laboratories and universities."""
from atlas import Map

m = Map(-11, 39, 42, 61, width=15)
m.land().lakes()
m.polity("German Empire", 1900, "mapA")
m.polity("French Third Republic", 1900, "mapB")
m.polity("United Kingdom", 1900, "mapC")
m.polity("Austria-Hungary", 1900, "mapD")
m.polity("Russian Empire", 1900, "mapE", opacity=0.3)
m.scalebar(500, "se")
m.save(__file__, "laboratories")
