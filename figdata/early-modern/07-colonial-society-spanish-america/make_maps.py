"""Map of chapter 7: the Spanish and Portuguese empires in America in 1650, with the Guaraní missions and Minas Gerais."""
from atlas import Map

m = Map(-118, -34, -46, 31, width=12.6).land().lakes().rivers(["Amazon", "Amazonas", "Paraná"])
m.polity("Spanish Empire", 1650, "mapA")
m.polity("Portuguese Empire", 1650, "mapB")
m.polity("Jesuit Reducciones", 1650, "mapC", 0.9)
m.scalebar(1000)
m.save(__file__, "america-1650")
