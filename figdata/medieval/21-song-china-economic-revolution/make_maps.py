"""Maps of chapter 21: East Asia in 1100 and in 1200 (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(80, 134, 18, 50, width=12).land().lakes().rivers(["Yellow River", "Yangtze"])
    m.polity("Northern Song", 1100, "mapA").polity("Liao Dynasty", 1100, "mapC").polity("Western Xia", 1100, "mapD")
    m.polity("Kingdom of Dali", 1100, "mapG").polity("Goryeo", 1100, "mapE").polity("Tibetans", 1100, "mapB")
    m.polity("Đại Việt", 1100, "mapF")
    m.scalebar(1000)
    m.save(__file__, "song1100")
    m = Map(96, 130, 17, 46, width=9.5).land().lakes().rivers(["Yellow River", "Yangtze"])
    m.polity("Southern Song", 1200, "mapA").polity("Great Jin", 1200, "mapC").polity("Western Xia", 1200, "mapD")
    m.polity("Kingdom of Dali", 1200, "mapG").polity("Goryeo", 1200, "mapE")
    m.polity("Đại Việt", 1200, "mapF")
    m.scalebar(500)
    m.save(__file__, "song1200")
