"""Chapter 24 of Book 6: Austria-Hungary and the Balkans in 1880 and in 1914, two panels; refugees of 1912-1914 with arrows.

Cliopatria has no Bulgaria before 1880, so the first panel shows 1880, two years after the Treaty of Berlin; Eastern Rumelia lies inside the
Ottoman polygon and Bosnia inside Austria-Hungary. The arrows join the regions named in the Carnegie report; their ends are not exact."""
from atlas import Map

BOX = (12, 32, 34.8, 49.5)
WARBOX = (18.5, 33, 36.2, 44.4)
STATES = [("Ottoman Empire", "mapD"), ("Austria-Hungary", "mapE"), ("Kingdom of Greece", "mapA"), ("Kingdom of Romania", "mapC"), ("Kingdom of Serbia", "mapB")]
ARROW = "omThm, line width=1.1pt, -{Stealth[length=2mm]}"

if __name__ == "__main__":
    for year, extra in ((1880, [("Principality of Bulgaria", "mapF"), ("Principality of Montenegro", "mapG")]),
                        (1914, [("Kingdom of Bulgaria", "mapF"), ("Kingdom of Montenegro", "mapG"), ("Albania", "mapH")])):
        m = Map(*BOX, width=6.9).land().lakes()
        for name, colour in STATES + extra:
            m.polity(name, year, colour)
        if year == 1880:
            m.scalebar(300, "sw")
        m.save(__file__, f"states-{year}")
    m = Map(*WARBOX, width=13).land().lakes()
    for name, colour in STATES + [("Kingdom of Bulgaria", "mapF"), ("Kingdom of Montenegro", "mapG"), ("Albania", "mapH")]:
        if name != "Austria-Hungary":
            m.polity(name, 1914, colour, opacity=0.35)
    m.line([(23.0, 40.5), (24.2, 39.6), (26.0, 38.6), (27.0, 38.4)], ARROW)
    m.line([(22.9, 41.2), (23.2, 41.9), (23.3, 42.5)], ARROW)
    m.line([(26.9, 41.4), (26.5, 41.9), (26.0, 42.3)], ARROW)
    m.line([(25.1, 41.7), (24.8, 41.2), (24.45, 40.85)], ARROW)
    m.scalebar(150, "sw")
    m.save(__file__, "refugees")
