"""Chapter 1 of Book 6: France in 1789 and the wars of 1793 (hatched: the military Vendée, drawn after printed descriptions)."""
from atlas import Map

VENDEE = [(-2.05, 47.08), (-1.6, 47.17), (-1.2, 47.27), (-0.75, 47.4), (-0.35, 47.33), (-0.1, 47.2), (-0.15, 46.95),
          (-0.25, 46.62), (-0.75, 46.52), (-1.2, 46.55), (-1.65, 46.48), (-1.95, 46.68)]

if __name__ == "__main__":
    m = Map(-5.6, 9.6, 41.9, 51.6, width=10.4).land().lakes().rivers(["Seine", "Loire", "Rhone", "Rhine"])
    m.polity("Kingdom of France", 1789, "mapA")
    m.area(VENDEE, "mapC")
    m.scalebar(200)
    m.save(__file__, "france")
