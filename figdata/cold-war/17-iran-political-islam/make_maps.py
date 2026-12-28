"""Iran and Iraq during the war of 1980 to 1988: states of 1981 (Cliopatria) and, hatched, the land that Iraq held at the end of 1980.

The hatched strip is simplified through the towns that the sources name: Qasr-e Shirin, Mehran, Dehloran, Khorramshahr."""
from atlas import Map

HELD = [(45.45, 34.55), (45.75, 34.65), (46.1, 34.1), (46.35, 33.55), (46.9, 33.1), (47.5, 32.75), (48.0, 32.25), (48.35, 31.75), (48.45, 31.2),
        (48.55, 30.7), (48.35, 30.45), (48.05, 30.47), (48.02, 30.98), (47.7, 31.0), (47.85, 31.75), (47.4, 32.4), (46.3, 32.95), (46.0, 33.1),
        (46.15, 33.35), (45.85, 33.65), (45.6, 33.95), (45.45, 34.2)]

if __name__ == "__main__":
    m = Map(38, 63.5, 24.5, 40.5, width=12.4).land().lakes().rivers(["Tigris", "Euphrates"])
    m.polity("Islamic Republic of Iran", 1981, "mapE", 0.45).polity("Iraqi Republic", 1981, "mapD", 0.5)
    m.polity("Republic of Turkey", 1981, "mapF", 0.3).polity("State of Kuwait", 1981, "mapC", 0.5)
    m.area(HELD, "mapA").scalebar(300).save(__file__, "iraniraq")
