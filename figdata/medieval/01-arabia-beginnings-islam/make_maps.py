"""Chapter 1: Arabia and its neighbours about 600 (before the Lakhmid kings were removed)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(28, 62, 11, 39.5, width=12.4).land().lakes().rivers(["Nile", "Tigris", "Euphrates"])
    m.polity("Eastern Roman Empire", 600, "mapB").polity("Sasanian Empire", 600, "mapA")
    m.polity("Ghassanids", 600, "mapC").polity("Lakhmid Kingdom", 600, "mapE").polity("Kingdom of Axum", 600, "mapD")
    m.scalebar(500, "se")
    m.save(__file__, "arabia600")
