"""Maps of chapter 5: central Mexico in 1519-21, and the Inca Empire in 1532."""
from atlas import Map

m = Map(-101.6, -95.6, 18.0, 20.6, width=15).land().lakes()
m.polity("Aztec Triple Alliance", 1519, "mapA")
m.polity("Michoacán", 1519, "mapB")
m.area([(-98.55, 19.35), (-98.35, 19.62), (-97.95, 19.68), (-97.65, 19.45), (-97.75, 19.25), (-98.05, 19.18), (-98.3, 19.2)], "mapC")
m.scalebar(50)
m.save(__file__, "mexico")

p = Map(-86, -54, -39, 3, width=8.2).land().lakes().rivers(["Amazon", "Amazonas"])
p.polity("Inca Empire", 1532, "mapA")
p.scalebar(500)
p.save(__file__, "inca-1532")
