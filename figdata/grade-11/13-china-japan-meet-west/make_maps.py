"""Map of chapter 27 of Book 2: China and Japan in 1861, with the lands of the Taiping. Places are in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(98, 147, 18, 50, width=12.6).land().lakes().rivers(["Chang", "Yellow River", "Amur"])
    m.polity("Qing Dynasty", 1861, "mapE", opacity=0.5)
    m.polity("Taiping Heavenly Kingdom", 1861, "mapA", opacity=0.65)
    m.polity("Tokugawa Shogunate", 1861, "mapB", opacity=0.5)
    m.scalebar(500, "se")
    m.save(__file__, "east-asia-1861")
