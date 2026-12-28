"""Map of chapter 36: China with the places of the chapter (borders approximate, no province borders in the atlas)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(73, 136, 17, 54, width=13.5).land()
    m.polity("People's Republic of China", 1962, "mapA", opacity=0.35)
    m.polity("Republic of China", 1962, "mapB", opacity=0.45)
    m.lakes().rivers(["Yellow River", "Yangtze"]).scalebar(800, corner="sw").save(__file__, "china")
