"""The Mughal Empire at Akbar's death in 1605, with its outline of 1707."""
from atlas import Map

if __name__ == "__main__":
    m = Map(57, 97, 7, 38, width=11).land().lakes().rivers(["Indus", "Ganges", "Brahmaputra"])
    m.polity("Mughal Empire", 1605, "mapA").polity("Safavid Dynasty", 1605, "mapB")
    m.polity("Bijapur Sultanate", 1605, "mapC").polity("Golconda Sultanate", 1605, "mapD")
    m.polity("Mughal Empire", 1707, "omDef", opacity=0.0, dashed=True)
    m.scalebar(500)
    m.save(__file__, "mughal1605")
