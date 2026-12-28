"""Chapter 37: the western Indian Ocean, towns only (no state of this coast is in Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(28, 76, -26, 29, width=9.4).land()
    m.lakes()
    m.rivers(["Nile", "Zambezi"])
    m.area([(45.6, 2.6), (42.4, -1.2), (40.3, -2.6), (39.2, -4.4), (38.5, -7.0), (39.0, -10.5), (40.0, -14.8), (40.9, -14.8), (40.6, -10.5), (39.7, -7.0), (40.2, -4.2), (41.5, -2.2), (43.4, -0.4), (46.2, 2.6)], "mapB")
    m.scalebar(1000, "se")
    m.save(__file__, "indian_ocean")
