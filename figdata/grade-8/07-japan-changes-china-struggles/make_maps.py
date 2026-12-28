"""Chapter 47 of Book 1: China and Japan in 1911, with Korea and Taiwan under Japanese rule (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(100, 146, 19, 50, width=13.6).land()
    m.polity("Qing Dynasty", 1911, "mapE", opacity=0.55)
    m.polity("Empire of Japan", 1911, "mapA", opacity=0.6)
    m.scalebar(500, "se")
    m.save(__file__, "east-asia-1911")
