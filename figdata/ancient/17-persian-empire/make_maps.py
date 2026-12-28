"""Chapter 17: the Persian empire in 490 BC."""
from atlas import Map

if __name__ == "__main__":
    m = Map(15, 80, 18, 46, width=15).land().polity("Achaemenid Empire", -490, "omThm", 0.3)
    m.lakes().rivers(["Nile", "Euphrates", "Tigris", "Indus"]).scalebar(500, "sw").save(__file__, "empire")
