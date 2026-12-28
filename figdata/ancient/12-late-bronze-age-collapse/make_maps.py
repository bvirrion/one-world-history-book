"""The great kings about 1300 BC; the same region with the fate of its towns."""
from atlas import Map

if __name__ == "__main__":
    m = Map(18, 52, 22, 42.5, width=13.6).land().lakes().rivers()
    m.polity("New Kingdom of Egypt", -1300, "mapA").polity("Hittites", -1300, "mapB").polity("Assyria", -1300, "mapC")
    m.polity("Babylonia", -1300, "mapD").polity("Mycenaean Greece", -1300, "mapE").scalebar(500).save(__file__, "greatkings")
    f = Map(20, 47, 29, 42.5, width=13.6).land().lakes().rivers()
    f.scalebar(300).save(__file__, "fate")
