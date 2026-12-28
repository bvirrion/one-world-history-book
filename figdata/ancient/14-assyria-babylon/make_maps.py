"""Chapter 14: Assyria about 860 and about 670 BC; the empire of Nebuchadnezzar about 575 BC."""
from atlas import Map

BOX = (26, 52, 23, 42.5)

if __name__ == "__main__":
    m = Map(*BOX, width=10.2).land().polity("Neo-Assyrian Empire", -670, "omThm", 0.22)
    m.polity("Kingdom of Urartu", -705, "ocYellow!60!white", 1.0)    # Cliopatria's map of 670 leaves Urartu out
    m.polity("Neo-Assyrian Empire", -860, "omThm", 0.5)
    m.lakes().rivers(["Nile", "Euphrates", "Tigris"]).scalebar(500, "se")
    m.save(__file__, "assyria")
    m = Map(*BOX, width=10).land().polity("Neo-Babylonian Empire", -575, "omDef", 0.4)
    m.polity("Twenty-sixth Dynasty of Egypt", -575, "omMeth", 0.3).polity("Lydia", -575, "omProp", 0.35)
    m.lakes().rivers(["Nile", "Euphrates", "Tigris"]).scalebar(500, "se")
    m.save(__file__, "babylon")
