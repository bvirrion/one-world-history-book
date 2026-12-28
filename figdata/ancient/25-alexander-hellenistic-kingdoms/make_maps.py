"""Maps of chapter 25: Alexander's conquest at his death (323 BC) and the kingdoms about 300 BC."""
from atlas import Map

if __name__ == "__main__":
    m = Map(18, 78, 21, 45, width=15.4).land().lakes()
    m.polity("Macedonian Empire", -323, "mapA")
    m.scalebar(500)
    m.save(__file__, "route")

    m = Map(18, 78, 21, 45, width=15.4).land().lakes()
    m.polity("Ptolemaic Kingdom", -300, "mapB")
    m.polity("Seleucid Empire", -300, "mapA")
    m.polity("Kingdom of Lysimachus", -300, "mapC")
    m.polity("Macedonian Empire", -300, "mapD")
    m.scalebar(500)
    m.save(__file__, "kingdoms")
