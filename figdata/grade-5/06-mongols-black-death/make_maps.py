"""Map of chapter 28 of Book 1: the lands of the Mongols in 1279 (Cliopatria); the ways of the plague are drawn in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-12, 138, 14, 64, width=15.0).land()
    m.polity("Mongol Empire", 1279, "mapC", opacity=0.45)
    m.lakes().rivers(["Volga", "Yellow River", "Yangtze", "Tigris"])
    m.scalebar(1000, "sw")
    m.save(__file__, "roads")
