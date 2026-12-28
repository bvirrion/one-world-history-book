"""Map of chapter 2: the Indian Ocean and China about 1421."""
from atlas import Map

m = Map(36, 126, -12, 43, width=15).land().lakes().rivers(["Yellow River", "Chang", "Mekong", "Ganges", "Indus", "Nile", "Tigris"])
m.polity("Ming Dynasty", 1421, "mapA")
m.polity("Timurid Empire", 1421, "mapB")
m.polity("Mamluk Sultanate", 1421, "mapC")
m.polity("Sultanate of Bengal", 1421, "mapD")
m.polity("Vijayanagara Empire", 1421, "mapE")
m.polity("Ayutthaya Kingdom", 1421, "mapF")
m.polity("Majapahit", 1421, "mapG")
m.scalebar(1000)
m.save(__file__, "voyages-1421")
