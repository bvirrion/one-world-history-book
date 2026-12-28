"""Map of chapter 20: East Asia in 742 (Cliopatria; Türgesh and Turks as areas from the chronicles, see below), with the Sui canal drawn schematically through its stated ends."""
from atlas import Map

if __name__ == "__main__":
    m = Map(68, 142, 18, 53, width=15).land().lakes().rivers(["Yellow River", "Yangtze", "Amur"])
    m.polity("Tang Dynasty", 742, "mapA").polity("Tibetan Empire", 742, "mapB")
    # Cliopatria gives the Türgesh all of Mongolia and has no eastern Turks: left out. Areas by hand after the Comprehensive Mirror 215 (742):
    # Türgesh in front of Beiting (Ili, Chu, Talas), Turks in front of Shuofang and Hedong (Orkhon, Mongolia).
    m.area([(70.5, 42.8), (71.5, 45), (76, 46.8), (82, 46.6), (83.5, 44.5), (80, 42.8), (75, 42)], "mapC")
    m.area([(93, 45), (94, 49), (99, 51), (108, 50.5), (115, 49.5), (117.5, 46.5), (113, 44), (105, 43), (98, 43.3)], "mapC")
    m.polity("Balhae", 742, "mapD")
    m.polity("Unified Silla", 742, "mapE").polity("Nara Japan", 742, "mapF").polity("Nanzhao", 742, "mapG")
    # canals of 605, 608 and 610 (Book of Sui 3): Luoyang - Yellow River - Huai - Yangzhou - Hangzhou; Yellow River - Zhuo (Beijing)
    m.line([(112.45, 34.65), (113.4, 34.9), (114.35, 34.8), (116.4, 33.7), (118.5, 33.0), (119.4, 32.4)], "omDef, line width=1.1pt")
    m.line([(119.45, 32.2), (120.6, 31.3), (120.2, 30.25)], "omDef, line width=1.1pt")
    m.line([(113.6, 35.0), (114.9, 36.0), (116.3, 37.4), (116.9, 38.9), (116.4, 39.9)], "omDef, line width=1.1pt")
    m.scalebar(1000)
    m.save(__file__, "tang742")
