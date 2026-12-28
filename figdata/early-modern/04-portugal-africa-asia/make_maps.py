"""Maps of chapter 4: the Portuguese forts from Africa to Japan, and the western Indian Ocean about 1540."""
from atlas import Map

m = Map(-22, 140, -37, 43, width=15).land()
m.save(__file__, "world")

w = Map(40, 86, 3, 31, width=14).land().rivers(["Indus", "Ganges", "Tigris", "Euphrates"])
for name, colour in [("Ottoman Empire", "mapA"), ("Safavid Dynasty", "mapB"), ("Sur Empire", "mapC"), ("Vijayanagara Empire", "mapD"),
                     ("Bijapur Sultanate", "mapE"), ("Ahmadnagar Sultanate", "mapF"), ("Golconda Sultanate", "mapG")]:
    w.polity(name, 1540, colour)
w.scalebar(500)
w.save(__file__, "west-1540")
