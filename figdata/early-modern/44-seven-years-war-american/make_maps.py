"""The world after the treaties of 1763, and eastern North America after the treaty of 1783."""
from atlas import Map

if __name__ == "__main__":
    w = Map(-125, 130, -36, 62, width=14.4).land()
    for name, c in [("British Colonial Empire", "mapA"), ("Spanish Empire", "mapD"), ("First French colonial empire", "mapB"),
                    ("Kingdom of France", "mapB"), ("Kingdom of Great Britain", "mapA"), ("Kingdom of Prussia", "mapC")]:
        try:
            w.polity(name, 1764, c)
        except Exception as e:
            print("left out:", name, str(e)[:80])
    w.save(__file__, "world1763")
    m = Map(-97, -57, 26, 51.5, width=14.4).land()
    for name, c in [("United States of America", "mapA"), ("British Colonial Empire", "mapB"), ("Spanish Empire", "mapD"),
                    ("Vermont Republic", "mapC")]:
        m.polity(name, 1784, c)
    m.scalebar(500, corner="se")
    m.save(__file__, "namerica1783")
