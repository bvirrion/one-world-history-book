"""Chapter 41: central Mexico in 1518 (Cliopatria: Aztec Triple Alliance, Michoacán; Tlaxcala drawn after the 2,500 km2 of med:az-tlaxcala)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-105.2, -90.6, 13.8, 22.6, width=14)
    m.land().lakes()
    m.polity("Aztec Triple Alliance", 1518, "mapA")
    m.polity("Michoacán", 1518, "mapB")
    m.area([(-98.45, 19.55), (-98.15, 19.68), (-97.80, 19.50), (-97.85, 19.25), (-98.20, 19.18), (-98.42, 19.30)], "mapC")
    m.scalebar(300, "sw")
    m.save(__file__, "aztecs1518")
