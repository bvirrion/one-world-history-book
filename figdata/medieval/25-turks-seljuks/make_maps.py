"""Maps of chapter 25: the first Turk khaganate about 580, the Seljuk empire about 1090, the sultanate of Rum about 1230 (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(44, 126, 26, 58, width=14).land().lakes().rivers(["Volga", "Amu Darya", "Syr Darya", "Yellow River", "Yangtze", "Indus"])
    m.polity("Göktürk Khaganate", 580, "mapC").polity("Sasanian Empire", 580, "mapF").polity("Northern Zhou", 580, "mapA")
    m.scalebar(1000)
    m.save(__file__, "turks580")
    m = Map(24, 88, 22, 47.5, width=14).land().lakes().rivers(["Amu Darya", "Syr Darya", "Tigris", "Euphrates", "Nile", "Indus"])
    m.polity("Great Seljuk Empire", 1090, "mapC").polity("Byzantine Empire", 1090, "mapE").polity("Fatimid Caliphate", 1090, "mapG")
    m.polity("Ghaznavid Empire", 1090, "mapB")
    m.scalebar(500)
    m.save(__file__, "seljuks1090")
    m = Map(25, 46, 34.5, 42.8, width=13).land().lakes().rivers(["Tigris", "Euphrates"])
    m.polity("Sultanate of Rum", 1230, "mapC").polity("Nicaean Empire", 1230, "mapE").polity("Armenian Kingdom of Cilicia", 1230, "mapH")
    m.polity("Empire of Trebizond", 1230, "mapG")
    m.scalebar(200)
    m.save(__file__, "rum1230")
