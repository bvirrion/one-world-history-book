"""Maps of chapter 26: Rome and Carthage at the start of their first war (264 BC), and the Roman world in 44 BC."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-7, 24, 33.6, 47, width=15.4).land().lakes().rivers(["Rhone", "Po"])
    m.polity("Carthage", -264, "mapB")
    m.polity("Roman Republic", -264, "mapA")
    m.polity("Antigonid Macedonia", -264, "mapD")
    m.scalebar(200)
    m.save(__file__, "west264")

    m = Map(-11, 43, 26, 53.5, width=15.4).land().lakes()
    m.polity("Roman Republic", -44, "mapA")
    m.polity("Ptolemaic Kingdom", -44, "mapB")
    m.polity("Parthian Empire", -44, "mapC")
    m.scalebar(500)
    m.save(__file__, "world44")
