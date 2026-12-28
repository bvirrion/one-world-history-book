"""Maps of chapter 26: the conquests on the borders of 1225, and the four khanates about 1300 (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(16, 138, 17, 60, width=14.5).land().lakes().rivers(["Volga", "Amu Darya", "Syr Darya", "Yellow River", "Yangtze", "Tigris", "Euphrates"])
    m.polity("Mongol Empire", 1225, "mapC").polity("Khwarezmid Empire", 1225, "mapF").polity("Great Jin", 1225, "mapA")
    m.polity("Southern Song", 1225, "mapG").polity("Abbasid Caliphate", 1225, "mapE")
    m.scalebar(1000)
    m.save(__file__, "conquests")
    m = Map(16, 138, 17, 60, width=14.5).land().lakes().rivers(["Volga", "Amu Darya", "Syr Darya", "Yellow River", "Yangtze", "Tigris", "Euphrates"])
    m.polity("Yuan Dynasty", 1300, "mapC").polity("Golden Horde", 1300, "mapA").polity("Ilkhanate", 1300, "mapF")
    m.polity("Chagatai Khanate", 1300, "mapG").polity("Mamluk Sultanate", 1300, "mapE")
    m.scalebar(1000)
    m.save(__file__, "khanates1300")
