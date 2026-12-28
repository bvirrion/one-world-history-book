"""Map of chapter 39: places of the farming chapter, about 1766."""
from atlas import Map

m = Map(-6.5, 9.5, 45, 55.5, width=9).land().lakes().rivers(["Rhine", "Seine", "Loire"])
m.polity("Kingdom of Great Britain", 1766, "mapB")
m.polity("Kingdom of France", 1766, "mapA")
m.polity("Dutch Republic", 1766, "mapC")
m.scalebar(200, corner="sw")
m.save(__file__, "farming")
