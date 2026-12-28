"""China, Korea and Japan in 1700."""
from atlas import Map

if __name__ == "__main__":
    m = Map(96, 146, 17, 50, width=13.5).land().lakes().rivers(["Yangtze", "Yellow River"])
    m.polity("Qing Dynasty", 1700, "mapA").polity("Tokugawa Shogunate", 1700, "mapB").polity("Joseon", 1700, "mapC")
    m.scalebar(1000)
    m.save(__file__, "eastasia1700")
