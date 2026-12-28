"""Map 1: cities of Sumer and Akkad between the Euphrates and the Tigris. Map 2: the kingdom of Akkad about 2250 BC and its trade."""
from atlas import Map

if __name__ == "__main__":
    Map(42.5, 50.5, 29.6, 35.2, width=12).land().lakes().rivers().scalebar(100).save(__file__, "cities")
    m = Map(33, 74, 19, 40, width=15).land().lakes().rivers()
    m.polity("Akkadian Empire", -2250, "mapA").scalebar(500).save(__file__, "akkad")
