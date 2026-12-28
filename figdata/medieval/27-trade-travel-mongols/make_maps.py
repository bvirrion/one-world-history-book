"""Map of chapter 27: the four khanates about 1335 (Cliopatria), background for the roads."""
from atlas import Map

if __name__ == "__main__":
    m = Map(8, 132, 0, 58, width=14.5).land().lakes().rivers(["Volga", "Amu Darya", "Syr Darya", "Yellow River", "Yangtze", "Tigris", "Euphrates", "Indus", "Ganges"])
    m.polity("Yuan Dynasty", 1335, "mapC").polity("Golden Horde", 1335, "mapA").polity("Ilkhanate", 1335, "mapF")
    m.polity("Chagatai Khanate", 1335, "mapG").polity("Mamluk Sultanate", 1335, "mapE")
    m.scalebar(1000)
    m.save(__file__, "khanates1335")
